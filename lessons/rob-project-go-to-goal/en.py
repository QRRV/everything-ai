# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-project-go-to-goal. Route: course/route/lessen/robotica.yaml. Checks, the course's functions, the slider, the pictures and the report: checks.py; the robot of the project: rob-project-odometry/project/robot/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-project-go-to-goal", "en")
    C = L.checks   # the robot of the project, the course's functions, the slider, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en) and [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_move():
    quick_move = L.choice(
        "quick-move",
        question="Your `drive` in `work/projects/robot/drive.py` starts with `from robot import odometry, sim`. Which line drives the robot one time step and reads the ticks of its wheels?",
        options={
            "right": "`left_ticks, right_ticks = sim.move(robot, left_speed, right_speed)`",
            "update": "`left_ticks, right_ticks = odometry.update(pose, left_speed, right_speed)`",
            "bare": "`left_ticks, right_ticks = move(robot, left_speed, right_speed)`",
            "pose": "`robot[\"pose\"] = sim.move(robot, left_speed, right_speed)`, so that the robot knows where it really is",
        },
        correct="right",
        why={
            "right": "Right: `sim` is the robot of your project, and `sim.move` drives it one time step of 0.01 seconds and gives back the ticks of both wheels. Your `go_to` in this lesson calls it the same way, with speeds from your controller.",
            "update": "`odometry.update` turns ticks into the next pose; it does not drive the robot. Which module holds the robot itself? See [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en).",
            "bare": "The first line imports the module `sim`, not the function `move` by itself. How do you call a function of a module you imported? See [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en).",
            "pose": "`sim.move` gives back ticks and writes the true pose itself, and your odometry never reads `robot[\"pose\"]`. Which names should hold the ticks? See [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en).",
        },
    )
    quick_move
    return (quick_move,)


