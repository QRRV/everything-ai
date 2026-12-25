# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-world-models. Route: course/route/lessen/robotica.yaml. Checks, the cart, the learned model, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-world-models", "en")
    C = L.checks   # the cart, the learned model MODEL, the candidates, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A world in a computer: physics simulators](/course/open/rob-simulators?lang=en) and [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_simulators():
    quick_simulators = L.choice(
        "quick-euler",
        question="In the Euler step of a simulator, a ball has height `y` and speed `v`. What is its height one time step `dt` later?",
        options={
            "right": "`y + v * dt`",
            "dt": "`y + dt`",
            "speed": "`y + v`, as the speed already says how far the ball goes per second",
        },
        correct="right",
        why={
            "right": "The ball moves for `dt` seconds with the speed it has at the start of the step. A learned model of a cart in this lesson moves its position the same way.",
            "dt": "How far does a ball go in `dt` seconds, at a speed of `v` meters per second? See [A world in a computer: physics simulators](/course/open/rob-simulators?lang=en).",
            "speed": "A time step is shorter than a second: how far does the ball go in `dt` seconds? See [A world in a computer: physics simulators](/course/open/rob-simulators?lang=en).",
        },
    )
    quick_simulators
    return (quick_simulators,)


@app.cell(hide_code=True)
def quick_check_regression():
    quick_regression = L.choice(
        "quick-matmul",
        question="`X` has shape (20, 2), one row for each recorded step, and `w` has shape (2,). What does `X @ w` give?",
        options={
            "right": "20 predictions, one for each row",
            "two": "2 numbers, one for each column",
            "table": "A table of 20 by 2: each number of `X` times its weight",
        },
        correct="right",
        why={
            "right": "Each row of `X` times `w` gives one number, the weighted sum of that row. In this lesson, a row holds the speed of a cart and a push, and `w` the two numbers of a learned model.",
            "two": "(20, 2) times (2,): which of the numbers stays? See [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).",
            "table": "`@` multiplies and adds up: how many numbers does each row give? See [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en).",
        },
    )
    quick_regression
    return (quick_regression,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot learns by trying, and a try on a real robot costs time, wears out its motors and can break things. A robot that can predict what its actions will do can try them in its head first, and carry out only the best. Such a model of what actions do to the world is called a world model. In this lesson, a robot learns a model of a cart from 20 recorded steps, imagines with it where the cart will go, and picks the pushes that bring the cart to a goal.

    **An everyday example.** Before you park a car between two others, you picture it: steer now, and the back swings in there. You try the move in your head, and only then turn the wheel. The further ahead you picture it, the less sure you are: after one move, you know where the car will be; after five, you guess.
    """)
    return


@app.cell(hide_code=True)
def predict_drift():
    guess_drift = L.guess(
        "drift",
        question="A learned model of a cart gets the speed after one step 5 millimeters per second wrong. Under a steady push, the robot lets it imagine 40 steps ahead, 4 seconds. How far off is the position then?",
        options={
            "right": "About half a meter",
            "tiny": "Less than a centimeter",
            "sum": "About 2 centimeters: 5 millimeters per second, for 4 seconds",
        },
        reveal="**About half a meter: 50 cm.** The model starts every step from its own prediction, so a mistake in one step carries into the next and grows. This model expects a little too much friction: the cart it imagines falls further behind with every step. After 20 steps it is 6 cm off, after 40 steps 50 cm.",
    )
    guess_drift
    return (guess_drift,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A model of what actions do.** The **state** of a robot and its surroundings is what you need to know now to predict what comes next: for a cart on a track, its position `x` and its speed `v`. An action changes the state; here it is a push `u`, from −1 to 1. A **dynamics model** predicts the next state from the state and the action. The one in this lesson is linear: the next speed is `a * v + c * u`, and the position moves with the speed, as in the Euler step of a simulator. The numbers `a` and `c` are learned. The robot records 20 steps with random pushes, with a speed sensor that is a little off, and fits `a` and `c` by making the squared error of the predicted speeds as small as possible. It finds `a` = 0.941 and `c` = 0.205; the simulator of the course, the real cart here, has 0.95 and 0.2.
        """),
        mo.Html(C.fit_html(L.lang)),
        mo.md(r"""
        **Imagining.** With a dynamics model, a robot can **imagine**: start from the state now, predict the next state for the first action, and feed that prediction back in for the next action. The positions that come out form the imagined path. Every step starts from a prediction, not from a measurement, so small mistakes add up: that is the half meter of the guess.

        **Planning in the model.** To reach a goal, the robot imagines a few sequences of actions, each one a **candidate**, and keeps the candidate whose imagined path ends closest to the goal. Then it carries out the first action, measures the state again, and plans again from there: the model only has to be right a short way ahead. PETS, of 2018, planned this way with five learned models together, and PlaNet, of the same year, from camera images.

        **From a cart to video.** A dynamics model of a cart has two numbers. A **video world model** predicts the next frames of a video from the frames so far and an action, such as a movement of a robot arm or a key press in a game. Genie, of Google DeepMind in 2024, learned this from 30,000 hours of video of 2D platform games, without labels for the actions; Cosmos, of NVIDIA in January 2025, from about 20 million hours of video, for robots and self-driving cars. Both imagine the way your `imagine` will: they feed every frame they predict back in.
        """),
        mo.Html(C.kinds_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **state** | what you need to know now to predict what comes next; for the cart its position and speed | `x, v` |
        | **dynamics model** | a model that predicts the next state from the state now and an action | `step(model, x, v, u)` |
        | **imagine** | run a model on its own predictions, one action after the other, without the real world | `imagine(model, x, v, actions)` |
        | **candidate** | one sequence of actions a robot tries in its head | `candidates` |
        | **video world model** | a model that predicts the next frames of a video from the frames so far and an action | — |
        """),
        L.watch_out("A model that is a little off for one step can be far off after many. Plan only as far ahead as the model stays close, and plan again after every step, from what the sensors measure."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To let a robot plan in its head with a learned model:

    1. Record steps of the robot: the state, the action, and the state one step later.
    2. Fit a dynamics model on them by making its squared error small.
    3. Imagine a sequence of actions: run the model from the state now, each step on the prediction of the step before.
    4. Imagine every candidate, and keep the one that ends closest to the goal.
    5. Carry out the first action, measure the state, and plan again from there.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe. Here are five exact steps of the cart, from the simulator: each row of `_X` holds the speed and the push, and `_y` holds the speed one step later. Gradient descent, as in [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en), looks for the two numbers that predict `_y` best; the model has no bias term. The cell prints the two numbers after 10, 20 and 30 steps. Run the cell.
    """)
    return


