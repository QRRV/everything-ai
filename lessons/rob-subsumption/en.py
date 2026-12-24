# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-subsumption. Route: course/route/lessen/robotica.yaml. Checks, the room, the robot and its three levels, the runs, the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-subsumption", "en")
    C = L.checks   # the room and the robot, the course's wander, follow_wall, avoid and subsume, and the runs


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en) and [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sensor():
    quick_sensor = L.choice(
        "quick-sensor",
        question="A robot measures how far away the wall in front of it is. What kind of sensor does that?",
        options={
            "right": "An exteroceptive sensor",
            "proprio": "A proprioceptive sensor",
            "encoder": "A wheel encoder, which counts how far each wheel has turned",
        },
        correct="right",
        why={
            "right": "The sensor measures the world around the robot, the wall, and not the robot itself.",
            "proprio": "A proprioceptive sensor measures the robot itself, such as how far its wheels have turned: is a wall part of the robot? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
            "encoder": "A wheel encoder counts the ticks of a wheel: does that say where a wall is? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
        },
    )
    quick_sensor
    return (quick_sensor,)


@app.cell(hide_code=True)
def quick_check_spot():
    quick_spot = L.choice(
        "quick-spot",
        question="A robot on two wheels drives with v = 0 m/s and ω = 1.5 rad/s. What does it do?",
        options={
            "right": "It turns on the spot",
            "circle": "It drives a circle with a radius of 1.5 m",
            "straight": "It drives straight ahead at 1.5 m/s, without turning at all",
        },
        correct="right",
        why={
            "right": "With no speed forward, the robot only turns: 1.5 rad every second, without leaving its spot.",
            "circle": "A circle needs a speed forward as well as a turn rate: what is v here? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "straight": "ω is the turn rate and v the speed forward: which of the two is 0? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_spot
    return (quick_spot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot that first builds a map of the world, then plans every move and only then acts, in the classic cycle of sense-plan-act, is only as good as its map, and the world keeps changing. Many robots do without a map for much of what they do: a robot vacuum bumps into the leg of a chair, turns and drives on, and cleans the edge of a room by following the walls. **Behavior-based robotics** builds a robot from simple behaviors, each a short rule from what the sensors read to what the motors do: **reactive control**, with no model of the world in between. Stacked in levels, with a higher level overriding a lower one, a few such rules make a robot that behaves sensibly in a room it has never seen.

    **An everyday example.** On a bike, you pedal along without thinking about it. A pothole ahead makes you steer around it, and a car pulling out in front of you makes you brake, whatever your legs were doing. The brake overrides the pedaling, and none of it needs a map.
    """)
    return


@app.cell(hide_code=True)
def predict_walls():
    guess_walls = L.guess(
        "walls",
        question="A robot in a room with a box has three levels of behavior, each a rule of a few lines, and no map or plan: wander straight ahead, follow a wall on the right, and turn away from what is close ahead. What does it do in 60 s?",
        options={
            "right": "It drives along the walls without touching anything",
            "box": "It drives into the box within a few seconds",
            "spin": "It turns on the spot again and again, since the three rules contradict each other",
        },
        reveal="**It drives along the walls without touching anything.** Wander takes it straight toward the box. Closer than 0.4 m, avoid turns it left on the spot; follow the wall then keeps the box on its right, until the box ends and wander takes it to the wall at the top. From there, it follows the walls, and in 60 s it goes almost once around the room, along 14.0 m. No rule says to drive along the walls: that comes from the three levels together.",
    )
    guess_walls
    return (guess_walls,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The robot of this lesson is round, 30 cm across, the size of a robot vacuum. It drives in a room of 4 by 3 m with a box of 50 by 50 cm, and starts at (0.8, 0.8) with heading 0.3 rad. It has three distance sensors, each looking in a cone: to the left, ahead and to the right. The cone ahead is 60° wide, the two on the sides 30°. Each sensor gives the smallest distance it sees along 7 rays, up to 2 m, and the reading `seen` is a dict such as `{"left": 1.5, "ahead": 1.47, "right": 0.8}`. Ten times a second, the robot reads its sensors and picks a pair of speeds (v, ω), as in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).

        Its control is three **behaviors**, stacked in levels:

        - level 0, **wander**: always proposes to drive straight ahead at 0.3 m/s;
        - level 1, **follow the wall**: when a wall is within 0.8 m on the right, proposes to drive along it at 0.25 m/s, steering toward it beyond 0.45 m and away from it within 0.3 m;
        - level 2, **avoid**: when something is closer than 0.4 m ahead, proposes to turn left on the spot at 1.5 rad/s.

        Each level reads the sensors itself and proposes a pair of speeds, or has nothing to say: `None`. A level that proposes something overrides every level below it: the robot drives the proposal of the highest level that has one. That is the core of the **subsumption architecture** of Rodney Brooks: a higher level subsumes the levels below it. No level knows a map, a plan or the other levels: this is reactive control, straight from the sensors to the wheels.

        Below: the levels, and three runs of 60 s: level 0 alone, levels 0 and 2, and all three. The color of the trail shows which level drives; a blue dot is a turn on the spot by avoid.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Level 0 alone drives straight into the box after 4.4 s. With level 2 on top, the robot turns away whenever something is closer than 0.4 m ahead, 36 times in 60 s: it bounces from wall to wall along 16.0 m without touching anything. With all three levels, follow the wall drives 79% of the time: the robot follows the box on its right, finds the wall at the top, and drives along the walls, almost once around the room, along 14.0 m.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **behavior-based robotics** | building a robot's control from simple behaviors that each react to the sensors, instead of from a map and a plan | |
        | **reactive control** | control that goes straight from what the sensors read now to the motors, with no model of the world in between | |
        | behavior | a short rule from what the sensors read to a proposal for the motors | `avoid(seen)` |
        | level | the place of a behavior in the stack: a higher level overrides the levels below it | |
        | **subsumption architecture** | Rodney Brooks's way to stack behaviors in levels, where a higher level takes over from a lower one | `subsume(proposals)` |
        | proposal | the pair of speeds (v, ω) a level wants the robot to drive, or `None` | `(0.0, 1.5)` |
        | `is not None` | `True` when a value is anything other than `None` | `x is not None` |
        """),
        L.watch_out("The word layer means two things in this course. Brooks called the levels of a robot like this one layers, and many texts about robots still do. In the lessons about neural networks, a layer is one step of a network. The two have nothing to do with each other: this lesson says level."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To drive a robot with behaviors stacked in levels:

    1. Read the three sensors: each gives the smallest distance along its rays, up to 2 m.
    2. Give the reading to every level: each proposes a pair of speeds (v, ω), or `None` when it has nothing to say.
    3. Go up the levels from level 0: every proposal that is not `None` replaces the one before. What is left is the proposal of the highest level that has one; with none at all, stand still.
    4. Drive that pair for one Euler step of 0.1 s.
    5. Do it again, ten times a second.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell does three small parts of the recipe: the reading of the sensor ahead for step 1, one Euler step of a turn on the spot for step 4, and the test of step 3 on a list of proposals. Run the cell.
    """)
    return


@app.cell
def example_steps():
    import math

    _rays = [0.52, 0.47, 0.44, 0.43, 0.45, 0.49, 0.56]
    print(min(_rays))

    _x, _y, _heading = 1.87, 1.09, 0.3
    _v, _w = 0.0, 1.5
    _x = _x + _v * math.cos(_heading) * 0.1
    _y = _y + _v * math.sin(_heading) * 0.1
    _heading = _heading + _w * 0.1
    print(_x, _y, round(_heading, 2))

    _proposals = [(0.3, 0.0), None, (0.0, 1.5)]
    print(_proposals[1] is not None, _proposals[2] is not None)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The sensor ahead reads the smallest of its seven rays: 0.43 m. A turn on the spot at v = 0 and ω = 1.5 rad/s leaves x and y where they are, and turns the heading by 0.15 rad in one step: from 0.3 to 0.45 rad. Of the three proposals, level 1 has nothing to say: `is not None` gives `False` for it, and `True` for level 2.

    Below, the run with all three levels, from the start to 60 s: the trail in the color of the level that drove it, the robot in the color of the level that drives it now, and the cones of its three sensors, each as far as it reads. Under it, what the sensors read and which level wins. Drag the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Time (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Find a few moments when avoid turns the robot: what does the sensor ahead read then?")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At the start, a wall is 0.80 m to the right, just within reach of follow the wall, which steers toward it for one tenth of a second; then wander drives straight toward the box. At 3.7 s, 0.37 m from the box, avoid takes over and turns the robot left on the spot. Once the box is on the right, follow the wall keeps it there, along the left side of the box, until the box ends at 6.7 s and wander drives on to the wall at the top. From 9.8 s on, follow the wall drives along the walls of the room. In each corner, avoid turns the robot left a few times, and in 60 s the robot goes almost once around the room. Follow the wall drives 79% of the time, wander 12% and avoid 9%.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_avoid():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Avoid

        `avoid(seen)` is level 2. It gets `seen`, a dict with what the three sensors read, in meters: `seen["left"]`, `seen["ahead"]` and `seen["right"]`. When something is closer than `NEAR` = 0.4 m ahead, it should propose to turn left on the spot at `TURN` = 1.5 rad/s: a pair (v, ω) with no speed forward. Otherwise it has nothing to say, and the last line gives `None`. Replace the two `...`: the test, and the pair. The check calls `avoid({"left": 1.5, "ahead": 0.35, "right": 0.6})` and tries five other readings. The picture lets your `avoid` drive the robot for 60 s, above the course's `wander`.
        """),
        L.task("Fill in the two `...`, so `avoid` turns the robot away from what is close ahead."),
    ])
    return


@app.cell(hide_code=True)
def exercise_avoid():
    box_avoid = L.code_box("avoid", lines=10)
    box_avoid
    return (box_avoid,)


@app.cell(hide_code=True)
def check_avoid(box_avoid):
    result_avoid = L.check("avoid", box_avoid.value)
    result_avoid
    return (result_avoid,)


@app.cell(hide_code=True)
def hints_avoid():
    L.hints(
        "avoid",
        [
            "Which of the three readings in `seen` says how close something is ahead, and with which number do you compare it?",
            "The test compares `seen[\"ahead\"]` with `NEAR`. Turning on the spot is a pair with speed 0 and turn rate `TURN`: positive, so to the left.",
            "`if seen[\"ahead\"] < NEAR:` and `return ___`",
        ],
        why="`if seen[\"ahead\"] < NEAR:` and `return (0.0, TURN)`: 0.35 m ahead is closer than 0.4 m, so `avoid` proposes to turn left on the spot at 1.5 rad/s. With 1.2 m ahead, it gives `None`, and a lower level gets its turn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_subsume():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Subsume

        `subsume(proposals)` gets the `proposals` of the levels in a list, with level 0 first and the highest level last: a pair (v, ω) from a level that proposes something, `None` from a level with nothing to say. It should give the `action` the robot drives: the proposal of the highest level that has one. `action` starts as `(0.0, 0.0)`, standing still, for when no level proposes anything, and the loop `for proposal in proposals` goes up the levels one by one. Replace the two `...`: the test that `proposal` is not `None`, and what `action` becomes then. The check calls `subsume([(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)])` and tries eight other lists. The picture drives the robot for 60 s with the course's three levels and your `subsume`.
        """),
        L.task("Fill in the two `...`, so `subsume` gives the proposal of the highest level that has one."),
    ])
    return


@app.cell(hide_code=True)
def exercise_subsume():
    box_subsume = L.code_box("subsume", lines=8)
    box_subsume
    return (box_subsume,)


@app.cell(hide_code=True)
def check_subsume(box_subsume):
    result_subsume = L.check("subsume", box_subsume.value)
    result_subsume
    return (result_subsume,)


@app.cell(hide_code=True)
def hints_subsume():
    L.hints(
        "subsume",
        [
            "Step 3 of the recipe, and the third part of the worked example: what did `is not None` give for a pair, and what for `None`?",
            "The loop goes up from level 0. When a `proposal` is not `None`, it becomes the `action`; a higher level with a proposal replaces it again later in the loop.",
            "`if proposal is not None:` and `action = ___`",
        ],
        why="`if proposal is not None:` and `action = proposal`: the last proposal that is not `None` is the one of the highest level that has one. For `[(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)]`, avoid wins: `(0.0, 1.5)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Follow the wall

        `follow_wall(seen)` is level 1: from the reading `seen`, it keeps a wall on the robot's right at `SPEED` = 0.25 m/s, between `CLOSE` = 0.3 m and `WIDE` = 0.45 m from it. `right` is what the sensor on the right reads. Further than `FAR` = 0.8 m, the level has no wall to follow, and nothing to say. Further than `WIDE`, it steers right, toward the wall; closer than `CLOSE`, it steers left, away from it; both at `BEND` = 0.4 rad/s. A positive turn rate turns the robot left. In between, it drives straight on: `(SPEED, 0.0)`. Replace the three `...`. The check calls `follow_wall({"left": 2.0, "ahead": 1.1, "right": 0.6})` and tries seven other readings. The picture drives the robot for 60 s with your `follow_wall` between the course's `wander` and `avoid`.
        """),
        L.task("Fill in the three `...`, so `follow_wall` keeps a wall on the right."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow_wall", lines=18)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow_wall", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow_wall",
        [
            "When `follow_wall` has nothing to say, which level gets to drive? What does a level give when it has nothing to say?",
            "Far from every wall, the level gives `None`. Steering right, toward a wall on the right, is a negative turn rate, `-BEND`; steering left, away from it, is `BEND`.",
            "`return None`, `return (SPEED, -BEND)` and `return (SPEED, ___)`",
        ],
        why="`return None`, `return (SPEED, -BEND)` and `return (SPEED, BEND)`: 0.6 m from the wall is further than 0.45 m, so the robot steers right, toward it, at 0.25 m/s. Far from every wall, `None` lets wander drive.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_order():
    mo.md(r"""
    ### Exercise 4. Swap two levels
    """)
    return


@app.cell(hide_code=True)
def choice_order_cell():
    choice_order = L.choice(
        "order",
        question="In the course's robot, `avoid` is level 2 and `follow_wall` level 1. What happens when you swap the two, so `follow_wall` is the highest level?",
        options={
            "right": "The robot drives into a wall",
            "same": "Nothing changes, since the two levels never propose something at the same moment",
            "stop": "The robot stops in front of the first wall",
        },
        correct="right",
        why={
            "right": "When the robot comes to a wall at an angle, the wall is ahead and on the right at once. Follow the wall then proposes to drive along it, and from the top it overrides avoid: the robot never turns away, and after 11.3 s it hits the wall at the top.",
            "same": "Near a wall that is both ahead and on the right, which levels propose something?",
            "stop": "Which level would make the robot stand still, and which level wins next to a wall?",
        },
    )
    choice_order
    return (choice_order,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1986, Rodney Brooks of MIT described the subsumption architecture in "A Robust Layered Control System for a Mobile Robot", in the IEEE Journal of Robotics and Automation. Instead of one program that senses, plans and then acts, a robot got levels of simple behaviors, each linked straight to its sensors and motors. Each new level went on top of a robot that already worked, and could take over from the levels below it. Brooks's robot Allen, built at MIT in the late 1980s, had sonar distance sensors and odometry on board. Its lowest level avoided contact with objects, the next one wandered aimlessly without hitting obstacles, and the third explored: unlike in this lesson, avoiding was the lowest level there. Genghis, a robot with six legs from the same lab, walked with levels such as standing up, a simple walk, lifting a leg, and steered prowling. In 2002, Joseph Jones and Philip Mass filed a patent for iRobot on a vacuum robot with a behavior-based architecture: an arbiter selects which behavior gets control, among them spiraling over one spot, following a wall, and bouncing off obstacles.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), sensors measured the world around a robot, and in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en), a pair of speeds moved its pose. Here, three behaviors each turned a reading straight into a pair of speeds, and stacked in levels, they drove a robot along the walls of a room with no map and no plan. The domain *Robotics and embodied AI* builds on this: in the next lesson, *States and trees: how a robot chooses what to do next*, a robot switches between whole tasks, such as cleaning and going back to its dock.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_order, result_avoid, result_follow, result_subsume):
    L.wrap_up(result_avoid, result_subsume, result_follow, choice_order)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
