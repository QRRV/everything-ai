# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-learning-from-demonstration. Route: course/route/lessen/robotica.yaml. Checks, the recordings, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-learning-from-demonstration", "en")
    C = L.checks   # the three recordings, the movement the robot keeps, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_leader():
    quick_leader = L.choice(
        "quick-leader",
        question="A person shows the SO-101 a task with its leader-follower arm. What does the hand move, and what does the other arm do?",
        options={
            "right": "The hand moves the leader, and the follower copies its angles",
            "follower": "The hand moves the follower, and the leader writes down what it did",
            "both": "The hand moves both arms at once, one in each hand, so they stay in step",
        },
        correct="right",
        why={
            "right": "The motors of the leader have their torque off: the hand moves it freely, and its motors only report their angles. Many times a second, the follower gets those angles as its goal and turns to them.",
            "follower": "Which arm has its torque off, so a hand can move it freely? See [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en).",
            "both": "The follower has its own motors that push: does it need a hand of its own? See [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en).",
        },
    )
    quick_leader
    return (quick_leader,)


@app.cell(hide_code=True)
def quick_check_action():
    quick_action = L.choice(
        "quick-action",
        question="A frame of a recording holds `observation.state` and `action`. Which of the two says what the person asked for?",
        options={
            "right": "`action`, the angles of the leader",
            "state": "`observation.state`, the angles of the follower",
            "time": "Neither: what the person asked for is in the `timestamp` of the frame",
        },
        correct="right",
        why={
            "right": "The hand moves the leader, so its angles say what the person wants: the action. The angles of the follower are what the robot does and observes: the state. This lesson learns from such recordings.",
            "state": "The follower turns at most a limit per frame, so it can fall behind: whose angles say what the person wants? See [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en).",
            "time": "The timestamp says when a frame was saved: which value in it comes from the hand? See [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en).",
        },
    )
    quick_action
    return (quick_action,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    To program a movement, an engineer writes down every angle of every joint, and does it again for every new task. Showing is faster: a person moves the arm once, and the robot keeps the movement. But a person never moves the same way twice: one time faster, one time slower, each time with its own small wiggles. In this lesson you take three recordings of one movement, put them on one clock, average them into the movement a robot keeps, and stretch that movement toward a new goal.

    **An everyday example.** A dance teacher shows a step a few times, once quickly, once slowly. You do not copy one of those times exactly: you keep what they have in common, at your own pace, and on a bigger floor you make the same step a little longer.
    """)
    return


@app.cell(hide_code=True)
def predict_clock():
    guess_clock = L.guess(
        "clock",
        question="A person moved a robot arm from 20° to about 80° three times: in 1.5 s, in 2.0 s and in 2.4 s, recorded at 10 angles per second. You average the three recordings frame by frame, as long as all three have an angle: 16 frames. Where does that average end?",
        options={
            "right": "Near 72°, short of the goal",
            "goal": "Near 80°, since all three recordings end near 80°",
            "past": "Past 80°, since the quick recording is done first and pulls the average up",
        },
        reveal="**Near 72°.** At frame 15 the quick recording has arrived, at 79°, but the steady one is at 74° and the slow one at 64.2°: those two are still on their way. Frame by frame, the average mixes different moments of the movement. The idea below puts the recordings on one clock first.",
    )
    guess_clock
    return (guess_clock,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Show, don't program.** In **learning from demonstration**, a robot learns a task from examples a person shows it, instead of from code that spells out every movement. The older name is programming by demonstration; today you also hear imitation learning. A person can show a movement in two ways. In **kinesthetic teaching**, the person takes the robot by the arm and moves it, while the robot records its own joints; robot arms made to work beside people have a mode for it, which Universal Robots calls Freedrive. In teleoperation, the person steers the robot from a distance, as with the leader-follower arm of the SO-101.

        | | Kinesthetic teaching | Teleoperation |
        |---|---|---|
        | **How** | move the robot itself by hand | steer it with a second arm, a joystick or a VR headset |
        | **Good** | direct: no second device, and the hand feels what the robot touches | at a distance, even for a robot too heavy or too dangerous to hold |
        | **Hard** | the person stands beside the robot and moves its weight | the person feels less of what the robot touches |

        **Many recordings, one movement.** Below, three recordings of the same movement of one joint, from 20° to about 80°, at 10 angles per second. They take 1.5 s, 2.0 s and 2.4 s, so they hold 16, 21 and 25 angles. Frame by frame they do not compare: at 0.5 s, frame 5 of each, the quick one is nearly halfway and the slow one has barely started.
        """),
        mo.Html(C.takes_html(L.lang)),
        mo.md(r"""
        **One clock.** So first put each recording on the same clock: let it run from 0, its start, to 1, its end, and take the same number of points `n` from each, evenly spread from its first frame to its last. Point `k` of `n` falls at the same part of the way in every recording. In a recording of 16 angles, frames 0 to 15, with `n` = 21 points, point 10 falls at frame 7.5: between frame 7 and frame 8. A point between two frames takes the angle on the straight line from one to the other, here halfway between 44.6° and 52.2°: 48.4°. Filling in values between known ones like this is called interpolation.
        """),
        mo.Html(C.lined_html(L.lang)),
        mo.md(r"""
        On one clock the three recordings agree: at a quarter of the way, all three are near 26°. Their mean, point by point, is the movement the robot keeps: from 20° to 80° in 21 points, 2 s at 10 per second. The small wiggles of three hands mostly cancel out. This lesson stretches each recording evenly; a person who hesitates halfway is slow in one part only, and *dynamic time warping*, a method of 1978 for recognizing spoken words, lines up such recordings part by part.

        **A movement primitive.** A **movement primitive** is a movement kept as one building block, with a start, a goal and a shape, that a robot can run again toward another goal, or in another time. The simplest way to reach a new goal is to stretch: every angle keeps its place between the start and the end. An angle halfway to 80° goes halfway to the new goal. In numbers, scale = (goal − start) / (end − start), and every angle y becomes start + (y − start) · scale. Toward 110° from 20°, the scale is (110 − 20) / (80 − 20) = 1.5. Dynamic movement primitives do the same with a spring that pulls toward the goal and a learned push that gives the shape: a new goal scales the push, so the movement stretches, and a time constant makes it faster or slower.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **learning from demonstration** | a robot learns a task from examples a person shows it, instead of from code that spells out every movement | `average(demos, n)` |
        | **kinesthetic teaching** | showing a movement by moving the robot itself by hand, while it records its own joints | — |
        | **frame** | one moment of a recording, here 10 per second | `demo[i]` |
        | **one clock** | every recording as `n` points, evenly spread from its first frame to its last | `align(demo, n)` |
        | **movement primitive** | a movement kept as a building block with a start, a goal and a shape, which a robot can run toward a new goal | `reach(path, goal)` |
        | **scale** | how many times as far from the start the new movement goes as the old one | `(goal - start) / (path[-1] - start)` |
        """),
        L.watch_out("Average only recordings of the same movement, done the same way. If one person goes left around a cup and another goes right, the mean goes straight through the cup. And a robot that copies a person copies the mistakes too: it learns what was shown, not more."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To teach a robot a movement by showing it:

    1. Show the movement a few times, by hand or by teleoperation, and record the angles of the joints at a fixed rate.
    2. Put every recording on one clock: `n` points, evenly spread from its first frame to its last, with the angle on the straight line between two frames.
    3. Take the mean at every point: that is the movement to keep.
    4. For a new goal, stretch the movement away from its start: scale = (goal − start) / (end − start).
    5. Check the speed: a stretched movement in the same time goes faster. Give it more time if a motor cannot keep up.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, for one point: a quarter of the way. The quick recording has 16 angles, frames 0 to 15, so a quarter of the way falls at frame 0.25 · 15 = 3.75: three quarters of the way from frame 3 to frame 4. The cell works out, for each recording, its number of angles, its seconds and the frame where a quarter of the way falls; then the angle of the quick recording there, from its frames 3 and 4, 24.0° and 27.5°. Run the cell.
    """)
    return


@app.cell
def example_quarter():
    _lengths = [16, 21, 25]   # how many angles each recording holds
    for _n in _lengths:
        print(_n, (_n - 1) / 10, 0.25 * (_n - 1))
    _a, _b = 24.0, 27.5       # the quick recording at frame 3 and at frame 4
    print(round(_a + 0.75 * (_b - _a), 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A quarter of the way falls at frame 3.75 of the quick recording, at frame 5.0 of the steady one and at frame 6.0 of the slow one. There the three are at 26.6°, 26.5° and 25.7°: close together. At the same time, 0.5 s, frame 5 of each, they are at 32.1°, 26.5° and 23.5°.

    Below, the slider sets a new goal for the movement the robot learned, from 30° to 150°, in the same 2 s. The motor of this arm turns at most 90° per second.
    """)
    return