@app.cell
def example_fit():
    import numpy as np

    # five steps of the cart: the speed (m/s) and the push
    _X = np.array([[0.0, 1.0], [1.0, 1.0], [2.0, 0.0], [1.5, -1.0], [0.5, 0.5]])
    _y = np.array([0.2, 1.15, 1.9, 1.225, 0.575])   # the speed one step later
    _w = np.zeros(2)                                 # the numbers a and c
    for _round in range(3):
        for _k in range(10):
            _r = _y - _X @ _w
            _grad_w = -2 * (_r @ _X) / len(_y)
            _w = _w - 0.2 * _grad_w
        print((_round + 1) * 10, round(_w[0], 3), round(_w[1], 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    After 30 steps, gradient descent has found 0.95 and 0.2, the numbers of the simulator: with exact data, the fit is exact. The robot's own 20 recorded steps come from a speed sensor that is off by about 2 cm/s, and give `MODEL`: 0.941 and 0.205, close and not quite right.

    Below, the slider sets how far ahead `MODEL` imagines a steady push from rest, from 5 to 40 steps. The line shows how far its imagined position is from where the simulator puts the cart.
    """)
    return


@app.cell(hide_code=True)
def explore_ahead_cell():
    explore_ahead = L.explore("ahead", "Steps imagined ahead", lambda _v: C.horizon_frame(_v, L.lang),
                              start=C.START_HORIZON, values=list(C.HORIZONS), role="",
                              task="Find the most steps ahead the model can imagine and stay within 10 cm of the simulator.")
    explore_ahead
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to 20 steps, 2 seconds, the model stays within 10 cm; after 40 steps it is 50 cm off. A robot that plans with it looks only a short way ahead, and plans again after every step from what its sensors measure, so the mistakes have no time to pile up. DayDreamer, of 2022, learned world models on four real robots, without a simulator: a robot on four legs learned to roll off its back, stand up and walk in about an hour.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One step of the model

        `step(model, x, v, u)` gets the learned numbers `model`, which is `[a, c]`, the state of the cart, position `x` and speed `v`, and the push `u`. It should give the next position and speed, `x_next, v_next`. The next speed is `a * v + c * u`, with `model[0]` as `a` and `model[1]` as `c`. The position moves the way it does in the Euler step of a simulator: by `DT` times the speed at the start of the step, with `DT` 0.1 seconds. Replace the two `...`. The check calls `step(MODEL, 0.0, 1.0, 0.5)`: the cart at 0 m with a speed of 1 m/s, and half a push. It tries five other states and models. The picture runs your `step` 30 times in a row, a steady push for 3 seconds.
        """),
        L.task("Fill in the two `...`, so `step` gives the next position and speed of the model."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=6)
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
            "Step 3 of the recipe, for one step. The comment says how the next speed is made from `v` and `u`. And with which speed does the position move in an Euler step?",
            "`model[0]` is `a` and `model[1]` is `c`. The position moves by `DT` times `v`, the speed at the start of the step.",
            "`v_next = model[0] * v + model[1] * u`, and `x_next = x + DT * ___`",
        ],
        why="`model[0] * v + model[1] * u` keeps 0.941 of the speed and adds 0.205 times the push, and `x + DT * v` moves the cart 0.1 m at a speed of 1 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_imagine():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Imagining a path

        `imagine(model, x, v, actions)` gets the model, the state to start from, and `actions`, a list of pushes, one for each step. It should give the list of positions the model expects, one after each push. `path` starts empty, and the `for` line goes through every push `u`. `step` is the course's own, as in exercise 1. A line `x, v = ...` puts the two values `step` gives into `x` and `v`, so the next round starts from the prediction; `path.append` adds a position at the end. Replace the two `...`. The check calls `imagine(MODEL, 0.0, 0.0, PUSHES)`: from rest, `PUSHES` pushes for 5 steps and brakes for 5, `[1.0] * 5 + [-1.0] * 5`. It tries five other lists of pushes and models. The picture imagines a longer sequence with your function: push for 2 seconds, then brake for 2.
        """),
        L.task("Fill in the two `...`, so `imagine` gives the positions the model expects, one after each push."),
    ])
    return


@app.cell(hide_code=True)
def exercise_imagine():
    box_imagine = L.code_box("imagine", lines=8)
    box_imagine
    return (box_imagine,)


@app.cell(hide_code=True)
def check_imagine(box_imagine):
    result_imagine = L.check("imagine", box_imagine.value)
    result_imagine
    return (result_imagine,)


@app.cell(hide_code=True)
def hints_imagine():
    L.hints(
        "imagine",
        [
            "Step 3 of the recipe. Which function gives the next state, and with which push of the list?",
            "`step(model, x, v, u)` gives the next position and speed. The path keeps only the position.",
            "`x, v = step(model, x, v, u)`, and then `path.append(___)`",
        ],
        why="`x, v = step(model, x, v, u)` lets every round start where the round before ended, and `path.append(x)` keeps the position. The model imagines on its own predictions, without measuring anything.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_plan():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Planning in the model

        `plan(model, x, v, candidates, goal)` gets the model, the state now, `candidates`, a list of sequences of pushes, and `goal`, the position where the cart should end. It should give the candidate whose imagined path ends closest to `goal`. `best` starts as the first candidate, and the `for` line goes through every sequence `actions`. `imagine` is the course's own, as in exercise 2, and `[-1]` gives the last item of a list. The `if` line compares `abs(end - goal)`, how far `end` is from the goal, with the same for `best`. Replace the two `...`: where the model expects the cart to end with `actions`, and what `best` becomes. The check calls `plan(MODEL, 0.0, 0.0, CANDIDATES, 2.0)`: the six candidates push for 4, 6, 8, 10, 12 or 14 steps and then let the cart roll, 20 steps in all, and the goal is 2 m. It tries six other goals, states and candidates. The picture shows the six candidates as the model imagines them, and your pick.
        """),
        L.task("Fill in the two `...`, so `plan` gives the candidate that ends closest to `goal` in the model."),
    ])
    return


