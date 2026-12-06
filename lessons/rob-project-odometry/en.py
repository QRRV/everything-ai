# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-project-odometry. Route: course/route/lessen/robotica.yaml. Checks, the course's functions, the pictures and the report: checks.py; the robot the course puts in your project: project/robot/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-project-odometry", "en")
    C = L.checks   # the simulated robot, the course's functions, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en) and [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="In one reading, the left wheel of a robot turns 100 ticks and the right wheel 120, at 1 mm per tick, with the wheels 0.2 m apart. How does the robot turn?",
        options={
            "right": "0.1 radians to the left",
            "clockwise": "0.1 radians to the right",
            "twenty": "20 radians to the left",
            "small": "0.02 radians to the left, the 20 extra ticks of the right wheel times 1 mm",
        },
        correct="right",
        why={
            "right": "Right: the right wheel rolls 0.02 m further than the left, and 0.02 / 0.2 = 0.1 radians, to the left. Your odometry in this lesson turns the robot the same way, one reading at a time.",
            "clockwise": "The wheel that rolls further is on the outside of the turn. Which wheel rolled further here? See [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en).",
            "twenty": "The 20 extra ticks are first turned into meters: 20 × 1 mm = 0.02 m. What do you get when you divide that by the 0.2 m between the wheels? See [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en).",
            "small": "0.02 m is how much further the right wheel rolls, and the turn divides that by the distance between the wheels. What is 0.02 / 0.2? See [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="A check saves your function `update` as `work/projects/robot/odometry.py`. Which line imports that module in another file of your project?",
        options={
            "right": "`from robot import odometry`",
            "suffix": "`import odometry.py`",
            "work": "`from work.projects import robot`",
            "flip": "`from odometry import robot`, with the module first and the folder after it",
        },
        correct="right",
        why={
            "right": "Right: Python looks in `work/projects/`, finds the package `robot` and the module `odometry` in it, and `odometry.update(...)` then calls your function. Your `drive` in this lesson imports your odometry this way.",
            "suffix": "An import names a module without its `.py`, and the module lives in a package. Which package holds `odometry.py`? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "work": "Python already looks in `work/projects/` by itself, so the import starts at the package inside it, and it should bring in the module. Which module holds `update`? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "flip": "After `from` comes the package, after `import` the module in it. Which of the two is the folder? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en), your odometry worked on ticks the course had written down, and the course told you where the robot really was. A real robot hands over its ticks one reading at a time, while it drives, and nobody tells it where it really is. In this project you build that in your own project folder, `work/projects/robot/`, with the modules of [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en). The course gives you a simulated robot on two wheels, and you write its odometry, a loop that drives it along a course, and a function that says how far its estimate is off. In the second step, *Project: drive to a goal*, your robot uses its own odometry to drive to a goal.

        **An everyday example.** A fitness watch counts your steps and multiplies them by the length of one step to say how far you walked. Take shorter steps than the watch thinks, on a steep path uphill, and the distance it shows runs ahead of the real one, a little more with every step. The watch never notices: it only counts.
        """),
        draw.project_steps(["A robot that knows where it is", "Drive to a goal"], 0,
                           here_label="← today", title="Where your project stands: robot"),
    ])
    return


@app.cell(hide_code=True)
def predict_lap():
    guess_lap = L.guess(
        "lap",
        question="Your robot drives a lap of 6 meters: 2 m straight ahead, a quarter turn to the left, 1 m, a quarter turn, and the same again, back to the start. Its right wheel is 1% smaller than the program thinks. How far is the robot from where its odometry says it is, at the end of the lap?",
        options={
            "right": "About 40 cm",
            "none": "Not at all: the odometry sees every tick",
            "six": "About 6 cm, 1 percent of the 6 meters it drove",
            "meter": "About 2 m",
        },
        reveal="**About 40 cm.** A smaller right wheel rolls less than its ticks say, so on every straight the robot turns a little to the right, and in every turn a little less to the left, than its odometry thinks. After one lap it faces about 21° further to the right than the odometry says, and a heading that is off sends every next meter a little to the side: the error in the position grows faster than 1% of the distance. The odometry itself says the robot is back at the start.",
    )
    guess_lap
    return (guess_lap,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The robot in your project.** The course puts a simulated robot in your project, in `work/projects/robot/sim.py`: a robot on two wheels, 0.2 m apart, with an encoder on each wheel that counts one tick for every millimeter the wheel turns. `new_robot()` makes one, and `move(robot, left_speed, right_speed)` drives it for one time step of 0.01 seconds, with each speed in meters per second, and gives back the ticks of both wheels during that step. Where the robot really is stays in `robot["pose"]`, as x, y and heading. Your odometry never reads it, just as a real robot never knows it. Like a real robot, the simulated one has flaws its encoders cannot see: its right wheel is 1% smaller than the program thinks, and both wheels slip a little by chance.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Odometry as a loop.** A robot does not hand over all its ticks at the end of a drive. Every time step, your loop asks `move` for the ticks of that step, and your `update` turns them into the next pose, as in the lesson on odometry: the distance is the mean of what the two wheels rolled, the turn is their difference divided by the 0.2 m between the wheels, and the robot moves the distance along the heading it had before it turns. The poses the loop collects are the path the robot thinks it drove. The course's lap takes 1,600 time steps: 16 seconds.

        **How far off.** At the end you compare two poses, the estimate and the truth. The distance between their points says how many meters the estimate is off: `np.linalg.norm` of the differences in x and in y. The difference of the headings, times 180 / π, says how many degrees further to the left the estimate faces than the robot. On a real robot, the truth has to come from outside, such as a tape measure or a camera on the ceiling; in the simulation, `robot["pose"]` holds it.

        In the figure, the odometry draws a neat rectangle and ends at the start. The robot curves a little to the right on every straight, and ends 0.4 m away, at (−0.12, 0.38).
        """),
        L.watch_out("The flaws of the simulated robot are the course's choice: a right wheel 1% smaller than the program thinks, and on every time step a random slip of each wheel of about 2% of that step. A real robot has more kinds, such as a bump in the floor."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | `robot/sim.py` | in your project: the simulated robot the course gives you | `from robot import sim` |
    | `move(robot, left_speed, right_speed)` | drives the robot one time step and gives back the ticks of both wheels | `move(robot, 0.5, 0.5)` gives `(5, 5)` |
    | `robot["pose"]` | where the simulated robot really is: x, y and heading | `(0.0, 0.0, 0.0)` at the start |
    | `LAP` | the course of the robot: (left speed, right speed, time steps) for each part | `(0.5, 0.5, 400)`: 2 m straight ahead |
    | `np.linalg.norm(v)` | the length of a vector v | `np.linalg.norm([0.3, 0.4])` is 0.5 |
    | `180 / np.pi` | turns radians into degrees | 0.1 radians is about 5.73° |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how a robot keeps track of where it is, and how you find out how well it does:

    1. Start the estimate at the pose where the robot starts: (0, 0, 0).
    2. Every time step, drive the robot and read the ticks of both wheels.
    3. Turn the ticks into meters, and the meters into a distance and a turn.
    4. Move the estimate the distance along its heading, then turn it.
    5. At the end, compare the estimate with the truth: the distance between the points, and the difference of the headings.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A new robot drives three time steps straight ahead, at 0.5 meters per second for both wheels: step 2 of the recipe, three times. Then the example prints where the robot really is, its x and its heading. Run the cell.
    """)
    return


@app.cell
def example_robot():
    # three time steps straight ahead with a new robot
    robot = C.new_robot()
    for step in range(3):
        print(C.move(robot, 0.5, 0.5))
    x, y, heading = robot["pose"]
    print(round(x, 4), round(heading, 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Every time step, both encoders count 5 ticks: 0.5 m/s times 0.01 s is 5 mm. So after three steps, an odometry would say 0.015 m straight ahead, with heading 0. The robot itself rolled 0.0148 m and turned 0.0009 radians to the right: its right wheel is a little smaller, and both wheels slipped a little. Three steps make a difference you cannot see; the 1,600 steps of a lap make 40 cm. In Exercise 1 you write the odometry, in Exercise 2 the loop that drives the robot, and in Exercise 3 the function that compares the estimate with the truth.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Your odometry

        `update(pose, left_ticks, right_ticks)` gives the pose after one reading of the encoders: steps 3 and 4 of the recipe. The first lines import `np` and `sim`, the robot of your project, so your odometry uses the robot's own numbers, `sim.METERS_PER_TICK` and `sim.WIDTH`. The function unpacks `pose` into `x`, `y` and `heading`, turns the ticks into the meters `left` and `right`, and computes `distance` and `turn`. Replace the two `...` with the new `x` and the new `y`: each is the old value plus `distance` along the old `heading`. The `return` turns the robot afterward, with `heading + turn`. Once it is right, your `update` goes into your project, as `work/projects/robot/odometry.py`.

        The check calls `update((0.0, 0.0, 0.0), 100, 120)`: `(0.11, 0, 0.1)` must come back. Then four more readings, among them one of a robot that faces along the y axis.
        """),
        L.task("Move x and y the distance along the old heading."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=15)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "A robot with heading 0 faces along the x axis: `np.cos(0)` is 1 and `np.sin(0)` is 0, so a step adds `distance` to `x` and nothing to `y`.",
            "Check by hand with `update((0.0, 0.0, 0.0), 100, 120)`: the left wheel rolls 0.1 m and the right one 0.12 m, so `distance` is 0.11 and `turn` is 0.1. With heading 0, the check expects `(0.11, 0, 0.1)`.",
            "`    x = x + distance * np.___(heading)`",
        ],
        why="`x = x + distance * np.cos(heading)` and `y = y + distance * np.sin(heading)` move the robot `distance` along the heading it had when the reading began; `heading + turn` in the `return` turns it afterward.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drive(result_update):
    result_update  # made again after the check of exercise 1, which saves your odometry
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Drive a course

        `drive(robot, commands)` drives `robot` along `commands` and gives back every pose of your odometry: steps 1 to 4 of the recipe. The first line imports two modules of your project: `odometry`, with your `update` of Exercise 1, and `sim`. Each command is a tuple of `left_speed`, `right_speed` and `steps`, the number of time steps it lasts. `pose` starts at the start, and `poses` holds it. For every command, the inner loop runs once per time step: `range(steps)` counts them, and `_` is a name for a number the loop does not need. Replace the two `...`: `left_ticks` and `right_ticks`, the ticks that `sim.move(robot, left_speed, right_speed)` gives for this step, and the next `pose`, from `odometry.update` with the last pose. Once it is right, your `drive` goes into your project, as `work/projects/robot/drive.py`.

        The check calls `drive(new_robot(0), [(0.5, 0.5, 3)])`: four poses straight ahead must come back, the start and one for each step. Then five more drives, among them a curve to the right, a course without commands and the whole `LAP`.
        """),
        L.course_versions(),
        L.task("Read the ticks of every time step and turn them into the next pose."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drive():
    box_drive = L.code_box("drive", lines=13)
    box_drive
    return (box_drive,)


@app.cell(hide_code=True)
def check_drive(box_drive, result_update):
    result_update  # check again when exercise 1 saves your odometry
    result_drive = L.check("drive", box_drive.value)
    result_drive
    return (result_drive,)


@app.cell(hide_code=True)
def hints_drive():
    L.hints(
        "drive",
        [
            "`sim.move(robot, left_speed, right_speed)` drives the robot one time step and gives back two numbers, the ticks of the left and of the right wheel; `left_ticks, right_ticks = ...` puts them in two names.",
            "Check by hand with `drive(new_robot(0), [(0.5, 0.5, 3)])`: on every step both wheels turn 0.5 × 0.01 = 0.005 m, 5 ticks. So the check expects four poses: `(0, 0, 0)`, then 0.005, 0.01 and 0.015 along x.",
            "`            pose = odometry.update(___, left_ticks, right_ticks)`",
        ],
        why="`left_ticks, right_ticks = sim.move(robot, left_speed, right_speed)` drives one time step and reads the encoders; `pose = odometry.update(pose, left_ticks, right_ticks)` turns those ticks into the next pose, starting from the last one.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_off():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How far off

        `off(estimate, truth)` compares two poses: step 5 of the recipe. `estimate` is where your odometry says the robot is, `truth` where it really is. The function unpacks both: `x`, `y` and `heading` of the estimate, `true_x`, `true_y` and `true_heading` of the truth, and `np` is NumPy. Replace the two `...`. `meters` is the distance between the two points: `np.linalg.norm` of the differences in x and in y. `degrees` is how many degrees further to the left the estimate faces than the robot: the heading of the estimate minus the true heading, times `180 / np.pi`. Once it is right, your `off` goes into your project, as `work/projects/robot/measure.py`.

        The check calls `off((1.0, 2.0, 0.5), (1.3, 2.4, 0.3))`: `(0.5, 11.4592)` must come back. Then five more pairs, among them the end of one lap of your robot.
        """),
        L.task("Give the distance between the two points and the difference of the headings in degrees."),
    ])
    return


