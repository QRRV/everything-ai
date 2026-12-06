# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-complementary-filter. Route: course/route/lessen/robotica.yaml. Checks, the readings, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-complementary-filter", "en")
    C = L.checks   # the rocking robot and its two sensors, the stops of the slider, the course's blend and estimate


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en) and [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_drift():
    quick_drift = L.choice(
        "quick-drift",
        question="A robot keeps track of where it is by odometry alone, and drives around for an hour. What happens to the error of its estimate?",
        options={
            "right": "It keeps growing",
            "same": "It stays the same size, since every step is counted with the same encoder",
            "shrink": "It shrinks as the robot drives on",
        },
        correct="right",
        why={
            "right": "Each pose builds on the one before, so the error of every step stays in all the poses after it. Nothing pulls the estimate back, since odometry cannot see the world.",
            "same": "Each step adds its own small error to the pose it starts from: what happens to all those small errors after an hour? See [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en).",
            "shrink": "Odometry only knows what the wheels did: where would a correction come from? See [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en).",
        },
    )
    quick_drift
    return (quick_drift,)


@app.cell(hide_code=True)
def quick_check_weight():
    quick_weight = L.choice(
        "quick-weight",
        question="Two sensors measure the same distance. The first has a variance of 4 and the second a variance of 1. With inverse-variance weighting, how much weight does the second one get?",
        options={
            "right": "Four times as much as the first",
            "quarter": "A quarter of the weight of the first, since its variance is a quarter",
            "same": "The same as the first",
        },
        correct="right",
        why={
            "right": "Each reading gets the weight 1 / its variance: 1 / 4 = 0.25 for the first and 1 / 1 = 1 for the second. The sensor with the smaller variance is the better one, and it pulls four times as hard.",
            "quarter": "The weight is 1 divided by the variance: is a small variance a sign of a good sensor or a poor one? See [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).",
            "same": "Equal weights are the plain average: should a poor sensor pull as hard as a good one? See [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).",
        },
    )
    quick_weight
    return (quick_weight,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en), you saw how adding up small steps lets every error pile up. In [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en), you gave the better of two sensors more weight. This lesson puts the two ideas together for a question that every robot that balances, flies or walks has to answer, many times per second: how far am I tilted? One sensor answers smoothly but drifts, another never drifts but shakes. A complementary filter takes the best of both in one line of code, and robots that balance on two wheels, drones that stay level and phones that follow how you tilt them all need an answer like it.

    **An everyday example.** In each of your ears, three small canals filled with fluid feel how fast your head turns, and two small organs feel gravity. Spin around for a while and stop: the fluid keeps moving, and the room seems to turn on, until your sense of gravity and your eyes win again. Your brain combines a sensor for fast turns with one that knows where down is, as the filter in this lesson does.
    """)
    return


@app.cell(hide_code=True)
def predict_still():
    guess_still = L.guess(
        "still",
        question="A robot estimates its tilt with a filter that takes 98% of each new estimate from its gyroscope and 2% from its accelerometer, 100 times per second. The gyroscope reads 0.5 degrees per second too much. The robot stands upright and perfectly still for a minute, so the accelerometer reads 0° the whole time. How far off is the estimate after that minute?",
        options={
            "right": "About 0.25°",
            "gyro": "About 30°, the same as the gyroscope alone, since 98 percent comes from the gyroscope",
            "zero": "Exactly 0°",
        },
        reveal="**About 0.25°.** The gyroscope alone would add up 0.5 × 60 = 30° in that minute. In the filter, each step adds 0.98 × 0.5 × 0.01 = 0.0049° of drift, and pulls 2% of the estimate back to the 0° of the accelerometer. The two balance where 2% of the estimate is 0.0049°: at 0.245°. The filter gets there within a few seconds and stays there, since the accelerometer stops the drift from piling up.",
    )
    guess_still
    return (guess_still,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A **gyroscope** measures how fast the robot turns, in degrees per second. To get the tilt, you add up its readings, as with the ticks in [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en): each step, the tilt changes by the rate times the time step DT. That is smooth and quick. But a gyroscope that reads 0.5 degrees per second too much adds 0.5° to the tilt every second, and after a minute the tilt is 30° off. The error piles up and never shrinks by itself.

        An **accelerometer** measures acceleration. When the robot stands still or moves at a steady speed, the only acceleration it feels is gravity, which points down, and the direction of gravity gives how far the robot tilts. That angle never drifts, since gravity always points the same way. But every bump, every brake and every hum of a motor shakes the reading by a few degrees.

        The two sensors go wrong in opposite ways: the gyroscope is good over a short time and poor over a long one, the accelerometer the other way round. A **complementary filter** takes each where it is good. In every step, it adds up the gyroscope and then pulls the result a little to the accelerometer:

        ```
        angle = α · (angle + rate · DT) + (1 − α) · accel
        ```

        With α = 0.98, 98% of each new estimate comes from the gyroscope and 2% from the accelerometer. A shake of the accelerometer comes through for only 2%, so the estimate stays smooth. And the drift of the gyroscope cannot pile up: every step closes 2% of the gap to the accelerometer, and with 100 steps per second an old error has shrunk to 13% after one second (0.98¹⁰⁰ ≈ 0.13). As in [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en), the result is a weighted average of two estimates of the same angle, with weights that add up to 1. What is new is time: the filter keeps its last estimate and builds on it. The two parts complement each other, which gives the filter its name.

        Below, a robot that balances on two wheels rocks 10° forward and back, once every 5 seconds. Its gyroscope reads 0.5 degrees per second too much, and its accelerometer shakes by about 3°.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        The gyroscope, added up, follows every rock of the robot smoothly, but it climbs 0.5° every second: after 10 seconds it is 4.8° off, and it goes on climbing. The accelerometer stays around the true tilt, but in a cloud of noise: on average 2.47° off. Neither one is good enough alone.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **gyroscope** | a sensor that measures how fast something turns, in degrees per second; added up, it gives an angle that drifts | `rate` |
        | **accelerometer** | a sensor that measures acceleration; standing still, it feels only gravity, and the direction of gravity gives the tilt | `accel` |
        | **complementary filter** | combining a sensor that is good over a short time with one that is good over a long time: every step, α of the one added up and 1 − α of the other | `blend(angle, rate, accel)` |
        | α | the share of the gyroscope in every step, here 0.98 | `ALPHA` |
        | DT | the time between two readings, here 0.01 s | `DT` |
        """),
        L.watch_out("An accelerometer feels every acceleration, not only gravity. When the robot brakes, speeds up or takes a bump, the reading says it tilts while it does not, and its small share keeps those moments from doing harm. And gravity says nothing about which way the robot faces around the vertical axis: turning on the spot changes nothing about gravity, so the heading needs another sensor, such as a compass."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To keep a steady tilt angle from a gyroscope and an accelerometer:

    1. Read the two sensors: the rate of the gyroscope in degrees per second, and the angle the accelerometer gives.
    2. Add up the gyroscope: the last estimate plus the rate times DT.
    3. Blend: α times that angle plus 1 − α times the angle of the accelerometer.
    4. Keep the result as the new estimate, and start the next step from it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The last estimate of the robot is 10°. In this step, the gyroscope reads 20 degrees per second and the accelerometer 13°. The cell does step 2 of the recipe with DT = 0.01 s, and then step 3 with α = 0.98. Run the cell.
    """)
    return


@app.cell
def example_blend():
    _angle = 10.0
    _rate = 20.0
    _accel = 13.0

    _gyro_angle = _angle + _rate * 0.01
    print(round(_gyro_angle, 3))

    _new = 0.98 * _gyro_angle + 0.02 * _accel
    print(round(_new, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The gyroscope moves the estimate from 10° to 10.2°. The accelerometer says 13°, 2.8° higher, and pulls the estimate 2% of the way: 0.02 × 2.8 = 0.056°, to 10.256°. One shaky reading of the accelerometer moves the estimate only a little, and a gap that stays there, step after step, pulls it all the way.

    Below, the filter runs on all 1000 readings of the rocking robot. The slider sets α, from 0, the accelerometer alone, to 1, the gyroscope added up alone. The dashed line is the true tilt, the gray dots the accelerometer, and the solid line the estimate. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_alpha_cell():
    explore_alpha = L.explore("factor", "α", lambda a: C.alpha_frame(a, L.lang), start=0.5,
                              values=list(C.ALPHAS), role="",
                              task="Find the α at which the estimate stays closest to the true tilt.")
    explore_alpha
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At α = 0.98, the estimate stays closest: on average 0.29° off, against 2.47° for the accelerometer alone and 2.34° for the gyroscope alone. A lower α lets more of the shaking through. A higher α gives the drift more time before the accelerometer catches it, and at α = 1 the estimate drifts away. The best α depends on the sensors: a noisier accelerometer asks for a larger α, and a gyroscope that drifts faster for a smaller one.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One step of the filter

        `blend(angle, rate, accel)` does one step of the complementary filter. It gets the last estimate `angle` in degrees, the `rate` of the gyroscope in degrees per second and the angle `accel` of the accelerometer, and should give the new estimate. `ALPHA` is 0.98 and `DT` 0.01 s. Replace the two `...`: `gyro_angle`, the angle from the gyroscope, and what the function returns, the blend of the two angles. The check calls `blend(0.0, 50.0, 2.0)` and tries six other numbers. The picture runs your `blend` 1000 times in a row on the readings of the rocking robot.
        """),
        L.task("Fill in the two `...`, so `blend` does one step of the complementary filter."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=8)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "Steps 2 and 3 of the recipe. If the estimate was 0° and the gyroscope reads 50 degrees per second for 0.01 s, how far has the robot turned?",
            "`gyro_angle` is the last `angle` plus the `rate` times `DT`. The result is `ALPHA` times `gyro_angle` plus `1 - ALPHA` times `accel`.",
            "`gyro_angle = angle + rate * DT` and `return ALPHA * gyro_angle + ___ * accel`",
        ],
        why="`angle + rate * DT` adds up the gyroscope for one step, and `ALPHA * gyro_angle + (1 - ALPHA) * accel` takes 98% of that and 2% of the accelerometer: for `blend(0.0, 50.0, 2.0)`, 0.5° from the gyroscope and 0.98 · 0.5 + 0.02 · 2 = 0.53°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_estimate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Run the filter over a whole drive

        `estimate(readings)` gets a list with one pair `(rate, accel)` for every time step, and should give the estimate after each step, for a robot that starts upright at 0°. The course's `blend` is already there. Replace the two `...`: the new `angle` after each step, built on the angle before, and what `angles.append` adds to `angles`. The check calls `estimate([(100.0, 0.0), (100.0, 0.0), (0.0, 10.0)])` and tries six other lists, among them an empty one and the first five of `READINGS`, the readings of the rocking robot. The picture runs your `estimate` on all 1000 of `READINGS`.
        """),
        L.task("Fill in the two `...`, so `estimate` gives the estimate after every step."),
    ])
    return


@app.cell(hide_code=True)
def exercise_estimate():
    box_estimate = L.code_box("estimate", lines=10)
    box_estimate
    return (box_estimate,)


@app.cell(hide_code=True)
def check_estimate(box_estimate):
    result_estimate = L.check("estimate", box_estimate.value)
    result_estimate
    return (result_estimate,)


@app.cell(hide_code=True)
def hints_estimate():
    L.hints(
        "estimate",
        [
            "Step 4 of the recipe. Which angle does each step start from: 0°, or the estimate the step before gave?",
            "Call `blend` with the current `angle` and the two readings of this step, and keep the result in `angle`. Then append that new angle to `angles`.",
            "`angle = blend(angle, rate, accel)` and `angles.append(___)`",
        ],
        why="`angle = blend(angle, rate, accel)` builds each estimate on the one before, and `angles.append(angle)` keeps it: 0.98° after the first reading, 1.94° after the second, and 2.1° when the third one pulls 2% of the way to the accelerometer's 10°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.md(r"""
    ### Exercise 3. Which sensor to trust?

    Nine situations for a robot that balances on two wheels. Give each the sensor the robot should trust: the gyroscope, the accelerometer, or neither of the two. Ask about each: does it happen within a second, does it take minutes, or does it have nothing to do with the tilt?
    """)
    return


@app.cell(hide_code=True)
def exercise_trust():
    sort_trust = L.sort("trust")
    sort_trust
    return (sort_trust,)


@app.cell(hide_code=True)
def check_trust(sort_trust):
    result_trust = L.check("trust", sort_trust)
    result_trust
    return (result_trust,)


@app.cell(hide_code=True)
def hints_trust():
    L.hints(
        "trust",
        [
            "For each situation, ask: is it about the tilt? And does it last less than a second, or minutes?",
            "Fast changes of the tilt: the gyroscope, which is smooth. The long run: the accelerometer, which never drifts. What gravity cannot show, and the gyroscope only drifts on, needs another sensor.",
            "Quick tip, cable on the floor and motor hum are fast. Which three situations take ___?",
        ],
        why="**Trust the gyroscope:** quick tip, cable on the floor, motor hum. **Trust the accelerometer:** after an hour, switched on, long ramp. **Neither of the two:** facing north, spot in the room, driving speed. A complementary filter does the first two at once: the gyroscope for fast changes, the accelerometer in the long run. The heading, the position and the speed need a compass, wheel encoders, a camera or GPS.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alpha():
    mo.md(r"""
    ### Exercise 4. All gyroscope
    """)
    return


@app.cell(hide_code=True)
def choice_alpha_cell():
    choice_alpha = L.choice(
        "alpha",
        question="What does the complementary filter do with α = 1?",
        options={
            "right": "It adds up the gyroscope alone, and drifts",
            "accel": "It follows the accelerometer alone, since α is the share of the sensor that never drifts",
            "stop": "It stops changing",
        },
        correct="right",
        why={
            "right": "With α = 1, the accelerometer gets 1 − 1 = 0: nothing pulls the estimate back, and the error of the gyroscope piles up, as in the first picture of this lesson. On the slider, α = 1 is 4.78° off after 10 seconds, and the error keeps growing.",
            "accel": "α is the share of the gyroscope in every step: which sensor gets 1 − α?",
            "stop": "The gyroscope still adds its rate times DT in every step: does the angle then stand still?",
        },
    )
    choice_alpha
    return (choice_alpha,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1852, the French physicist Léon Foucault showed with a fast-spinning wheel in a frame that the Earth turns, and gave the instrument its name: gyroscope, from the Greek *gyros*, circle, and *skopein*, to look. In the twentieth century, ships, aircraft and rockets kept track of how they were turned with gyroscopes and accelerometers. In 1975, Walter T. Higgins compared the complementary filter with the Kalman filter, a more general method that later lessons cover, in a journal on aerospace and electronic systems. From around 2010, phones got small gyroscopes on a chip, next to the accelerometer they already had. In the same year, Sebastian Madgwick described an orientation filter in a report at the University of Bristol: it does the same in three dimensions, with a compass for the heading if there is one.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en), you saw how adding up small steps lets every error pile up, and in [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en), you gave the better of two sensors more weight. In this lesson you put the two together: you wrote one step of a complementary filter, ran it over a whole drive, and found the α that keeps the tilt angle steady, smooth from the gyroscope and without drift thanks to the accelerometer. The domain *Robotics and embodied AI* builds on this: the next lesson, *Project: a robot that knows where it is*, puts odometry in your own project, with a robot that drives a course and compares its estimate with the true path.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_alpha, result_blend, result_estimate, result_trust):
    L.wrap_up(result_blend, result_estimate, result_trust, choice_alpha)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
