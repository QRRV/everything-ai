# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-simulators. Route: course/route/lessen/robotica.yaml. Checks, the ball, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-simulators", "en")
    C = L.checks   # the ball, its exact path, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en) and [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_euler():
    quick_euler = L.choice(
        "quick-euler",
        question="With Euler steps of 1 minute, the coffee of the lesson on Euler's method ends 1.34 °C below the exact curve after 10 minutes. About how far below does it end with steps of half a minute?",
        options={
            "right": "About 0.66 °C",
            "same": "1.34 °C, since the steps follow the same slopes",
            "quarter": "About 0.34 °C, since the error shrinks with dt · dt",
        },
        correct="right",
        why={
            "right": "Each step keeps the slope of its start while the curve bends: half the step, about half the error, for twice the work. Steps of half a minute end at 45.09 °C, against 45.75 °C exactly.",
            "same": "Smaller steps follow the bending curve more closely: does the error stay the same when the steps get shorter? See [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en).",
            "quarter": "Each step is half as long, and there are twice as many: what happens to the error in all? See [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en).",
        },
    )
    quick_euler
    return (quick_euler,)


@app.cell(hide_code=True)
def quick_check_mjcf():
    quick_mjcf = L.choice(
        "quick-mjcf",
        question="In an MJCF file, the format of the simulator MuJoCo, a body sits inside another body and has no joint. What does that mean for it?",
        options={
            "right": "It is fixed to the body around it",
            "free": "It falls freely, since no joint holds it to anything",
            "root": "It becomes the root of the tree, since no joint ties it to a parent",
        },
        correct="right",
        why={
            "right": "In MJCF, a child body sits inside its parent, and a body without a joint is fixed to that parent: it moves only with it. A simulator such as MuJoCo reads that tree to know what can move, and how.",
            "free": "In MJCF, a joint is what lets a body move: what can a body without one do? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
            "root": "The body sits inside another body: which one is its parent? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
        },
    )
    quick_mjcf
    return (quick_mjcf,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot that learns makes mistakes, thousands of them: it falls, drops things, drives into walls. On a real robot, every mistake costs time, wear and sometimes the robot itself. In a computer, a crash costs nothing, time runs faster than the clock, and many copies of a robot can learn side by side. So robots are designed, tested and trained in simulation first. In this lesson you write a tiny physics simulator for a bouncing ball, see what a time step that is too large does to it, and meet the gap between every simulation and the real world.

    **An everyday example.** A pilot practices an engine failure in a flight simulator: a mistake there costs nothing, and the same failure can come back a hundred times in one afternoon. But the simulator is never quite the real plane, so a pilot still flies a real one before carrying passengers.
    """)
    return


@app.cell(hide_code=True)
def predict_sink():
    guess_sink = L.guess(
        "sink",
        question="A simulator moves a ball in steps of 0.1 s, and looks for the floor after every step. The ball reaches the floor at 4.4 m/s. What happens at the floor?",
        options={
            "right": "The ball ends up tens of centimeters inside the floor before it bounces",
            "exact": "It stops exactly on the floor, since the simulator looks after every step",
            "through": "It falls through the floor, since a step of 0.1 s skips the moment of contact",
        },
        reveal="**The ball ends up tens of centimeters inside the floor before it bounces.** At 4.4 m/s, the ball goes 44 cm in 0.1 s, and the simulator only looks after the step: by then the ball is deep in the floor. It does bounce, since the look finds it below the floor and still moving down. The slider below shows by how much.",
    )
    guess_sink
    return (guess_sink,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A world in a computer.** A **physics simulator** is software that computes how bodies move, collide and touch over time, by the laws of physics. It keeps, for every body of the world, where it is and how fast it moves. Then it takes small steps of time `dt`, and in every step it does three things: the forces change the speeds, the speeds change the positions, and bodies that touch or overlap get pushed apart. Real simulators know many more forces than gravity, such as those of motors, springs and friction, and bodies that turn as well as move. But the loop is the same. MuJoCo takes 500 steps for every simulated second, unless its file says otherwise: `dt` = 0.002 s. A computer can take those steps faster than a clock ticks, and run many worlds side by side.

        | Simulator | From | What it is for |
        |---|---|---|
        | **MuJoCo** | Emo Todorov, Tom Erez and Yuval Tassa, 2012; Google DeepMind since 2021 | control and learning; reads MJCF and URDF; open source since 2022 |
        | **Isaac Sim** | NVIDIA, since 2018; on Omniverse since 2020 | physics with PhysX 5 on the GPU, and images that look real, to train cameras |
        | **Gazebo** | the University of Southern California, from 2002; now Open Robotics | whole robots with their sensors, several at once |
        | **PyBullet** | Erwin Coumans and Yunfei Bai | Python for the Bullet physics engine; steps of 1/240 s unless you choose others |

        **The smallest world: one ball above a floor.** Two numbers say what it is doing: its height `y` above the floor, in meters, and its speed `v` upward, in meters per second, negative while it falls. Both change by a differential equation, as in the lesson on Euler's method: the height changes by the speed, dy/dt = v, and the speed changes by gravity, dv/dt = −g, with g = 9.81 meters per second per second. One Euler step of `dt` takes both from the values at the start of the step:

        new `y` = `y` + `v` · `dt`  and  new `v` = `v` − g · `dt`

        **Contact.** The floor is at `y` = 0. After every step, the simulator looks: is the ball below the floor, and does it still move down? Then the ball bounces: its speed turns around and keeps a part **e** of itself, `v` = −e · `v`. With e = 1 the ball keeps all its speed and comes back to where it started; with e = 0 it stays on the floor. A ball that keeps a part e of its speed comes back to e · e of its height, and by the rules of tennis, a ball dropped from 254 cm onto a granite block must come back to between 135 and 147 cm: 53% to 58%. So a tennis ball keeps about three quarters of its speed, e ≈ 0.75. The words "still moves down" matter: a ball below the floor that already moves up must not turn again, or it turns back down and stays stuck under the floor.
        """),
        mo.Html(C.loop_html(L.lang)),
        mo.md(r"""
        **A time step that is too large.** The simulator only looks for the floor after a whole step. A ball that reaches the floor at 4.43 m/s goes 44 cm in a step of 0.1 s, and ends deep in the floor before the simulator sees it. Euler steps also add energy. The energy of the ball per kilogram, g · `y` + `v`² / 2, from its height and its speed, should stay at 9.81 joules for a ball that drops from 1 m with e = 1. But each step moves the ball with the speed of the start of the step, while the ball falls faster during it: in free fall, every step adds g² · `dt`² / 2, 0.48 joules per kilogram with steps of 0.1 s. The ball bounces higher and higher, which a real ball never does. Half the step adds half as much energy in all, for twice the work.

        **The reality gap.** Even a simulator without such errors is a model, with numbers that someone chose: the mass of every part, the friction of every surface, the e of every bounce, the delay of every motor and sensor. The real world differs a little everywhere: a floor is dusty, a motor responds a few milliseconds late, a camera gives noisy images, a joint has play. Those differences together are the **reality gap**. A policy that learned in simulation can lean on exactly what the simulator gets wrong, and fail on the real robot. Below, one drop with two values of e: the simulator guessed 0.9, and the real ball keeps 0.75.
        """),
        mo.Html(C.gap_html(L.lang)),
        mo.md(r"""
        Two ways to make the gap smaller come back again and again. Measure the real robot, and give the simulator its numbers: system identification. Or change the numbers of the simulator at random while the policy learns, such as the friction, the masses and the delays, so the real world looks like one more variation: domain randomization.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **physics simulator** | software that computes how bodies move, collide and touch over time, by the laws of physics | `simulate(y, v, dt, seconds, e)` |
        | **contact** | two bodies that touch or overlap, here the ball and the floor | `bounce(y, v, e)` |
        | **e** | the part of its speed a ball keeps in a bounce, from 0 to 1; in physics, the coefficient of restitution | `v = -e * v` |
        | **g** | gravity: 9.81 meters per second per second, downward | `G` |
        | **energy per kilogram** | g · y + v² / 2, from height and speed; it stays the same for a ball that bounces without loss | `G * y + v * v / 2` |
        | **reality gap** | the differences between a simulator and the real world, which can make a policy from simulation fail on a real robot | — |
        """),
        L.watch_out("A simulation that looks right can still be wrong. Check it as in the lesson on Euler's method: halve `dt` and see whether the result changes, and watch a number that should stay the same, such as the energy of a ball that bounces without loss. And a simulation without errors is still not the real world."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To simulate a body that falls and bounces:

    1. Write down what changes: for every body, where it is and how fast it moves; for the ball, `y` and `v`.
    2. Choose a time step: the fastest body should move only a little in one step.
    3. Every step, change the position by the speed and the speed by the forces, both with the values at the start of the step: one Euler step.
    4. Look for contact: a ball below the floor that still moves down turns around, and keeps a part e of its speed.
    5. Record the positions, and repeat until the time is up.
    6. Check: halve the time step and compare, and watch the energy. Then remember the reality gap, and try the result on the real robot too.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe: how far does the ball go in one step, at its fastest? Dropped from 1 m, it falls g · t² / 2 in t seconds, so it reaches the floor after t = √(2 · 1 / 9.81) seconds, at a speed of 9.81 · t. The cell works out t and that speed, and then, for four time steps, the centimeters the ball goes in one step at that speed, and the number of steps for one simulated second. Run the cell.
    """)
    return


@app.cell
def example_step_size():
    _g, _drop = 9.81, 1.0
    _t = (2 * _drop / _g) ** 0.5   # the exact time to the floor in seconds
    _speed = _g * _t               # the speed at the floor in meters per second
    print(round(_t, 3), round(_speed, 2))
    for _dt in [0.1, 0.05, 0.01, 0.002]:
        _cm = _speed * _dt * 100
        print(_dt, round(_cm, 1), round(1 / _dt))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The ball reaches the floor after 0.452 s, at 4.43 m/s. In one step of 0.1 s it goes 44.3 cm: deep into the floor before the contact looks. With 0.002 s, the step of MuJoCo, it goes 0.9 cm, at 500 steps for every simulated second: fifty times the work of steps of 0.1 s.

    Below, the slider sets the time step of a ball that keeps all its speed, e = 1. Exactly, that ball comes back to 1 m after every bounce, as the dashed path shows.
    """)
    return