@app.cell(hide_code=True)
def exercise_plan():
    box_plan = L.code_box("plan", lines=9)
    box_plan
    return (box_plan,)


@app.cell(hide_code=True)
def check_plan(box_plan):
    result_plan = L.check("plan", box_plan.value)
    result_plan
    return (result_plan,)


@app.cell(hide_code=True)
def hints_plan():
    L.hints(
        "plan",
        [
            "Step 4 of the recipe. The `if` line shows how the end of `best` is found: what is the same for `actions`?",
            "`imagine(model, x, v, actions)[-1]` is the last position of the imagined path. When it is closer to the goal, the sequence itself becomes `best`.",
            "`end = imagine(model, x, v, actions)[-1]`, and `best = ___`",
        ],
        why="`imagine(model, x, v, actions)[-1]` is where the model expects the cart after the last push, and `best = actions` keeps the sequence. Pushing for 10 steps ends at 2.01 m in the model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_dream():
    mo.md(r"""
    ### Exercise 4. Training in a dream
    """)
    return


@app.cell(hide_code=True)
def choice_dream_cell():
    choice_dream = L.choice(
        "dream",
        question="A robot learns a policy only inside its world model, and never tries it in a simulator or the real world. In the model, the policy scores better and better. What is the danger?",
        options={
            "right": "It learns to use the mistakes of the model",
            "slow": "It learns more slowly than in the real world",
            "same": "It runs no risk: a policy that scores well in the model scores just as well in the real world",
        },
        correct="right",
        why={
            "right": "A policy that only ever sees the model finds whatever earns a high score there, including the places where the model is wrong. In World Models, of 2018, a policy trained in the dream of a game could cheat on the flaws of the model; a more random dream made cheating stop paying off. A robot checks what it learned in its model on the real world, and learns the model again from what it sees there.",
            "slow": "Training in a model is fast: no motors, no waiting. What goes wrong when the model and the world differ?",
            "same": "How far off was the model after 40 steps of the slider?",
        },
    )
    choice_dream
    return (choice_dream,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In control engineering, building a model of a machine from measured data is called system identification. In March 2018, David Ha and Jürgen Schmidhuber's World Models learned models of two games from their images: a network that squeezes each frame into a few numbers, one that predicts the next, and a small controller. In a game of dodging fireballs, the controller was trained entirely inside the model, and then held out in the real game too. Later in 2018, PETS planned with five learned models together, and PlaNet planned from camera images; Dreamer, in 2019, learned a policy inside its world model, for 20 tasks with images. In 2022, DayDreamer learned on four real robots without a simulator. DreamerV3, in Nature in April 2025, collected diamonds in Minecraft from scratch, without human data. Then came video world models. UniSim, in 2023, trained robot policies purely in a learned video simulator, and they worked in the real world. Genie, in February 2024, learned playable 2D worlds from 30,000 hours of game video, and Genie 3, in August 2025, makes worlds at 720p and 24 frames a second that stay consistent for a few minutes. In January 2025, NVIDIA released Cosmos, video world models with weights anyone can download, and in May 2025 its DreamGen let a humanoid robot learn 22 new behaviors from imagined videos, starting from demonstrations of a single task. In June 2025, Meta's V-JEPA 2 learned from more than a million hours of video, then from less than 62 hours of robot video, and planned pick-and-place for robot arms in two labs it had never seen. And in January 2026, the robot company 1X let a world model imagine a video of a task for its humanoid robot, and turned that video into actions.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A dynamics model is a simulator, as in [A world in a computer: physics simulators](/course/open/rob-simulators?lang=en), only learned from data instead of written by hand: it has a reality gap too, and the gap grows the further ahead it imagines. It is fitted with gradient descent, as in [Linear regression on many features](/course/open/ml-linear-regression-numpy?lang=en). The domain *Robotics and embodied AI* builds on this: in the next lesson, *Robots in factories and warehouses*, you look at where robots work today, from arms that weld and assemble to robots that bring shelves to people in warehouses.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_dream, result_imagine, result_plan, result_step):
    L.wrap_up(result_step, result_imagine, result_plan, choice_dream)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