@app.cell(hide_code=True)
def quick_check_closer():
    quick_closer = L.choice(
        "quick-closer",
        question="A cart drives to its goal with proportional control. What does the push do as the cart comes closer to the goal?",
        options={
            "right": "It gets smaller, with the distance that is left",
            "on-off": "It stays at full power until the cart passes the goal, and then turns around",
            "grows": "It grows, so that the cart gets there in time",
            "same": "It stays the same all the way",
        },
        correct="right",
        why={
            "right": "Right: the push is the gain times the control error, so it shrinks as the error shrinks. Your controller in this lesson does the same twice: it turns in proportion to the heading error, and drives in proportion to the distance.",
            "on-off": "That is on-off control. What does proportional control multiply the gain by? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "grows": "The push is the gain times the distance that is left. What happens to that product as the distance shrinks? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "same": "A push that stays the same never looks at the error. What does proportional control multiply by the gain? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
        },
    )
    quick_closer
    return (quick_closer,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en), your robot drove a course written out in advance: so many time steps at these speeds. It never looked where it was. A robot that should reach a place, such as its charging station or a table, has to steer: measure where it is, compare that with where it should be, and correct, as the cart of [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en) did. In this second step of the project, your robot gets a controller in `work/projects/robot/`: it turns toward a goal, drives to it and stops when it is close, with the pose of its own odometry as its measurement. Then it drives to a list of goals one after another, and you find out how close it really comes.

        **An everyday example.** In a dark room you know well, you walk to the light switch: you turn toward where you think the switch is, walk, and slow down as you get close. If your idea of where you stand is a step off, your hand lands a step beside the switch, however carefully you steer.
        """),
        draw.project_steps(["A robot that knows where it is", "Drive to a goal"], 1,
                           here_label="← today", title="Where your project stands: robot"),
    ])
    return


@app.cell(hide_code=True)
def predict_round():
    guess_round = L.guess(
        "round",
        question="Your robot drives to four goals in turn: (2, 0), (2, 1), (0, 1) and back to the start, (0, 0). At every goal it stops as soon as its odometry says it is within 5 cm. Its right wheel is still 1% smaller than the program thinks. How far is the robot really from the start at the end?",
        options={
            "right": "About 47 cm",
            "close": "Within 5 cm, since the controller only stops that close to each goal",
            "tiny": "About 1 cm",
            "far": "About 2 m",
        },
        reveal="**About 47 cm.** The controller steers by the odometry, so the odometry reaches every goal: by its own count, the robot stops within 5 cm of each one, at the start too. But the odometry drifts as in the first step of the project: every straight turns the robot a little further to the right than the odometry thinks. At the last goal, the robot really stops 47 cm from the start, about as far off as after the lap of the first step, which ended 40 cm away.",
    )
    guess_round
    return (guess_round,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two controllers in one.** To reach a goal, the robot has two things to correct: the direction it faces, and its distance to the goal. Each gets a proportional controller, as in [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en). The robot turns in proportion to its heading error, the angle between its heading and the direction of the goal, and drives forward in proportion to the distance, never faster than a top speed. With a turn gain of 3, a goal 0.5 radians to the left makes the robot turn at 1.5 radians per second. With a drive gain of 1, a goal 0.4 m away makes it drive at 0.4 m/s, and a goal 2 m away at the top speed of 0.5 m/s. As the robot comes closer, both errors shrink, and so do the turning and the speed.

        **From two speeds to two wheels.** The controller decides how fast the robot drives forward, `forward`, in meters per second, and how fast it turns, `turn`, in radians per second. The wheels give those back, as in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en): the forward speed is the mean of the two wheel speeds, the turning their difference divided by the width. Turned around, each wheel is half the width from the middle of the robot, so the left wheel drives at `forward - turn * WIDTH / 2` and the right one at `forward + turn * WIDTH / 2`. A positive turn, to the left, makes the right wheel the faster one.

        **The direction of the goal.** `np.arctan2(dy, dx)` gives the angle of the arrow from the robot to the goal, the bearing: `dy` and `dx` are how far the goal lies along y and along x. The heading error is the bearing minus the heading, brought back between −π and π so the robot turns the short way. A goal at bearing −3 for a robot with heading 3 gives a difference of −6 radians, almost a whole turn to the right; brought back, it is 0.28 radians to the left. `np.arctan2(np.sin(a), np.cos(a))` brings back any angle `a` this way.

        **Stop when close.** On every time step, the loop measures the distance to the goal with the odometry, and stops as soon as it is below 5 cm. The speed shrinks with the distance, so without that stop the robot would creep on toward the goal for a long time. A goal the robot never reaches ends the drive after 2,000 time steps, 20 seconds.

        **What the controller can see.** The pose the controller gets is the estimate of your odometry. The controller corrects the difference between that estimate and the goal, and knows nothing of the flaws of the robot. In the figure, the robot drives one round of four goals: the odometry reaches every ring, and the robot itself drifts a little further to the right with every goal.
        """),
        mo.Html(C.idea_html(L.lang)),
        L.watch_out("The gains and the top speed are the course's choice for this robot. A real robot also limits how fast each wheel may turn and how fast its speed may change; the slider below shows why."),
    ])
    return