@app.cell(hide_code=True)
def exercise_off():
    box_off = L.code_box("off", lines=9)
    box_off
    return (box_off,)


@app.cell(hide_code=True)
def check_off(box_off):
    result_off = L.check("off", box_off.value)
    result_off
    return (result_off,)


@app.cell(hide_code=True)
def hints_off():
    L.hints(
        "off",
        [
            "`np.linalg.norm` of a list of numbers is the length of that vector: `np.linalg.norm([0.3, 0.4])` is 0.5, the long side of a right triangle with sides 0.3 and 0.4.",
            "Check by hand with `off((1.0, 2.0, 0.5), (1.3, 2.4, 0.3))`: the points differ by 0.3 in x and 0.4 in y, so they lie 0.5 m apart, and the headings differ by 0.2 radians, 0.2 × 180 / π ≈ 11.46°. So the check expects `(0.5, 11.4592)`.",
            "`    meters = np.linalg.norm([x - true_x, ___])`",
        ],
        why="`np.linalg.norm([x - true_x, y - true_y])` is the distance between the two points, and `(heading - true_heading) * 180 / np.pi` the difference of the headings in degrees: positive when the estimate faces further to the left than the robot.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### What your project can do now

    Your project now holds your odometry, your drive and your off. Below, your `drive` drives the robot of your project along its lap, as many times as you pick, and your `off` says how far the estimate is off at the end; a part you have not made yet comes from the course. Does the error grow the way you expect? You can change the robot too: open `work/projects/robot/sim.py`, set `SMALLER` to `0.0`, save the file, pick the laps again, and see what is left of the error.
    """)
    return


@app.cell(hide_code=True)
def report_choice():
    report_laps = mo.ui.dropdown(options=C.LAP_CHOICES["en"], value=C.LAP_START["en"], label="Laps")
    report_laps
    return (report_laps,)


@app.cell(hide_code=True)
def report_picture(report_laps, result_drive, result_off, result_update):
    _r = (result_update, result_drive, result_off)   # so that this cell runs after every check
    mo.Html(C.report(L.lang, report_laps.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    With the course's robot, one lap ends 0.4 m and 21.3° off, two laps 0.78 m and 40.2°, and five laps 1.78 m and 99.9°. Every time, the odometry says the robot is back at the start. The heading error grows by about 20° with every lap, since every lap has the same smaller wheel, and the error in meters grows with it. With `SMALLER` at 0, what is left is the slip, which comes by chance: a lap then ends a few centimeters off.

    ### Exercise 4. A better estimate
    """)
    return


