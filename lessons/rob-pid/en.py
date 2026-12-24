# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-pid. Route: course/route/lessen/robotica.yaml. Checks, the cart on its slope, the plane over the gains and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-pid", "en")
    C = L.checks   # the cart on its slope, the gains of the plane, the course's stops_short and pid


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_push():
    quick_push = L.choice(
        "quick-push",
        question="A cart drives to its goal at 1 m with proportional control, K = 2. It is at 0.7 m now. How hard does its motor push?",
        options={
            "right": "0.6 m/s² forward",
            "position": "1.4 m/s² forward, since the push is K times where the cart is",
            "back": "0.6 m/s² backward",
        },
        correct="right",
        why={
            "right": "The control error is 1 − 0.7 = 0.3 m, and the push 2 × 0.3 = 0.6 m/s². The error is positive, so the push goes forward.",
            "position": "Proportional control pushes K times the control error: what is the error at 0.7 m with the goal at 1 m? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "back": "The cart is short of the goal, so the control error is positive: which way does a positive push go? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
        },
    )
    quick_push
    return (quick_push,)


@app.cell(hide_code=True)
def quick_check_on_off():
    quick_on_off = L.choice(
        "quick-on-off",
        question="A cart drives to its goal with on-off control: full power forward while it is short, full power backward once it is past. What does it do near the goal?",
        options={
            "right": "It keeps shooting past, back and forth",
            "gentle": "It slows down gently, since the push shrinks as the cart gets close",
            "short": "It stops a little short of the goal",
        },
        correct="right",
        why={
            "right": "The push is always full power, 5 m/s², one way or the other: the cart gets to the goal at speed, shoots past, and the push turns around again and again.",
            "gentle": "On-off control knows two pushes, full power forward and full power backward: does its push shrink near the goal? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "short": "While the cart is short, the motor pushes at full power forward: can the cart stand still there? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
        },
    )
    quick_on_off
    return (quick_on_off,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en), proportional control brought a cart to its goal on a flat track. Real machines seldom have it that easy: a robot arm holds a weight against gravity, a drone hangs in a steady wind, a car on cruise control climbs a hill. Something that keeps pushing back makes proportional control stop short, and a stronger gain makes the gap smaller but never closes it. Two more terms fix that: one that remembers the errors so far, and one that watches how fast the error changes. With the proportional term, they make the PID controller, which keeps cruise control at its speed, drones level and robot arms on their path.

    **An everyday example.** Under a shower that stays a little too cold, you keep turning the tap a bit further, for as long as the water stays cold. When the water warms up fast, you stop turning before it gets too hot. You steer with how far off the water is now, with how long it has been off, and with how fast it changes.
    """)
    return


@app.cell(hide_code=True)
def predict_slope():
    guess_slope = L.guess(
        "slope",
        question="The cart now stands at the bottom of a slope that pulls it back 1 m/s², and drives 1 m up to its goal with proportional control, K = 4. Where is the cart after 10 seconds?",
        options={
            "right": "Standing still, 25 cm short of the goal",
            "goal": "At the goal, since the push keeps going as long as there is an error",
            "back": "Back at the bottom of the slope",
        },
        reveal="**Standing still, 25 cm short of the goal.** At 25 cm short, the push is 4 × 0.25 = 1 m/s², just as hard as the slope pulls back, and the cart stands still. Closer to the goal, the push would be weaker than the slope. The gap stays for as long as you wait.",
    )
    guess_slope
    return (guess_slope,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The cart of [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en) now stands at the bottom of a slope, and its goal is 1 m up. The slope pulls the cart back 1 m/s², about as hard as a ramp that rises 10 cm for every meter. The motor still pushes at most 5 m/s², and friction still takes away 2 m/s² for every m/s.

        With proportional control and K = 4, the cart comes up and stands still 25 cm short of the goal. There, the push is 4 × 0.25 = 1 m/s², exactly as hard as the slope pulls back. Closer to the goal, the push would be weaker than the slope. A control error that stays once everything has come to rest is a **steady-state error**. A stronger gain makes it smaller, K = 8 leaves 12.5 cm, but no gain makes it 0.

        A **PID controller** adds two terms to the push:

        ```
        push = Kp · error + Ki · total + Kd · change
        ```

        The P term, Kp · error, is proportional control: it looks at the error now. The I term, Ki · total, looks at the past: total adds up the error of every step, times the length of a step. As long as the cart stays short, total keeps growing, and so does the push, until the cart gets to the goal. The I stands for integral, the name in mathematics for a sum like this over time. The D term, Kd · change, looks ahead: change is how fast the error changes, in meters per second. While the cart closes in, the error shrinks, change is negative, and the D term brakes. The D stands for derivative: how fast the error changes is its derivative over time.

        Below, the cart on the slope with P alone, with P and I, and with all three, for 10 seconds from standing still at 0.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        With P alone, the cart comes up to 0.86 m, falls back a little and stands still 25 cm short. The I term gets it to the goal: it shoots 6 cm past and stays within 5 cm of the goal from 4.65 s on. The D term brakes the cart as it comes in: it shoots 0.7 cm past, and stays within 5 cm from 1.65 s on. At the goal, the error is 0, so the P and D terms push nothing, and the I term alone pushes the 1 m/s² that holds the cart on the slope.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **steady-state error** | the control error that stays once everything has come to rest, here 25 cm with proportional control on the slope | `stops_short(gain, slope)` |
        | **PID controller** | a controller that pushes with three terms: the error now (P), the sum of the errors so far (I) and how fast the error changes (D) | `pid(kp, ki, kd)` |
        | P term | Kp times the error now | `kp * error` |
        | I term | Ki times the sum of the errors so far, each times the length of a step | `ki * total` |
        | D term | Kd times how fast the error changes, in meters per second | `kd * change` |
        | Kp, Ki, Kd | the three gains of a PID controller | `kp`, `ki`, `kd` |
        """),
        L.watch_out("While the cart is still far from the goal, the I term adds up large errors, and after the goal that sum has to shrink again before the push lets go: with Ki = 4, the cart shoots 48 cm past. This is called integral windup. Real controllers cap the sum, or stop adding while the motor already pushes at full power."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To steer something to a setpoint with a PID controller, in every time step:

    1. Measure, and work out the control error: the setpoint minus the measurement.
    2. Add the error times the length of a step to the total.
    3. Work out how fast the error changes: the error minus the error of the step before, divided by the length of a step.
    4. Push Kp times the error, plus Ki times the total, plus Kd times the change, at most what the motor can do.
    5. Remember this error for the next step, let one time step pass, and start again at step 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cart is at 0.6 m, in the step before it was 0.5 m short of the goal, and the total so far is 0.3. The cell does steps 1 to 4 of the recipe with Kp = 4, Ki = 1, Kd = 0.5 and a step of 0.05 s. Run the cell.
    """)
    return


@app.cell
def example_step():
    _error = 1.0 - 0.6
    print(round(_error, 2))

    _total = 0.3 + _error * 0.05
    print(round(_total, 2))

    _change = (_error - 0.5) / 0.05
    print(round(_change, 2))

    _push = 4.0 * _error + 1.0 * _total + 0.5 * _change
    print(round(_push, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The error is 0.4 m, and the total grows to 0.3 + 0.4 × 0.05 = 0.32. The error shrank by 10 cm in 0.05 s, so the change is −0.1 / 0.05 = −2 m/s: the cart closes in at 2 m/s. The P term pushes 4 × 0.4 = 1.6 m/s², the I term 1 × 0.32 = 0.32 m/s², and the D term 0.5 × −2 = −1 m/s². Together, that is 0.92 m/s², less than the 1 m/s² of the slope: 40 cm short of the goal, the D term already holds the cart back. Without it, the push would be 1.92 m/s².

    Below, the cart on the slope with Kp = 4 and other values of Ki and Kd. Drag the dot: left to right is Ki, bottom to top Kd.
    """)
    return