@app.cell(hide_code=True)
def explore_dt_cell():
    explore_dt = L.explore("dt", "Time step dt (s)", lambda _v: C.dt_frame(_v, L.lang),
                           start=C.DT, values=list(C.DTS), role="",
                           task="Find the largest time step at which no bounce in the 4 seconds goes more than 10 cm above 1 m.")
    explore_dt
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to 0.005 s, 200 steps for every simulated second, the bounces stay below 1.1 m. At 0.01 s the fourth bounce reaches 1.19 m, and at 0.1 s the second one reaches 2.28 m, with the ball 47 cm deep in the floor. Every bounce goes higher than the one before, since every step adds energy. MuJoCo takes steps of 0.002 s unless told otherwise, and PyBullet of 1/240 s, about 0.004 s; real simulators also use better step rules than plain Euler, and more careful contact.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fall():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One step of the fall

        `fall(y, v, dt)` gets the height `y` of the ball above the floor in meters, its speed `v` upward in meters per second, negative while it falls, and the time step `dt` in seconds. It should give the height and the speed after one Euler step. Replace the two `...`: `new_y` from the height and the speed, and `new_v` from the speed and gravity `G`, 9.81, both with the values at the start of the step. `return new_y, new_v` gives both back as a pair. The check calls `fall(1.0, -2.0, 0.1)`, a ball at 1 m that falls at 2 m/s, and tries four other heights, speeds and steps. The picture takes five of your steps from 1 m.
        """),
        L.task("Fill in the two `...`, so `fall` takes one Euler step of `dt` for the height and the speed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fall():
    box_fall = L.code_box("fall", lines=7)
    box_fall
    return (box_fall,)


@app.cell(hide_code=True)
def check_fall(box_fall):
    result_fall = L.check("fall", box_fall.value)
    result_fall
    return (result_fall,)


@app.cell(hide_code=True)
def hints_fall():
    L.hints(
        "fall",
        [
            "Step 3 of the recipe. What changes the height in one step of `dt`, and what changes the speed?",
            "The height changes by the speed times `dt`, the speed by gravity times `dt`, downward, so minus. Use `y` and `v` as they are at the start, not `new_v`.",
            "`new_v = v - ___ * dt`",
        ],
        why="`new_y = y + v * dt` and `new_v = v - G * dt` take one Euler step for both. From 1 m at −2 m/s, one step of 0.1 s gives 0.8 m and −2.981 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bounce():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The floor

        `bounce(y, v, e)` gets the height and the speed of the ball just after a step, and `e`, the part of its speed the ball keeps in a bounce. It should give the height and the speed after the contact with the floor. `if y < 0:` asks whether the ball is below the floor. Replace the two `...`: the test whether the ball still moves down, and the new speed `v`, turned around and `e` times as large. The height stays as it is. The check calls `bounce(-0.02, -4.4, 0.75)`, a tennis ball 2 cm below the floor that moves down at 4.4 m/s, and tries six other moments. The picture shows four of them.
        """),
        L.task("Fill in the two `...`, so `bounce` turns a ball below the floor that still moves down."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bounce():
    box_bounce = L.code_box("bounce", lines=8)
    box_bounce
    return (box_bounce,)


@app.cell(hide_code=True)
def check_bounce(box_bounce):
    result_bounce = L.check("bounce", box_bounce.value)
    result_bounce
    return (result_bounce,)


@app.cell(hide_code=True)
def hints_bounce():
    L.hints(
        "bounce",
        [
            "Step 4 of the recipe. When does a ball below the floor turn around, and how fast does it go after?",
            "A ball that moves down has `v < 0`. After the bounce it moves up, so the sign flips, and it keeps `e` of its speed: multiply by `-e`.",
            "`v = ___ * v`",
        ],
        why="`if v < 0:` and `v = -e * v` turn only a ball below the floor that still moves down. At −4.4 m/s with e = 0.75, it leaves at 3.3 m/s. A ball below the floor that already moves up stays as it is; turning it again would send it back down, and keep it stuck under the floor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_simulate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The loop

        `simulate(y, v, dt, seconds, e)` gets the height and the speed at the start, the time step, how long the simulation runs, and `e`. It should give the height at the start and after every step. `heights` starts with the height at the start, and `for i in range(round(seconds / dt))` takes one step per `dt`: 400 steps for 4 s in steps of 0.01 s. In each step, replace the two `...`: first one step of the fall with `fall`, then the contact with `bounce`, each with the values it needs; `heights.append(y)` records the height. `fall` and `bounce` here are the course's own, as in exercises 1 and 2. The check calls `simulate(1.0, 0.0, 0.01, 4.0, 0.75)`, a tennis ball let go at 1 m, and tries four other balls. The picture draws your ball.
        """),
        L.task("Fill in the two `...`, so every step of `simulate` takes a step of the fall and then looks for the floor."),
    ])
    return


@app.cell(hide_code=True)
def exercise_simulate():
    box_simulate = L.code_box("simulate", lines=11)
    box_simulate
    return (box_simulate,)


@app.cell(hide_code=True)
def check_simulate(box_simulate):
    result_simulate = L.check("simulate", box_simulate.value)
    result_simulate
    return (result_simulate,)


@app.cell(hide_code=True)
def hints_simulate():
    L.hints(
        "simulate",
        [
            "Step 5 of the recipe. In which order does one step go, and what does each function need?",
            "First `fall(y, v, dt)`, then `bounce(y, v, e)`: each gives back a new pair, which goes into `y, v` again.",
            "`y, v = bounce(y, v, ___)`",
        ],
        why="`y, v = fall(y, v, dt)` and `y, v = bounce(y, v, e)` take a step and then look for the floor. With steps of 0.01 s, the tennis ball bounces up to 0.59, 0.35 and 0.21 m; with exact physics, it would reach 0.56, 0.32 and 0.18 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.md(r"""
    ### Exercise 4. Why does it miss?
    """)
    return


@app.cell(hide_code=True)
def choice_gap_cell():
    choice_gap = L.choice(
        "gap",
        question="In a simulator, a robot learned to hit a ball back just after its third bounce, with e = 0.9 for the ball. With a real tennis ball, it swings too late every time. What is the most likely cause?",
        options={
            "right": "The reality gap: the real ball keeps less speed, so its third bounce comes sooner",
            "dt": "A time step that was too large, since that makes a simulated ball bounce higher than a real one",
            "practice": "Too little training: more tries in the same simulator will teach it the real ball",
        },
        correct="right",
        why={
            "right": "In the figure of the idea, the real ball hits the floor for the third time at 1.64 s, and the simulated one at 2.00 s: the robot swings 0.36 s late. Measure the real ball and give the simulator its e, or train with many values of e.",
            "dt": "A step that is too large does add energy: but with steps of 0.002 s, as in MuJoCo, would a ball with e = 0.9 bounce like a tennis ball?",
            "practice": "More tries in the same simulator teach the timing of e = 0.9 even better: does that bring the robot closer to the real ball?",
        },
    )
    choice_gap
    return (choice_gap,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Robots have been tried out in computers for decades. In 1995, Nick Jakobi, Phil Husbands and Inman Harvey at the University of Sussex wrote an early paper on the reality gap, on controllers for robots evolved in simulation, and on the role of noise in the simulator. Andrew Howard and Nate Koenig began Gazebo in 2002 at the University of Southern California, to simulate several robots at once. In 2012, Emo Todorov, Tom Erez and Yuval Tassa presented MuJoCo, a physics engine for control; Google DeepMind bought it in October 2021 and made it open source in May 2022. In 2017, Josh Tobin, Pieter Abbeel and others trained a model on simulated images with random colors and textures that look nothing like reality: “With enough variability in the simulator, the real world may appear to the model as just another variation.” In 2019, a robot hand of OpenAI turned a Rubik's cube to its solution with a model trained only in simulation, on roughly 13,000 years of simulated experience. And in 2021, Nikita Rudin and others at ETH Zurich and NVIDIA simulated 4,096 four-legged ANYmal robots at once on one GPU, and trained them to walk on flat ground in under four minutes.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Change one small step at a time: differential equations](/course/open/math-euler-steps?lang=en), you took Euler steps for one quantity; here two quantities step together, the height and the speed, and a contact turns the ball at the floor. In [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en), you read the kind of file a simulator such as MuJoCo builds its world from. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Show it how: learning from demonstration*, you show a robot a movement a few times, average the recordings into one, and stretch it toward a new goal.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gap, result_bounce, result_fall, result_simulate):
    L.wrap_up(result_fall, result_bounce, result_simulate, choice_gap)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