@app.cell(hide_code=True)
def text_before_play():
    mo.md(r"""
    Below, a robot without flaws, with equal wheels and no slip, steers to a goal behind it on the left, at (−0.5, 1), with other turn gains. It starts at the origin, facing along the x axis, with the drive gain and the top speed of the course. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_turn_cell():
    explore_turn = L.explore("turn", "Turn gain", lambda k: C.turn_frame(k, L.lang), start=3,
                             values=list(C.TURNS), role="",
                             task="Find the lowest turn gain at which the robot still reaches the goal.")
    explore_turn
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With a turn gain of 0.5 or less, the robot never reaches the goal: it drives at the top speed while it turns slowly, and circles around the goal. With 1, it gets there after 5.16 seconds, along a detour of 1.77 m; with 3, the course's gain, after 3.86 seconds along 1.23 m. A higher gain shortens the path less and less, and asks more of the wheels: with 20, a wheel has to turn at 4.57 m/s at the start, more than nine times the top speed the robot drives at.
    """)
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | `np.arctan2(dy, dx)` | the angle of the arrow (dx, dy), from −π to π | `np.arctan2(1.0, 1.0)` is 0.7854, π / 4 |
    | `bearing` | the direction of the goal, seen from the robot | a goal straight to the left of the origin: π / 2 |
    | `error` | the heading error: how far the goal lies beside the heading, from −π to π, positive to the left | heading 0 and bearing 0.5: error 0.5 |
    | `TURN_GAIN` | how fast the robot turns for every radian of heading error | 3: 1.5 radians per second for an error of 0.5 |
    | `forward` and `turn` | how fast the robot drives forward, in m/s, and how fast it turns, in radians per second | `forward` 0.5 and `turn` 0: straight ahead |
    | `CLOSE` | how close to the goal the robot stops, by its odometry | 0.05 m |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how a robot drives to a goal with feedback, and to a list of goals:

    1. Measure: take the pose your odometry estimates.
    2. Compare: the distance to the goal, and the heading error between the heading and the direction of the goal.
    3. Stop when the distance is below 5 cm.
    4. Correct: turn in proportion to the heading error, and drive in proportion to the distance, at most at the top speed.
    5. Turn the two speeds into the speeds of the left and the right wheel, drive one time step and update the odometry. Then back to step 1.
    6. For a list of goals: start every drive from the last pose of the odometry, and note how far the robot really stopped from the goal.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A robot at the origin faces along x, and its goal is at (1, 1): steps 2, 4 and 5 of the recipe, once, with a turn gain of 3, a drive gain of 1 and a top speed of 0.5. The heading is 0, so the heading error is the bearing itself, and half the width of the robot is 0.1 m. The example prints the bearing, then the turning and the forward speed, then the speeds of both wheels. Run the cell.
    """)
    return


@app.cell
def example_steer():
    import numpy as np

    # a robot at the origin facing along x and a goal one meter along x and y
    bearing = np.arctan2(1.0, 1.0)
    print(round(bearing, 4))
    turn = 3.0 * bearing
    forward = min(1.0 * np.linalg.norm([1.0, 1.0]), 0.5)
    print(round(turn, 4), forward)
    print(round(forward - turn * 0.1, 4), round(forward + turn * 0.1, 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The goal lies 0.7854 radians, 45°, to the left, so the robot turns at 2.3562 radians per second. It is 1.41 m away, more than the 0.5 m at which the speed starts to drop, so it drives forward at the top speed, 0.5 m/s. The left wheel gets 0.5 − 2.3562 × 0.1 = 0.2644 m/s and the right wheel 0.7356 m/s: the right wheel is faster, so the robot curves to the left, toward the goal. In Exercise 1 you write this controller, in Exercise 2 the loop that drives to one goal, and in Exercise 3 the tour of a list of goals.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Your controller

        `steer(pose, goal)` gives the speeds of the two wheels that bring the robot closer to `goal`: steps 2 and 4 of the recipe, and the first half of step 5. The first lines import `np` and `sim`, the robot of your project, and set `TURN_GAIN`, `DRIVE_GAIN` and `TOP_SPEED`. The function unpacks `pose` into `x`, `y` and `heading` and `goal` into `goal_x` and `goal_y`, and computes `distance`, `bearing` and the heading error `error`. `forward` is given: `min` keeps it at most `TOP_SPEED`. Replace the three `...`: `turn`, from the heading error and `TURN_GAIN`, and the speeds `left` and `right` of the two wheels, from `forward`, `turn` and `sim.WIDTH`. Once it is right, your `steer` goes into your project, as `work/projects/robot/controller.py`.

        The check calls `steer((0.0, 0.0, 0.0), (1.0, 1.0))`: `(0.2644, 0.7356)` must come back, as in the worked example. Then five more, among them a goal behind the robot and a robot that already stands on its goal.
        """),
        L.task("Turn in proportion to the heading error, and give each wheel its speed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=19)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "A positive `error` means the goal lies on the left. To turn to the left, the right wheel has to drive faster than the left one.",
            "Check by hand with `steer((0.0, 0.0, 0.0), (1.0, 1.0))`: `error` is 0.7854, so `turn` is 3 × 0.7854 = 2.3562, and `forward` is 0.5. Half the width is 0.1 m, so the left wheel gets 0.5 − 0.2356 = 0.2644 and the right one 0.7356.",
            "`    left = forward - turn * sim.WIDTH / ___`",
        ],
        why="`turn = TURN_GAIN * error` turns in proportion to the heading error. `left = forward - turn * sim.WIDTH / 2` and `right = forward + turn * sim.WIDTH / 2` give the wheels the mean `forward` and the difference `turn * sim.WIDTH`, so the robot drives at `forward` and turns at `turn`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_go_to(result_steer):
    result_steer  # made again after the check of exercise 1, which saves your controller
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Drive to one goal

        `go_to(robot, pose, goal)` drives `robot` from `pose`, where its odometry says it is, to `goal`, and gives back every pose of the odometry on the way: steps 1 to 5 of the recipe. The first lines import `np` and three modules of your project: `controller`, with your `steer`, `odometry`, with your `update` of the first step, and `sim`. They also set `CLOSE` and `MOST_STEPS`. `poses` starts with `pose`. The loop runs at most `MOST_STEPS` times: `range(MOST_STEPS)` counts them, and `_` is a name for a number the loop does not need. Each time, it unpacks `pose` into `x`, `y` and `heading` and computes `distance`, how far the goal is by the odometry. Replace the two `...`: the condition of the `if`, which ends the drive with `return poses` once the robot is close enough, and `left_speed` and `right_speed`, from your controller for this pose and goal. The lines after it come from your `drive`: `sim.move` drives one time step and gives `left_ticks` and `right_ticks`, and `odometry.update` makes the next pose, which goes into `poses`. Once it is right, your `go_to` goes into your project, as `work/projects/robot/navigate.py`.

        The check calls `go_to(new_robot(0), (0.0, 0.0, 0.0), (0.5, 0.0))`: 230 poses must come back, from the start to 0.45 m along x. Then four more, among them a robot that already stands within 5 cm of its goal, and a goal too far away for 20 seconds.
        """),
        L.course_versions(),
        L.task("Stop once the robot is close, and take the speeds of every step from your controller."),
    ])
    return


@app.cell(hide_code=True)
def exercise_go_to():
    box_go_to = L.code_box("go_to", lines=19)
    box_go_to
    return (box_go_to,)


@app.cell(hide_code=True)
def check_go_to(box_go_to, result_steer):
    result_steer  # check again when exercise 1 saves your controller
    result_go_to = L.check("go_to", box_go_to.value)
    result_go_to
    return (result_go_to,)


@app.cell(hide_code=True)
def hints_go_to():
    L.hints(
        "go_to",
        [
            "`distance < CLOSE` is `True` once the odometry says the robot is less than 5 cm from the goal; the `if` then runs `return poses`, and the drive is over.",
            "Check by hand with the start of `go_to(new_robot(0), (0.0, 0.0, 0.0), (0.5, 0.0))`: the robot is 0.5 m from the goal, so the loop does not stop yet, and your controller gives both wheels 0.5 m/s, since the goal lies straight ahead. The robot slows down as it comes closer, and stops at 0.45 m.",
            "`        left_speed, right_speed = controller.steer(___, goal)`",
        ],
        why="`if distance < CLOSE:` ends the drive once the odometry is within 5 cm of the goal, and `left_speed, right_speed = controller.steer(pose, goal)` takes the speeds of this step from your controller, with the pose of the odometry: the only pose the robot knows.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tour(result_go_to, result_steer):
    result_steer, result_go_to  # made again after the checks of exercises 1 and 2, which save your files
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A tour of goals

        `tour(robot, goals)` drives `robot` to every goal of `goals` in turn, and keeps a log: step 6 of the recipe. The first lines import `np` and two modules of your project: `measure`, with your `off` of the first step, and `navigate`, with your `go_to`. `pose` starts at the start, and `log` is empty. For every `goal`, `navigate.go_to` drives the robot there and gives back `poses`; then `true_x`, `true_y` and `true_heading` unpack `robot["pose"]`, where the robot really is. Replace the three `...`. `pose` is the pose the robot stopped with, where the next drive starts. `missed` is the meters from where the robot really is to the goal, with `np.linalg.norm`. `drift` is the meters between the odometry and the truth: the first number `measure.off` gives. `log.append` keeps both for every goal. Once it is right, your `tour` goes into your project, as `work/projects/robot/tour.py`.

        The check calls `tour(new_robot(0), [(0.5, 0.0), (0.5, 0.5)])`: `[(0.0526, 0.0075), (0.0698, 0.0236)]` must come back. Then four more, among them the four goals of a round and a tour without goals.
        """),
        L.course_versions(),
        L.task("Start every drive where the last one stopped, and log how far the robot really missed each goal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tour():
    box_tour = L.code_box("tour", lines=17)
    box_tour
    return (box_tour,)


@app.cell(hide_code=True)
def check_tour(box_tour, result_go_to, result_steer):
    result_steer, result_go_to  # check again when exercises 1 and 2 save your files
    result_tour = L.check("tour", box_tour.value)
    result_tour
    return (result_tour,)


@app.cell(hide_code=True)
def hints_tour():
    L.hints(
        "tour",
        [
            "`poses[-1]` is the last pose of a list: where the odometry says the robot stopped.",
            "Check by hand with the first goal of `tour(new_robot(0), [(0.5, 0.0), (0.5, 0.5)])`: the odometry stops at 0.45 m along x, the robot really stands 0.0526 m from (0.5, 0), and the odometry is 0.0075 m from where the robot really is. So the first row is `(0.0526, 0.0075)`.",
            "`        drift = measure.off(pose, robot[\"pose\"])[___]`",
        ],
        why="`pose = poses[-1]` lets the next drive start where the odometry says this one ended; `missed = np.linalg.norm([goal[0] - true_x, goal[1] - true_y])` is how far the robot really stopped from the goal; `drift = measure.off(pose, robot[\"pose\"])[0]` is how far the odometry is from the truth, in meters.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### What your project can do now

    Your project now holds a robot that drives to its goals: your `steer`, your `go_to` and your `tour`, on top of the odometry and the off of the first step. Below, your `go_to` drives the robot of your project to the four goals as many rounds as you pick, and your `tour` says how far it really stopped from the last one; a part you have not made yet comes from the course. Does the error grow the way it did in the first step? You can change the robot again: open `work/projects/robot/sim.py`, set `SMALLER` to `0.0`, save the file, and pick the rounds again.
    """)
    return


@app.cell(hide_code=True)
def report_choice():
    report_rounds = mo.ui.dropdown(options=C.ROUND_CHOICES["en"], value=C.ROUND_START["en"], label="Rounds")
    report_rounds
    return (report_rounds,)


@app.cell(hide_code=True)
def report_picture(report_rounds, result_go_to, result_steer, result_tour):
    _r = (result_steer, result_go_to, result_tour)   # so that this cell runs after every check
    mo.Html(C.report(L.lang, report_rounds.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    With the course's robot, one round ends 47 cm from the start, two rounds 88 cm, and five rounds 1.82 m, while every time the odometry says the robot stopped within 5 cm of every goal. The controller did what it could: it brought the estimate to the goals. With `SMALLER` at 0, what is left is the slip, and one round ends 7 cm from the start.

    ### Exercise 4. Closer to the goal
    """)
    return


@app.cell(hide_code=True)
def choice_better_cell():
    choice_better = L.choice(
        "better",
        question="After one round, your robot stops 47 cm from the start, while its odometry says it is within 5 cm. Which change brings the robot itself far closer?",
        options={
            "right": "Count 0.99 mm for every tick of the right wheel",
            "gain": "Raise `TURN_GAIN` from 3 to 10",
            "close": "Set `CLOSE` to 0.01, so that the robot only stops within 1 cm",
            "slow": "Set `TOP_SPEED` to 0.25, so that the controller has twice as long to correct",
        },
        correct="right",
        why={
            "right": "Right: with the right wheel measured, the odometry stays close to the truth, and the same round ends 7 cm from the start instead of 47 cm. A controller can only bring the robot as close as its measurement is right: it corrects the difference between the estimate and the goal, and by the odometry that difference is gone.",
            "gain": "With a turn gain of 10, the round still ends 43 cm from the start: the robot turns faster to where its odometry says the goal lies. Does the error come from the steering, or from the measurement?",
            "close": "With `CLOSE` at 1 cm, the round still ends 40 cm from the start: the odometry gets closer to each goal, and the odometry itself is 39 cm from the truth. What would bring the odometry closer to the truth?",
            "slow": "At half the speed, the round still ends 46 cm from the start: the right wheel is just as small on every meter, and the controller only sees the odometry. Which error does the controller never see?",
        },
    )
    choice_better
    return (choice_better,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en), a controller pushed a cart toward its goal in proportion to the error. Here your robot does the same twice: it turns in proportion to its heading error and drives in proportion to the distance, with the pose of its own odometry from [Project: a robot that knows where it is](/course/open/rob-project-odometry?lang=en) as its measurement. Your project, `work/projects/robot/`, now holds a robot that steers itself to a list of goals, and you saw where it falls short: a controller can only bring the robot as close as its measurement is right. The domain *Robotics and embodied AI* goes on with how a robot finds its way past obstacles: the next lesson, *A path through the room: planning on a grid*, plans a path of free cells through a room, which a controller like yours can then follow from point to point.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_better, result_go_to, result_steer, result_tour):
    L.wrap_up(result_steer, result_go_to, result_tour, choice_better)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