@app.cell(hide_code=True)
def explore_gains_cell():
    plane_gains = L.plane("gains", "Ki", "Kd", lambda _ki, _kd: C.gains_frame(_ki, _kd, L.lang), list(C.KIS), list(C.KDS),
                          start=C.START, role="", task="Find the Ki and Kd at which the cart stays within 5 cm of the goal soonest.")
    plane_gains
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With Ki = 0, the cart stands still 25 cm short whatever Kd is: only the I term removes the steady-state error. Ki = 1 with Kd = 0.5 is the soonest: within 5 cm of the goal from 1.65 s on, and 0.7 cm past at most. A larger Ki gets the cart up faster and winds up: Ki = 4 without D shoots 48 cm past. A larger Kd brakes more than needed: with Ki = 1 and Kd = 4, the cart creeps up, the I term has longer to grow, and the cart shoots 8.1 cm past and needs 9.15 s. Ki = 0.5 is too weak: after 10 seconds, the cart is still 5.6 cm short.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_short():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How far short

        `stops_short(gain, slope)` gets the `gain` of proportional control and how hard the `slope` pulls the cart back, in m/s², and should give the steady-state `error`: how far short of the goal the cart stands still. Standing still, the push `gain * error` holds the slope exactly. Replace the `...`. The check calls `stops_short(4.0, 1.0)` and tries six other gains and slopes. The picture draws your answer as a line beside the cart with K = 4 on the slope.
        """),
        L.task("Fill in the `...`, so `stops_short` gives the steady-state error."),
    ])
    return


@app.cell(hide_code=True)
def exercise_short():
    box_short = L.code_box("short", lines=5)
    box_short
    return (box_short,)


@app.cell(hide_code=True)
def check_short(box_short):
    result_short = L.check("short", box_short.value)
    result_short
    return (result_short,)


@app.cell(hide_code=True)
def hints_short():
    L.hints(
        "short",
        [
            "In the idea, the cart stood still 25 cm short with K = 4. What is 4 × 0.25, and how hard does the slope pull?",
            "Standing still, `gain * error` equals `slope`. Divide both sides by the `gain`.",
            "`error = ___ / gain`",
        ],
        why="`error = slope / gain`: `stops_short(4.0, 1.0)` gives 0.25, and twice the gain, `stops_short(8.0, 1.0)`, gives 0.125: half the gap, and never 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pid():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A PID controller

        `pid(kp, ki, kd)` drives the cart up the slope for `STEPS` time steps, 200 steps of `DT` = 0.05 s, and should give `positions`: where the cart is after every step. The cart starts standing still at 0, the goal is `GOAL`, 1 m, and `for _ in range(STEPS)` does one round of the recipe in every step. The `error` is already there, and so is `last`, the error of the step before; the course's `cart_step(position, speed, push)` lets the cart move one step on the slope. Replace the three `...`: the new `total`, the `change` of the error, and the `push` of the three terms with the gains `kp`, `ki` and `kd`. The check calls `pid(4.0, 1.0, 0.5)` and tries six other sets of gains. The picture draws where your cart is in `pid(4.0, 1.0, 0.5)`.
        """),
        L.task("Fill in the three `...`, so `pid` steers the cart with a PID controller."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pid():
    box_pid = L.code_box("pid", lines=16)
    box_pid
    return (box_pid,)


@app.cell(hide_code=True)
def check_pid(box_pid):
    result_pid = L.check("pid", box_pid.value)
    result_pid
    return (result_pid,)


@app.cell(hide_code=True)
def hints_pid():
    L.hints(
        "pid",
        [
            "Steps 2 to 4 of the recipe. In the first step, the error is 1 m: what does `total` become after one step of 0.05 s?",
            "`total` adds `error * DT` to itself. `change` is the `error` minus `last`, divided by `DT`. The `push` is `kp` times the error, plus `ki` times the total, plus `kd` times the change.",
            "`total = total + error * DT`, `change = (error - last) / DT` and `push = ___`",
        ],
        why="`total = total + error * DT` adds up the errors, `change = (error - last) / DT` is how fast the error changes, and `push = kp * error + ki * total + kd * change` adds the three terms: in the first step, the push is 4 × 1 + 1 × 0.05 + 0.5 × 0 = 4.05 m/s².",
    )
    return


@app.cell(hide_code=True)
def text_exercise_terms():
    mo.md(r"""
    ### Exercise 3. Which term?

    Nine statements about the cart on the slope, each about one of the three terms of a PID controller. Give each its term. Ask about each: does it depend on the error now, on all the errors so far, or on how fast the error changes?
    """)
    return


@app.cell(hide_code=True)
def exercise_terms():
    sort_terms = L.sort("terms")
    sort_terms
    return (sort_terms,)


@app.cell(hide_code=True)
def check_terms(sort_terms):
    result_terms = L.check("terms", sort_terms)
    result_terms
    return (result_terms,)


@app.cell(hide_code=True)
def hints_terms():
    L.hints(
        "terms",
        [
            "Each term has three statements. For each, ask: does it look at this moment, at all the steps so far, or at the change since the step before?",
            "The P term is the gain times the error now. The I term adds up the errors. The D term is 0 while the error stays the same.",
            "Right now, Short on its own and 4 × 0.25 are the P term. Which three describe the ___ term?",
        ],
        why="**P term:** right now, short on its own, 4 × 0.25. **I term:** keeps adding, holds the slope, all the steps so far. **D term:** brakes, nothing when still, how fast. The P term sees the present, the I term the past, and the D term where the error is heading.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_still():
    mo.md(r"""
    ### Exercise 4. Standing still
    """)
    return


@app.cell(hide_code=True)
def choice_still_cell():
    choice_still = L.choice(
        "still",
        question="On the slope, the cart with P alone stands still 25 cm short of the goal. Which term of a PID controller would grow while the cart stands there?",
        options={
            "right": "The I term",
            "d": "The D term, since it reacts when the cart stops",
            "p": "The P term",
        },
        correct="right",
        why={
            "right": "In every step the cart stands 25 cm short, the total grows by 0.25 × 0.05 = 0.0125, and with Ki = 1 the push grows by 0.25 m/s² every second, until the cart moves on to the goal. The P term stays 4 × 0.25 = 1 m/s², and the D term is 0 while the error stays the same.",
            "d": "The D term looks at how fast the error changes: how fast does it change while the cart stands still?",
            "p": "The P term is Kp times the error now: does the error change while the cart stands still?",
        },
    )
    choice_still
    return (choice_still,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1911, Elmer Sperry built an automatic steering gear for ships that worked by feel rather than by calculation. In 1922, Nicolas Minorsky, an engineer born in Russia who worked in the United States, wrote a paper about automatic ship steering. Minorsky had watched how a helmsman steers: on the course error now, on the error so far, and on how fast the error changes. That is the P, the I and the D. In trials on the battleship USS New Mexico, steering with P and I kept the ship within 2 degrees of its course, and with the D term added, within 1/6 of a degree. The navy did not take the system into use, because its crews resisted it. In 1942, John G. Ziegler and Nathaniel B. Nichols published rules to tune the three gains from a test on the machine itself: raise the P gain until the machine starts to swing, and work out all three from that gain and the time of one swing.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en), proportional control brought the cart to its goal on a flat track. On a slope, it stops short: you worked out how far, the steady-state error, and wrote a PID controller, whose I term closes that gap and whose D term brakes before the goal. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Project: drive to a goal*, your own robot steers to a goal with proportional control of its heading and its distance, from the position it works out itself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_still, result_pid, result_short, result_terms):
    L.wrap_up(result_short, result_pid, result_terms, choice_still)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