@app.cell(hide_code=True)
def choice_calibrate_cell():
    choice_calibrate = L.choice(
        "calibrate",
        question="Most of the error comes from the right wheel, which is 1% smaller than the program thinks. Which change makes the odometry after one lap far better?",
        options={
            "right": "Measure the right wheel once and count 0.99 mm for each of its ticks",
            "slow": "Drive the lap at half the speed",
            "twice": "Drive the lap twice and take the mean of the two estimates",
            "fine": "Count ten times more ticks per turn, so the encoders see every tenth of a millimeter",
        },
        correct="right",
        why={
            "right": "Right: with 0.99 mm for each tick of the right wheel, the same lap ends 2 cm and 2.3° off, instead of 40 cm and 21.3°. What is left is the slip, which comes by chance, so no measurement of the wheel can take it away. An error that is the same on every meter can be measured once and taken out of the odometry.",
            "slow": "At half the speed, the lap still ends 39 cm off: the right wheel is just as small on every meter. Does the error come from the speed, or from the wheel?",
            "twice": "Both laps have the same smaller wheel, and both estimates say the robot is back at the start. What does the mean of two estimates give when both are off in the same way?",
            "fine": "With a tick of 0.1 mm, the lap still ends 40 cm off: the encoders count the turning more finely, and the wheel still rolls 1% less than each turn says. Does the error come from the counting, or from the wheel?",
        },
    )
    choice_calibrate
    return (choice_calibrate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Where am I? Odometry and dead reckoning](/course/open/rob-odometry?lang=en), your odometry added up ticks the course had written down. Here your robot hands them over one time step at a time while it drives, and you saw the estimate drift away from a truth the robot itself never sees. [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en) showed how a check saves your code; here one module of yours imports another, as your `drive` imports your `update`, and `work/projects/robot/` holds your odometry, your drive and your off. In the second step, *Project: drive to a goal*, your robot uses its own odometry to steer to a goal. The domain *Robotics and embodied AI* builds on this: the next lesson, *Measure, compare, correct: feedback control*, shows how a robot acts on the difference between where it is and where it should be.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_calibrate, result_drive, result_off, result_update):
    L.wrap_up(result_update, result_drive, result_off, choice_calibrate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
