# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-sensor-fusion. Route: course/route/lessen/robotica.yaml. Checks, the sensors, the rounds of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-sensor-fusion", "en")
    C = L.checks   # the sonar and the infrared sensor, the car's sensors, the rounds of the slider, the course's fuse and fuse_all


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Expected value and variance](/course/open/prob-expectation?lang=en) and [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_variance():
    quick_variance = L.choice(
        "quick-variance",
        question="A sensor reads 1.9 m half of the time and 2.1 m the other half. What is the variance of its readings?",
        options={
            "right": "0.01 m²",
            "spread": "0.1 m², since each reading lies 0.1 m from the mean of 2.0 m",
            "zero": "0 m²",
        },
        correct="right",
        why={
            "right": "The mean is 2.0 m, and each reading lies 0.1 m from it. The variance is the squared distance to the mean, weighted by probability: 0.1² × 0.5 + 0.1² × 0.5 = 0.01 m². Its square root, the standard deviation, is 0.1 m.",
            "spread": "0.1 m is how far each reading lies from the mean: what do you do with that distance before you weight it by its probability? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "zero": "A variance of 0 means that every reading is the same: are 1.9 m and 2.1 m the same? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_variance
    return (quick_variance,)


@app.cell(hide_code=True)
def quick_check_fog():
    quick_fog = L.choice(
        "quick-fog",
        question="A robot car drives into thick fog. Which of its sensors still measures the distance to the car ahead?",
        options={
            "right": "The radar",
            "lidar": "The lidar, since a laser is strong enough to shine through fog",
            "camera": "The camera",
        },
        correct="right",
        why={
            "right": "Radio waves pass through fog, rain and the dark. The light of a lidar and of a camera is scattered by the drops of the fog.",
            "lidar": "A lidar sends out light and times its reflection: what do the drops of the fog do to light? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
            "camera": "A camera sees what your eyes see: how far do you see in thick fog? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
        },
    )
    quick_fog
    return (quick_fog,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), every sensor gave readings with noise, and in [Expected value and variance](/course/open/prob-expectation?lang=en), the variance measured how far values spread. A robot hardly ever relies on one sensor. A robot vacuum has wheel encoders and a gyroscope, a phone combines GPS with its accelerometer and gyroscope, and a self-driving car looks with cameras, lidar and radar at once. Each sensor errs in its own way, and together they know more than any one of them alone, if you combine them well. In this lesson you see why the plain average can do worse than the best sensor alone, weight two readings by how much you trust each, do the same for any number of sensors with NumPy, and choose which sensor of a car to trust in which situation.

    **An everyday example.** Two people estimate the length of a room. One paced it out and says 6.2 m, the other glanced at it and says 5 m. You would not take the average, 5.6 m: you trust the one who paced it, and stay close to 6.2 m.
    """)
    return


@app.cell(hide_code=True)
def predict_two():
    guess_two = L.guess(
        "two",
        question="Two sensors measure the same distance. Each is off by about 10 cm (its standard deviation), and their errors are independent. You take the plain average of the two readings. About how far off is that average?",
        options={
            "right": "About 7 cm",
            "half": "5 cm: two sensors halve the error, so the average is twice as good",
            "same": "10 cm, no better than one sensor",
        },
        reveal="**About 7 cm.** Each sensor has a variance of 10² = 100 cm². The average adds the two readings and divides by 2, and for independent errors that gives the variance (100 + 100) / 4 = 50 cm². Its standard deviation is √50 ≈ 7.1 cm. A second sensor helps, less than you might expect: to halve the error, you need four sensors.",
    )
    guess_two
    return (guess_two,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        No sensor measures exactly. A sonar sends out a click and times its echo, and a soft curtain or a corner scatters that echo. An infrared sensor measures distance from the angle of its reflected light, more sharply, and bright sunlight disturbs it. Each reading is the true value plus an error, and the variance of the sensor says how large that error usually is. Combining the readings of several sensors into one estimate that is better than each of them alone is called **sensor fusion**.

        The plain average gives every sensor the same say. That works for two equally good sensors; with a poor sensor and a good one, the poor one pulls just as hard as the good one. A better way is **inverse-variance weighting**: each reading gets the weight 1 / the variance of its sensor, so a sensor that spreads little counts a lot. The estimate is the weighted average, and its variance is 1 / the sum of the weights. For two readings z1 and z2, with the variances var1 and var2:

        ```
        w1 = 1 / var1        w2 = 1 / var2
        estimate = (w1 · z1 + w2 · z2) / (w1 + w2)
        variance = 1 / (w1 + w2)
        ```

        Below, a sonar reads 2.30 m with a variance of 0.04 m², a standard deviation of 0.2 m, and an infrared sensor reads 2.05 m with a variance of 0.01 m², a standard deviation of 0.1 m. Each reading is drawn as a bell curve: the narrower the curve, the surer the sensor.
        """),
        mo.Html(C.fusion_html(L.lang)),
        mo.md(r"""
        The fused curve is narrower than both: the variance 1 / (w1 + w2) is always smaller than the smaller of the two variances. Every extra sensor adds its weight to the sum and makes the estimate a little surer. A self-driving car combines several kinds of sensor, because each fails in a different situation:

        | Sensor | Good at | Fails when |
        |---|---|---|
        | camera | colors, traffic lights, signs, lines on the road | it is dark, the sun shines straight in, or a distance has to be guessed |
        | lidar | distance and shape to a few centimeters, day and night | thick fog, heavy rain, glass |
        | radar | sees through fog and rain, measures speed straight away | its picture is coarse, and small things are hard to tell apart |
        | GPS | where on Earth the car is, without drifting | it jumps a few meters, and drops out in tunnels and between tall buildings |
        | wheel encoders and IMU | smooth, many readings a second | small errors add up, and the position drifts away |

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **sensor fusion** | combining the readings of several sensors into one estimate that is better than each sensor alone | `fuse` |
        | **inverse-variance weighting** | giving each reading the weight 1 / its variance and taking the weighted average; the result has the variance 1 / the sum of the weights | `w1 = 1 / var1` |
        """),
        L.watch_out("Fusion only helps when the errors of the sensors are independent. Two cameras blinded by the same low sun fail at the same moment, and their average sees nothing either. A car combines its cameras with lidar and radar, which fail in different situations."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To fuse readings of the same quantity:

    1. Find the variance of each sensor: from its data sheet, or from many readings of a distance you know.
    2. Give each reading the weight 1 / its variance.
    3. The estimate is the sum of weight times reading, divided by the sum of the weights.
    4. The variance of the estimate is 1 / the sum of the weights; its square root is the standard deviation.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The sonar and the infrared sensor of the picture: 2.30 m with a variance of 0.04, and 2.05 m with a variance of 0.01. The cell does steps 2, 3 and 4 of the recipe, and rounds the estimate to three decimals and its variance to four. Run the cell.
    """)
    return


@app.cell
def example_fusion():
    _sonar = 2.30
    _sonar_var = 0.04
    _ir = 2.05
    _ir_var = 0.01

    _w_sonar = 1 / _sonar_var
    _w_ir = 1 / _ir_var
    print(_w_sonar, _w_ir)

    _estimate = (_w_sonar * _sonar + _w_ir * _ir) / (_w_sonar + _w_ir)
    print(round(_estimate, 3), round(1 / (_w_sonar + _w_ir), 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The infrared sensor counts four times as much as the sonar: 100 against 25. The estimate, 2.1 m, lies four times closer to the infrared reading than to the sonar's: 0.05 m from 2.05 m, and 0.2 m from 2.30 m. The plain average would give 2.175 m. The variance 0.008 means a standard deviation of √0.008 ≈ 0.089 m, smaller than the 0.1 m of the infrared sensor alone.

    Why exactly 1 / the variance? The picture below lets you try other weights. Both sensors measure a wall at 2 m, thirty times: the open dots are the sonar, the filled dots the infrared sensor. In every round, the blue line combines both readings: the weight on the slider for the sonar, the rest for the infrared sensor. Below that, how much the combination spreads around 2 m, for every weight. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_weight_cell():
    explore_weight = L.explore("weight", "weight of the sonar", lambda w: C.weight_frame(w, L.lang), start=0.5,
                               values=list(C.WEIGHTS), role="",
                               task="Find the weight for the sonar at which the estimate spreads least.")
    explore_weight
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 0, only the infrared sensor counts, and the estimate spreads 0.1 m. At 0.5, the plain average, it spreads 0.112 m: worse than the infrared sensor alone. At 1, only the sonar counts: 0.2 m. The spread is smallest at 0.2, with 0.089 m, and 0.2 is exactly the share of the sonar in inverse-variance weighting: 25 / (25 + 100). No other weighted average of the two readings spreads less.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fuse():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Two sensors, one estimate

        `fuse(z1, var1, z2, var2)` gets two readings `z1` and `z2` of the same distance, with the variances `var1` and `var2` of their sensors, and should give the fused estimate and its variance. The weights `w1` and `w2` are already there. Replace the two `...`: `estimate`, the weighted average of the two readings, and `variance`, the variance of that estimate. The function gives both back with `return estimate, variance`. The check calls `fuse(2.30, 0.04, 2.05, 0.01)`, the sonar and the infrared sensor, and tries five other pairs, among them two equally good sensors and two readings that agree. The picture draws both readings and your estimate as bell curves.
        """),
        L.task("Fill in the two `...`, so `fuse` gives the fused estimate and its variance."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fuse():
    box_fuse = L.code_box("fuse", lines=8)
    box_fuse
    return (box_fuse,)


@app.cell(hide_code=True)
def check_fuse(box_fuse):
    result_fuse = L.check("fuse", box_fuse.value)
    result_fuse
    return (result_fuse,)


@app.cell(hide_code=True)
def hints_fuse():
    L.hints(
        "fuse",
        [
            "Steps 3 and 4 of the recipe. After adding up weight times reading, which number do you divide by?",
            "`estimate` is `w1 * z1 + w2 * z2`, divided by the sum of the weights. `variance` is 1 divided by that same sum.",
            "`estimate = (w1 * z1 + w2 * z2) / (w1 + w2)` and `variance = ___ / (w1 + w2)`",
        ],
        why="`(w1 * z1 + w2 * z2) / (w1 + w2)` is the weighted average: each reading counts with its weight, and dividing by the sum of the weights makes the shares add up to 1. `1 / (w1 + w2)` is the variance of that average, smaller than both `var1` and `var2`. For the sonar and the infrared sensor, that is 2.1 m with a variance of 0.008.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_all():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Any number of sensors

        A self-driving car measures the distance to the car ahead with three sensors at once. `CAR_READINGS` holds their readings, for the camera, the radar and the lidar: 41.0, 39.0 and 40.2 m. `CAR_VARIANCES` holds their variances: 4.0, 0.25 and 0.04. `fuse_all(readings, variances)` gets two NumPy arrays like these, one reading and one variance per sensor, and should give the fused estimate and its variance. Replace the three `...`: `weights`, one weight per sensor, then `estimate` and `variance`. With arrays, `1 / variances` divides every element at once, and `np.sum` adds up all elements of an array. The check calls `fuse_all(CAR_READINGS, CAR_VARIANCES)`, and tries four other sets, among them the same car in thick fog, where the lidar sees as poorly as the camera, and a single sensor. The picture draws each reading with a line one standard deviation to either side, and your estimate below them.
        """),
        L.task("Fill in the three `...`, so `fuse_all` gives the fused estimate of all sensors and its variance."),
    ])
    return


@app.cell(hide_code=True)
def exercise_all():
    box_all = L.code_box("all", lines=10)
    box_all
    return (box_all,)


@app.cell(hide_code=True)
def check_all(box_all):
    result_all = L.check("all", box_all.value)
    result_all
    return (result_all,)


@app.cell(hide_code=True)
def hints_all():
    L.hints(
        "all",
        [
            "The recipe of exercise 1, for a whole array at once. What is the weight of each sensor, and how do you add up weight times reading over all sensors?",
            "`weights` is `1 / variances`. `weights * readings` multiplies element by element; `np.sum` of that, divided by `np.sum(weights)`, is the estimate. The variance is 1 divided by the sum of the weights.",
            "`weights = 1 / variances`, `estimate = np.sum(weights * readings) / np.sum(weights)` and `variance = 1 / ___`",
        ],
        why="`1 / variances` gives every sensor its weight: 0.25 for the camera, 4 for the radar and 25 for the lidar. `np.sum(weights * readings) / np.sum(weights)` is the weighted average, 40.04 m, close to the lidar, and `1 / np.sum(weights)` is its variance, 0.034: a standard deviation of 0.18 m, smaller than the 0.2 m of the lidar. In fog, the weight of the lidar drops to 0.25, the radar decides, and the estimate becomes 39.18 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.md(r"""
    ### Exercise 3. Which sensor to trust

    A self-driving car has a camera, a lidar and a radar. Give each situation the sensor the car should trust most there. Ask about each: does the answer need color, an exact distance in the dark, or a look through bad weather?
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
            "For each situation, ask what the answer is: a color or a sign, a distance or shape to a few centimeters, or something behind fog and rain?",
            "Only the camera sees color and paint. The lidar brings its own light and measures to a few centimeters, at night as well. Radio waves pass through fog and rain, and a radar measures speed straight away.",
            "The camera gets the traffic light, the road sign and the arrow on the road; the radar gets the car in fog, the braking car and the ___. What is left for the lidar?",
        ],
        why="**Camera:** the traffic light, the road sign, the arrow on the road. **Lidar:** the curb at night, the parked bike, the low branch. **Radar:** the car in fog, the braking car, the downpour. The camera needs light and sees color, the lidar measures distance and shape in the dark, and the radar sees through weather and measures speed from its echo.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drift():
    mo.md(r"""
    ### Exercise 4. Jumping and drifting
    """)
    return


@app.cell(hide_code=True)
def choice_drift_cell():
    choice_drift = L.choice(
        "drift",
        question="A delivery robot drives through a park with GPS and wheel encoders. GPS jumps a few meters around the true position; the wheel encoders are smooth, and their small errors add up. Why does the robot use both?",
        options={
            "right": "GPS keeps the wheels from drifting, and the wheels smooth out the jumps of GPS",
            "wheels": "The wheels alone would do: an encoder counts every tick, so after an hour its position is still right",
            "gps": "GPS alone would do outdoors",
        },
        correct="right",
        why={
            "right": "GPS does not drift: on average, it stays around the true position. The wheel encoders do not jump: from one moment to the next, they tell well how far the robot moved. Fused, the estimate is smooth and stays in place. Later in this domain, a filter does this at every moment while the robot drives.",
            "wheels": "Every tick counts, but does a wheel never slip, and is its size known exactly? What do small errors become after an hour?",
            "gps": "GPS jumps a few meters from one second to the next: could a robot keep to a narrow path with that, and what happens under trees?",
        },
    )
    choice_drift
    return (choice_drift,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1960, Rudolf Kálmán published a method to estimate a changing quantity from noisy measurements: the Kalman filter. Every new measurement is fused with the estimate so far, weighted by their variances: the idea of this lesson, done again at every moment. Stanley Schmidt's team at NASA Ames adapted it for the navigation of the Apollo spacecraft, which flew crews to the Moon from 1968 on. Today, a phone fuses GPS with its accelerometer and gyroscope, and a self-driving car fuses camera, lidar and radar many times a second.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), every sensor had noise, and in [Expected value and variance](/course/open/prob-expectation?lang=en), the variance measured how much. In this lesson the variance became a weight: trust each sensor in proportion to 1 / its variance, and the fusion beats every sensor alone. The domain *Robotics and embodied AI* builds on this: a robot fuses its wheel encoders with a gyroscope to know where it is, and a filter fuses the readings again at every moment while the robot drives. The next lesson, *Change one small step at a time: differential equations*, shows how something that moves changes a little at every small step in time.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_drift, result_all, result_fuse, result_trust):
    L.wrap_up(result_fuse, result_all, result_trust, choice_drift)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