@app.cell(hide_code=True)
def explore_goal_cell():
    explore_goal = L.explore("goal", "New goal (°)", lambda _v: C.goal_frame(_v, L.lang),
                             start=C.GOAL, values=list(C.GOALS), role="",
                             task="Find the largest goal the arm can reach in 2 s without going faster than 90° per second.")
    explore_goal
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to 110°, the stretched movement stays under 90° per second: 83.9 at its fastest. At 120° it needs 93.2. Stretching keeps the time and the shape, so a goal twice as far from the start needs a movement twice as fast. A movement primitive can also stretch in time: give the same movement 3 s instead of 2, and every speed drops to two thirds.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_align():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One clock

        `align(demo, n)` gets a recording `demo`, a list of angles in degrees, one per frame, and a number of points `n`. It should give `n` angles, evenly spread from the first frame of the recording to the last. For every `k` in `range(n)`, point `k` falls at frame `t`, the same part of the way: point 0 at frame 0, point `n - 1` at the last frame, `len(demo) - 1`. `int(t)` drops the decimals, and `i = min(int(t), len(demo) - 2)` is the frame just before `t`; `min` keeps `i` below the last frame, so `demo[i + 1]` always exists. Replace the two `...`: `t`, and the way from `demo[i]` to the next angle, of which the point goes the part `t - i`. `points` collects the angles. The check calls `align(QUICK, 21)`, the quick recording of 16 angles to 21 points, and tries six other recordings. The picture draws your points over the recording.
        """),
        L.task("Fill in the two `...`, so `align` puts a recording on a clock of `n` points."),
    ])
    return


@app.cell(hide_code=True)
def exercise_align():
    box_align = L.code_box("align", lines=10)
    box_align
    return (box_align,)


@app.cell(hide_code=True)
def check_align(box_align):
    result_align = L.check("align", box_align.value)
    result_align
    return (result_align,)


@app.cell(hide_code=True)
def hints_align():
    L.hints(
        "align",
        [
            "Step 2 of the recipe. Point `k` lies `k / (n - 1)` of the way: at which frame is that, in a recording whose last frame is `len(demo) - 1`?",
            "`t` is that part of the way times the last frame. Between frame `i` and frame `i + 1`, the angle goes from `demo[i]` toward `demo[i + 1]`: the way is the next angle minus this one.",
            "`t = k * (len(demo) - 1) / ___`",
        ],
        why="`t = k * (len(demo) - 1) / (n - 1)` and `(demo[i + 1] - demo[i])` put point `k` at the same part of the way in any recording, on the straight line between two frames. Point 10 of 21 falls at frame 7.5 of the quick recording: 48.4°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_average():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The mean

        `average(demos, n)` gets a list of recordings `demos` and a number of points `n`. It should give the movement the robot keeps: the mean of the recordings, point by point. The first loop puts every `demo` on one clock with `align`, the course's own, as in exercise 1, and collects them in `lined`. Then, for every point `k` in `range(n)`, `total` adds up one angle of each lined-up recording `points`. Replace the two `...`: the angle of `points` at point `k`, and the mean that goes into `mean`. The check calls `average(DEMOS, 21)`, the three recordings `QUICK`, `STEADY` and `SLOW` to 21 points, and tries five other sets. The picture draws your mean over the three recordings.
        """),
        L.task("Fill in the two `...`, so `average` gives the mean of the lined-up recordings at every point."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average():
    box_average = L.code_box("average", lines=13)
    box_average
    return (box_average,)


@app.cell(hide_code=True)
def check_average(box_average):
    result_average = L.check("average", box_average.value)
    result_average
    return (result_average,)


@app.cell(hide_code=True)
def hints_average():
    L.hints(
        "average",
        [
            "Step 3 of the recipe. `points` is one lined-up recording: which of its angles belongs to point `k`? And what turns a total into a mean?",
            "Add `points[k]` to the total. Divide the total by the number of recordings: `len(lined)`, not `n`, which counts points.",
            "`mean.append(total / ___)`",
        ],
        why="`points[k]` and `total / len(lined)` give the mean of the lined-up recordings at every point. For the three recordings it runs from 20° to 80° in 21 points, and is 49.9° halfway.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A new goal

        `reach(path, goal)` gets a movement `path`, a list of angles from `path[0]` to `path[-1]`, and a new `goal`. It should give the same movement stretched away from its start, so that it ends at `goal`. `start` is the first angle. Replace the two `...`: `scale`, how many times as far from `start` the new movement goes as the old one, and the new angle of each `y`, which keeps its place between `start` and the end. `moved` collects the new angles. The check calls `reach(MEAN, 110)`, the movement the robot learned toward 110°, and tries six other movements. The picture draws your movement.
        """),
        L.task("Fill in the two `...`, so `reach` stretches a movement away from its start toward `goal`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reach():
    box_reach = L.code_box("reach", lines=9)
    box_reach
    return (box_reach,)


@app.cell(hide_code=True)
def check_reach(box_reach):
    result_reach = L.check("reach", box_reach.value)
    result_reach
    return (result_reach,)


@app.cell(hide_code=True)
def hints_reach():
    L.hints(
        "reach",
        [
            "Step 4 of the recipe. How far is the goal from the start, and how far the end of the path? The scale is the one divided by the other.",
            "`scale = (goal - start) / (path[-1] - start)`. Then stretch the distance of each angle from the start, `y - start`, and add the start back.",
            "`moved.append(start + (y - start) * ___)`",
        ],
        why="`(goal - start) / (path[-1] - start)` and `start + (y - start) * scale` keep the start and stretch every angle away from it. Toward 110°, the scale is 1.5, and the movement reaches 83.9° per second at its fastest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wave():
    mo.md(r"""
    ### Exercise 4. A wave
    """)
    return


@app.cell(hide_code=True)
def choice_wave_cell():
    choice_wave = L.choice(
        "wave",
        question="A person shows a wave: the arm goes from 20° up to 80° and back down to 20°. What happens with `reach(wave, 30)`, to end the wave at 30°?",
        options={
            "right": "Python stops: `scale` divides by 0",
            "tilt": "The wave comes out the same, tilted a little so it ends at 30°",
            "flat": "The wave flattens to a line from 20° to 30°, since the goal is close to the start",
        },
        correct="right",
        why={
            "right": "For the wave, `path[-1] - start` is 20 − 20 = 0, and `scale` divides by it: a ZeroDivisionError. Dynamic movement primitives have the same weak spot for a movement that ends where it starts. One way out is to measure the size of a movement in another way, such as the distance from the start to its highest point.",
            "tilt": "Tilting adds a little more at every point: does `reach` add, or multiply by `scale`? And what is `path[-1] - start` for the wave?",
            "flat": "A goal near the start does shrink a movement: but what is the distance from `start` to `path[-1]` for this wave, and what does `scale` divide by?",
        },
    )
    choice_wave
    return (choice_wave,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Showing a robot what to do is older than robot learning. In 1967, the Norwegian wheelbarrow factory Trallfa let a robot paint its own wheelbarrows, and in 1969 it sold the first one, to enamel bathtubs in Sweden. A painter led the arm through the job by hand, and the robot recorded the movement on magnetic tape and played it back. In 1997, Christopher Atkeson and Stefan Schaal showed a SARCOS arm in Kyoto how to swing up a pendulum. Copying the single demonstration failed: the pendulum did not get halfway up. But the robot learned what the demonstration aimed for, and a model of the task from its own tries, and it succeeded after a few of them. In 2002, Auke Ijspeert, Jun Nakanishi and Stefan Schaal let a humanoid robot copy tennis swings with movements built from dynamical systems, soon called dynamic movement primitives. In 2013, Alexandros Paraschos and others kept the spread around the mean as well, learned from several demonstrations: probabilistic movement primitives. And in 2023, Tony Zhao, Chelsea Finn and others taught the two arms of ALOHA fine tasks with both hands: 80 to 90% success from about 10 minutes of demonstrations, 50 per task.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Tools and cheap robots to practice on](/course/open/rob-tools-and-platforms?lang=en), you recorded the angles of a leader arm, frame by frame; here several such recordings become one movement that reaches new goals. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Seeing, reading, acting: vision-language-action models*, a large model learns from many thousands of demonstrations at once, with camera images and an instruction in words, and writes its actions as tokens.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_wave, result_align, result_average, result_reach):
    L.wrap_up(result_align, result_average, result_reach, choice_wave)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
