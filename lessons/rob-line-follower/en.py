# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-line-follower. Route: course/route/lessen/robotica.yaml. Checks, the track, the figures and the slider: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-line-follower", "en")
    C = L.checks   # the track, the simulated robot, the course's sensors, rule and motors, the figures and the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en) and [Learning from rewards](/course/open/rl-what-is-rl?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_frame():
    quick_frame = L.choice(
        "quick-frame",
        question="A robot stands at (1, 0) in a room and faces up: 90 degrees counterclockwise from the x-axis. A chair leg is 1 m straight ahead of it. Where is the chair leg in the room?",
        options={
            "right": "(1, 1)",
            "ahead": "(2, 0)",
            "origin": "(0, 1): turned, and still measured from the origin",
        },
        correct="right",
        why={
            "right": "In the robot's own frame, the chair leg is at (1, 0). Turned by 90 degrees that is (0, 1), and moved to where the robot stands, (1, 0), it is (1, 1).",
            "ahead": "(2, 0) is 1 m further along the x-axis of the room, but the robot faces up: which way is straight ahead for it? See [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en).",
            "origin": "(0, 1) is the point turned by 90 degrees, but it is still measured from the origin of the room: what comes after the turn? See [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en).",
        },
    )
    quick_frame
    return (quick_frame,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="In reinforcement learning, what does the environment give back after every action of the agent?",
        options={
            "right": "A reward and the new situation",
            "policy": "A new policy",
            "end": "Nothing until the very end, when it says whether the agent won",
        },
        correct="right",
        why={
            "right": "The environment takes the action, changes, and gives back the new situation and a reward. Then the agent chooses again.",
            "policy": "The policy is how the agent chooses, and the agent learns it itself: what comes back from the environment after every step? See [Learning from rewards](/course/open/rl-what-is-rl?lang=en).",
            "end": "In some games the only reward comes at the end, but the agent still sees the new situation after every step: what does the environment give back each time? See [Learning from rewards](/course/open/rl-what-is-rl?lang=en).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot vacuum, a lawn mower that drives itself, an arm that welds car doors, a car without a driver: all of them run the same loop, many times a second. Measure the world with sensors, decide what to do, and move the motors a little. Then measure again, because the world has changed, partly by what the robot did itself. That loop makes a machine a robot. It is the loop of agent and environment of [Learning from rewards](/course/open/rl-what-is-rl?lang=en), with a body. In this lesson you build the whole loop for a simple robot: two wheels, two light sensors and a dark line on the floor. To know where its sensors are on the floor, the robot needs the turn and the move of [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en).

    **An everyday example.** Cycling along a white line on the road, you do not plan the whole ride: you look, steer a little toward the line, and look again.
    """)
    return


@app.cell(hide_code=True)
def predict_which_k():
    guess_which_k = L.guess(
        "which-k",
        question="A robot follows a dark line with two light sensors and steers with turn = k · (left − right): the darker the floor under one sensor than under the other, the harder it turns that way, and k says how hard. Which values of k keep it on the line for a whole lap: 1, 4 or 32?",
        options={
            "right": "1 and 4",
            "all": "All three: a robot that turns harder follows the line better",
            "big": "Only 32",
        },
        reveal="**1 and 4.** With k = 32, every turn is so strong that it takes the sensors past the line, and the turn back takes them even further: the robot loses the line within a second. With k = 0.5 it turns too little, and leaves the line in a sharp bend after 4.6 s. From 1 to 8, the robot follows the whole lap.",
    )
    guess_which_k
    return (guess_which_k,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A **robot** is a machine with a body that senses its world, decides what to do, and acts on that world by moving itself or other things. AI that learns and acts through such a body, real or simulated, is called **embodied AI**. A **sensor** measures something about the robot or its world, such as light, a distance or the angle of a wheel, as a number a computer can read. An **actuator** makes the robot move, such as an electric motor. Between them sits the program that decides.

        The classic way to organize that program is the loop of **sense-plan-act**: measure with the sensors, decide what to do, do it with the actuators, and start again. Here the plan is a single rule, so this lesson calls the middle step thinking: sense, think, act.

        **The robot of this lesson** drives on two wheels, each with a motor of its own, at 0.3 m per second. It looks down with two light sensors, 8 cm in front of its middle and 2.5 cm to its left and to its right. Each sensor reads how dark the floor under it is: 1 on the middle of the line, 0 on the light floor beside it, and something in between at the edge of the line, which is about 3 cm wide.

        **Sense.** The sensors sit at fixed points in the robot's own frame: x straight ahead, y to its left. To read the floor, those points have to be in the room: turn them by the angle θ the robot faces, then move them to where it stands, (x, y). **Think.** The rule turn = k · (left − right) gives how fast to turn, in radians per second, positive to the left. Darker on the left means the line is to the left, so the robot turns left; equal readings mean it sits on the line, and it drives straight on. **Act.** The motors drive the robot for one time step of 0.05 s: 1.5 cm straight ahead, and a turn of the turn times 0.05 s. Then the loop starts again, 20 times a second.
        """),
        mo.Html(C.robot_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robot** | a machine with a body that senses its world, decides what to do, and acts on it by moving itself or other things | |
        | **embodied AI** | AI with a body, real or simulated, that learns and acts through that body in a physical world | |
        | **sensor** | a device that measures something about the robot or its world, such as light or a distance, as a number a computer can read | `left`, `right` |
        | **actuator** | the part that makes a robot move, such as an electric motor, driven by the program | `move` |
        | **sense-plan-act** | the loop of a robot: measure with the sensors, decide what to do, do it with the actuators, and start again | |
        | k | how strongly the rule turns: the turn is k times the difference of the two readings | `k` |
        """),
        draw.flow(
            [("Robot", ["thinks: the rule turns", "two readings into a turn"]),
             ("Floor", ["the robot is somewhere", "else on it now"])],
            forward=["act:\nthe motors"],
            back=["sense: how dark\nthe floor is"],
            title="One step of the loop, 20 times a second"),
        L.watch_out("The robot never sees the line, only two numbers. That a darker left means the line is on the left is something the rule takes for granted: with the two sensors swapped, the same rule steers away from the line."),
        mo.md(r"""
        The picture shows the track from above, a closed dark line about 3.7 m wide, and the path of the robot from the start at the top, where it faces left, with the k of the slider. The robot drives for 30 s, a whole lap, or until 3 s after it lost the line: more than 15 cm from the middle of the line. Move the slider.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_gain_cell():
    explore_gain = L.explore("gain", "k", lambda k: C.track_frame(k, L.lang), start=4, values=list(C.KS), role="",
                             task="Find the smallest k that follows the whole lap, and the largest. What goes wrong below and above them?")
    explore_gain
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    From 1 to 8, the robot follows the whole lap. Below that, it turns too little for the sharp bends. At 16 it stays on the line, but swings from side to side all the way round. From 24 on, every turn overshoots further than the one before, and the robot is gone within about a second. Even a rule this simple has a range of k that works, and the bends of the track decide how wide that range is.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    One step of the loop of a robot:

    1. Sense: put the points of the sensors from the robot's own frame into the room, with a turn by θ and a move to (x, y), and read the floor there.
    2. Think: turn the readings into a command with the rule, here turn = k · (left − right).
    3. Act: drive one time step `dt` at speed `v`: x grows by v · cos θ · dt and y by v · sin θ · dt, and θ grows by the turn times dt.
    4. Start again at step 1, with the new x, y and θ.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A straight line along the x-axis, and the robot 2 cm to its left, facing along it. `_darkness` gives how dark the floor is at each point, from its distance to the line along y: `1 / (1 + (y / 0.016) ** 4)` is 1 on the middle of the line, 0.5 at 1.6 cm from it, and only about 0.14 at 2.5 cm. The cell runs the loop for 12 steps, 0.6 s, with the three steps of the recipe in the comments. Each `print` shows the step, how far the robot is from the line in cm, the two readings and the turn. Run the cell.
    """)
    return


@app.cell
def example_loop():
    import numpy as np

    # the floor: a straight dark line along the x-axis, about 3 cm wide
    def _darkness(points):
        return 1 / (1 + (points[:, 1] / 0.016) ** 4)

    # the two sensors in the robot's own frame: 8 cm ahead, 2.5 cm to each side
    _ahead = np.array([[0.08, 0.025], [0.08, -0.025]])
    _x, _y, _theta = 0.0, 0.02, 0.0   # 2 cm to the left of the line, facing along it
    _k, _v, _dt = 4.0, 0.3, 0.05

    for _step in range(12):
        # 1. sense: where the sensors are in the room, and how dark the floor is there
        _c, _s = np.cos(_theta), np.sin(_theta)
        _rot = np.array([[_c, -_s], [_s, _c]])
        _left, _right = _darkness(_ahead @ _rot.T + np.array([_x, _y]))
        # 2. think: turn toward the darker side
        _turn = _k * (_left - _right)
        print(_step, round(_y * 100, 1),
              round(_left, 2), round(_right, 2), round(_turn, 2))
        # 3. act: a small step straight ahead, and a turn
        _x = _x + _v * np.cos(_theta) * _dt
        _y = _y + _v * np.sin(_theta) * _dt
        _theta = _theta + _turn * _dt
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At the start, the right sensor is almost on the line and reads 0.99, and the left one reads 0.02: the turn is −3.9, to the right, toward the line. After that first step the robot is turned toward the line, and from step 2 on it steers back to the left, a little less every step. After 12 steps it is 1 mm from the line, and the two readings are almost the same, 0.16 and 0.13. On the middle of the line both read 0.14, and the turn is 0.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sensors():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Where the sensors are

        `sensors(x, y, theta)` should give the two sensors in the room, for a robot at (`x`, `y`) that faces the angle `theta`: one row per sensor, the left one first. `ahead` holds them in the robot's own frame. Replace the `...`: turn both rows of `ahead` by `theta` with the course's `rotation`, then move them to (`x`, `y`) with `np.array([x, y])`. The `turn_and_move` of [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en) is there too. The check calls `sensors(1.0, 0.5, np.pi / 2)`, a robot at (1, 0.5) that faces up, and tries five other places and angles. The picture drives a lap with your sensors.
        """),
        L.task("Give back the two points of `ahead`, turned by `theta` and moved to (`x`, `y`)."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sensors():
    box_sensors = L.code_box("sensors", lines=8)
    box_sensors
    return (box_sensors,)


@app.cell(hide_code=True)
def check_sensors(box_sensors):
    result_sensors = L.check("sensors", box_sensors.value)
    result_sensors
    return (result_sensors,)


@app.cell(hide_code=True)
def hints_sensors():
    L.hints(
        "sensors",
        [
            "*The idea* says it: turn the points by θ, then move them to (x, y). With the points as rows, which matrix product turns them all at once?",
            "`ahead @ rotation(theta).T` turns both rows, and broadcasting then adds `np.array([x, y])` to each of them.",
            "`return ahead @ rotation(theta).___ + np.array([x, y])`",
        ],
        why="`ahead @ rotation(theta).T` turns every row by `theta`, as `rotation(theta) @ p` turns one point, and `+ np.array([x, y])` then moves both to where the robot stands. `turn_and_move(ahead, theta, np.array([x, y]))` gives the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The rule

        `steer(left, right, k)` gets the two readings, `left` and `right`, and the number `k`, and should give the turn: `k` times the difference, left minus right. Positive is a turn to the left, so a darker floor on the left should give a positive turn. Replace the `...`. The check calls `steer(0.8, 0.2, 4.0)` and tries five other readings, among them two that are the same. The picture drives a lap with your rule.
        """),
        L.task("Make `steer` give k · (left − right)."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=4)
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
            "Which way should the robot turn when the left sensor reads 0.8 and the right one 0.2: left or right? And is that a positive or a negative turn?",
            "The difference `left - right` is positive when the left side is darker; `k` makes it larger or smaller.",
            "`return k * (___ - right)`",
        ],
        why="`k * (left - right)` is positive when the floor is darker on the left, so the robot turns left, toward the line, and it is 0 when both sensors read the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_move():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. One step of the motors

        `move(x, y, theta, turn)` should give where the robot is after one time step: `new_x`, `new_y` and `new_theta`. It drives `V`, 0.3 m per second, straight ahead in the direction `theta`, for `DT`, 0.05 s, and turns at `turn` radians per second. Replace the three `...`: straight ahead along `theta` is `np.cos(theta)` along x and `np.sin(theta)` along y. The check calls `move(0.0, 0.5, np.pi, 2.0)`, the start of the lap, and tries five other cases. The picture drives a lap with your motors.
        """),
        L.task("Move `V * DT` along the direction `theta`, and change `theta` by `turn * DT`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_move():
    box_move = L.code_box("move", lines=8)
    box_move
    return (box_move,)


@app.cell(hide_code=True)
def check_move(box_move):
    result_move = L.check("move", box_move.value)
    result_move
    return (result_move,)


@app.cell(hide_code=True)
def hints_move():
    L.hints(
        "move",
        [
            "In 0.05 s at 0.3 m per second, how far does the robot drive? And how much of that goes along x, for a robot that faces the angle `theta`?",
            "Along x it moves `V * np.cos(theta) * DT`, along y `V * np.sin(theta) * DT`, and the angle changes by `turn * DT`.",
            "`new_x = x + V * np.cos(theta) * DT`, `new_y = y + V * np.___(theta) * DT` and `new_theta = theta + ___ * DT`",
        ],
        why="The point (cos θ, sin θ) is the direction the robot faces, so `V * DT` along it moves the robot 1.5 cm straight ahead; `theta + turn * DT` then turns it for the next step.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bigger():
    mo.md(r"""
    ### Exercise 4. A stronger rule
    """)
    return


@app.cell(hide_code=True)
def choice_bigger_cell():
    choice_bigger = L.choice(
        "bigger",
        question="The robot follows the whole lap with k = 4. What happens when you make k ten times as large, 40?",
        options={
            "right": "It swings across the line, harder at every step, and loses it",
            "better": "It follows the line better, since it reacts faster to every small difference",
            "same": "Nothing: it turns toward the line either way",
        },
        correct="right",
        why={
            "right": "With k = 40, a small difference already gives a big turn, which takes the sensors past the line, and the turn back is bigger still. In the course's simulation, the robot loses the line after 0.6 s.",
            "better": "Reacting faster only helps while the turn stays small enough: what does a turn of 40 times the difference do in one step of 0.05 s?",
            "same": "The turn still points toward the line, but it is ten times as large: what does such a big turn do in one step of 0.05 s?",
        },
    )
    choice_bigger
    return (choice_bigger,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robot found its sensors on the floor with the turn and the move of [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en): points in its own frame, turned by θ and moved to (x, y). Its loop is the loop of agent and environment of [Learning from rewards](/course/open/rl-what-is-rl?lang=en): the policy here is a rule you wrote yourself, and nothing is learned yet. The domain *Robotics and embodied AI* goes much further: sensors with noise, wheels that slip, a robot that keeps track of where it is, rules that steer to any goal, maps and plans, and robots that learn from examples and from rewards. With *Show extra lessons* on, *Spam or not: naive Bayes* comes next, where counted words sort messages into spam and ok. In the next lesson, *What a paper, a preprint and peer review are*, you start reading research yourself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bigger, result_move, result_sensors, result_steer):
    L.wrap_up(result_sensors, result_steer, result_move, choice_bigger)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
