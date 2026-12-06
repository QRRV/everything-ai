# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-degrees-of-freedom. Route: course/route/lessen/robotica.yaml. Checks, the arm, the box, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-degrees-of-freedom", "en")
    C = L.checks   # the arm of two links, the box beside it, the stops of the slider, the course's grubler and hand


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gear():
    quick_gear = L.choice(
        "quick-gear",
        question="A motor turns at 1200 rpm behind a gearbox of 40:1. How fast does the joint turn?",
        options={
            "right": "30 rpm",
            "times": "48,000 rpm, since the gearbox multiplies the speed of the motor by 40",
            "same": "1200 rpm",
        },
        correct="right",
        why={
            "right": "A gearbox of 40:1 turns the joint 40 times slower than the motor, with about 40 times the torque: 1200 / 40 = 30 rpm.",
            "times": "A gearbox trades speed for torque: does the joint turn faster or slower than the motor? See [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en).",
            "same": "Then the gearbox would do nothing: what does a ratio of 40:1 do to the speed? See [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en).",
        },
    )
    quick_gear
    return (quick_gear,)


@app.cell(hide_code=True)
def quick_check_glass():
    quick_glass = L.choice(
        "quick-glass",
        question="A robot has to lift large sheets of glass from a stack. Which gripper fits best?",
        options={
            "right": "A suction cup",
            "fingers": "Two hard fingers, since glass is hard enough to squeeze at its edges",
            "soft": "Soft fingers",
        },
        correct="right",
        why={
            "right": "A sheet of glass has a large, flat and smooth side: just what a suction cup needs. Fingers would have to reach under the sheet, or squeeze its thin edge.",
            "fingers": "Glass is hard, and it breaks under a squeeze at one spot: which gripper holds a flat, smooth side? See [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en).",
            "soft": "Soft fingers take what bruises or crumbles: can they get around a large, flat sheet? See [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en).",
        },
    )
    quick_glass
    return (quick_glass,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en), a motor turned one joint. A robot has many joints, wheels or propellers, and before you can steer it, you need to know in how many ways it can move at all. A train moves along its track in one way, a robot vacuum over the floor in three, and a drone through the air in six. A flat arm with two hinges needs two numbers, one angle for each hinge. In this lesson you count the degrees of freedom of arms, vehicles and loops of bars, place the hand of an arm of two links with sines and cosines, and draw every setting of that arm as one point in a square: its configuration space.

    **An everyday example.** A door turns on its hinges: one number, how far it is open, says where every part of the door is. A drawer slides, and again one number is enough. A piece on a chessboard needs two, its column and its row, and a pencil lying on a table needs three: two for where it lies, and one for which way it points.
    """)
    return


@app.cell(hide_code=True)
def predict_loop():
    guess_loop = L.guess(
        "four-bar",
        question="Four bars are joined in a loop by four hinges, and one of the bars is fixed to the ground. Each hinge lets the two bars it joins turn. In how many independent ways can this loop move?",
        options={
            "right": "In one way",
            "four": "In four ways: one for every hinge, since each hinge can turn on its own",
            "none": "Not at all: a closed loop is rigid",
        },
        reveal="**In one way.** The three bars that can move have 3 freedoms each in the plane, 9 in all: two for where a bar is, and one for which way it points. Each hinge pins two bars together at one point and takes 2 of those freedoms: 9 − 4 · 2 = 1. Turn one hinge, and the other three have to follow. This loop is called a four-bar linkage, and machines use it to turn one motion into another.",
    )
    guess_loop
    return (guess_loop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The **degrees of freedom** of a robot, DoF for short, are how many numbers you need to say exactly where all its parts are. A body that slides around on a flat table has three: x and y for where it is, and one angle for which way it points. A body that moves freely through space has six: x, y and z, and three angles for how it is turned.

        Robots get their motion from joints. A **revolute joint** is a hinge: the two parts it joins can only turn about one axis, as a door turns on its hinges, and one number, the angle, says how it stands. A **prismatic joint** is a slide: the two parts can only slide along one line, as a drawer does, and one number, the distance, says how far. Each of the two leaves one freedom and takes away the rest.

        To count the degrees of freedom of a flat mechanism of bodies and joints, give every body that can move 3 freedoms. The ground, or the base of the robot, stays put and counts as a body without freedoms. Every joint then takes away the freedoms it does not leave: a hinge leaves 1 of the 3, so it takes 2. That is **Grübler's formula**:

        ```
        degrees of freedom = 3 · (bodies − 1) − the sum of (3 − f) over all joints
        ```

        Here the ground counts among the bodies, and f is the number of freedoms a joint leaves. An arm of two links has 3 bodies, the ground, the upper arm and the forearm, and 2 hinges: 3 · 2 − 2 · 2 = 2. In space, every body has 6 freedoms and every joint takes 6 − f: the same formula with 6 in the place of 3.

        For the arm, those two numbers are the shoulder angle θ1 and the elbow angle θ2, which is measured from the upper arm. Every pair (θ1, θ2) is one way the arm can stand, and all those settings together form the **configuration space** of the arm: a square of all angles from −180° to 180°, in which every point is one setting of the whole arm. The square wraps around at its edges, since 180° and −180° are the same angle. Where the hand is follows from the two angles with sines and cosines: the elbow lies L1 from the shoulder in the direction θ1, and the hand lies L2 from the elbow in the direction θ1 + θ2.

        ```
        elbow = (L1 · cos θ1, L1 · sin θ1)
        hand  = elbow + (L2 · cos(θ1 + θ2), L2 · sin(θ1 + θ2))
        ```

        Below, an arm with an upper arm of 0.5 m and a forearm of 0.4 m, at θ1 = 30° and θ2 = 60°, and the same setting as one point of its configuration space.
        """),
        mo.Html(C.arm_html(L.lang)),
        mo.md(r"""
        The forearm points at 30° + 60° = 90°, straight up. A few machines and their degrees of freedom:

        | Machine | Degrees of freedom | How |
        |---|---|---|
        | door | 1 | one hinge |
        | arm of two links in a plane | 2 | two hinges |
        | robot vacuum on the floor | 3 | x, y and the direction it faces |
        | industrial robot arm | 6 | six revolute joints in a row |
        | drone | 6 | free in the air |
        | human arm, from shoulder to wrist | 7 | three in the shoulder, one in the elbow, three in the forearm and the wrist |

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **degrees of freedom** | how many numbers you need to say exactly where all parts of a robot or an object are; DoF for short | `grubler(bodies, freedoms)` |
        | **revolute joint** | a hinge: the two parts it joins can only turn about one axis; one degree of freedom, an angle | `theta1` |
        | **prismatic joint** | a slide: the two parts it joins can only slide along one line; one degree of freedom, a distance | — |
        | **Grübler's formula** | the degrees of freedom of a flat mechanism: 3 for every body but the ground, minus 3 − f for every joint that leaves f freedoms | `3 * (bodies - 1)` |
        | **configuration space** | the space of all settings of a robot, in which one point fixes where every part is; for an arm of two links, the square of all pairs of angles | `(theta1, theta2)` |
        | θ1, θ2 | the shoulder angle and the elbow angle of the arm; θ2 is measured from the upper arm | `theta1`, `theta2` |
        """),
        L.watch_out("Degrees of freedom are not the same as motors. A robot vacuum has two wheel motors and three degrees of freedom on the floor: it gets to every spot, facing every way, and still cannot drive sideways. And a loop of four bars has four hinges and moves in only one way."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To count the degrees of freedom and place the hand of the arm:

    1. Count the bodies, the ground among them, and give every body but the ground 3 freedoms in the plane, or 6 in space.
    2. For every joint, subtract what it takes: 3 minus the freedoms it leaves, so 2 for a hinge or a slide.
    3. What is left is the number of degrees of freedom. At 0, the mechanism is a rigid frame.
    4. For an arm of two links, turn the degrees into radians with `* np.pi / 180`. The elbow lies `L1` from the shoulder in the direction θ1, and the hand `L2` from the elbow in the direction θ1 + θ2.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The arm of the picture: the ground, the upper arm and the forearm, joined by two hinges. The cell does steps 1, 2 and 3 of the recipe, and then places the elbow at θ1 = 30°, rounded to three decimals. Run the cell.
    """)
    return


@app.cell
def example_dof():
    import numpy as np

    _bodies = 3
    _hinges = 2

    _free = 3 * (_bodies - 1)
    _taken = _hinges * (3 - 1)
    print(_free, _taken, _free - _taken)

    _a1 = 30 * np.pi / 180
    print(round(0.5 * np.cos(_a1), 3), round(0.5 * np.sin(_a1), 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The two bodies that move have 6 freedoms, the two hinges take 4 of them, and 2 degrees of freedom are left. The elbow is at (0.433, 0.25): 0.5 · cos 30° and 0.5 · sin 30°. The hand lies 0.4 m further, in the direction of 90°.

    Not every point of the configuration space can be used. Below, a box stands beside the arm, from 0.3 to 0.7 m to the right of the shoulder and just below it. The shoulder stays at 30°, and the slider sets the elbow angle. In the configuration space, every setting at which some part of the arm is in the box is gray. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_elbow_cell():
    explore_elbow = L.explore("elbow", "elbow angle", lambda e: C.elbow_frame(e, L.lang), start=60,
                              values=list(C.ELBOWS), role="",
                              task="Find the elbow angles at which the forearm hits the box.")
    explore_elbow
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At −120° and −90°, the forearm bends down into the box, and the ring lies in the gray. At every other stop, the arm stays clear. The wide gray band on the left of the square is where the upper arm itself is in the box: at a shoulder angle from about −45° to −2°, every elbow angle is forbidden. In the configuration space, the whole arm is one point and the box is a region to stay out of. Moving the arm without hitting anything then means finding a path for one point around the gray: later in this domain, a planner does just that.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_grubler():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count with Grübler's formula

        `grubler(bodies, freedoms)` gets the number of `bodies` of a flat mechanism, the ground among them, and a list `freedoms` with, for every joint, how many freedoms that joint leaves: 1 for a hinge or a slide. It should give the degrees of freedom. Replace the two `...`: `free`, the freedoms of all bodies but the ground, and what each joint with `f` freedoms adds to `taken`. The function gives back `free - taken`. The check calls `grubler(4, [1, 1, 1, 1])`, the loop of four bars of the guess, and tries six other mechanisms, among them a door, a triangle of bars and a puck on ice without any joint. The picture shows your count and the course's for all seven.
        """),
        L.task("Fill in the two `...`, so `grubler` gives the degrees of freedom of a flat mechanism."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grubler():
    box_grubler = L.code_box("grubler", lines=9)
    box_grubler
    return (box_grubler,)


@app.cell(hide_code=True)
def check_grubler(box_grubler):
    result_grubler = L.check("grubler", box_grubler.value)
    result_grubler
    return (result_grubler,)


@app.cell(hide_code=True)
def hints_grubler():
    L.hints(
        "grubler",
        [
            "Steps 1 and 2 of the recipe. How many freedoms does a body have in the plane, and which of the bodies has none?",
            "`free` is 3 times the number of bodies minus 1, for the ground. A joint that leaves `f` freedoms takes `3 - f` of them, and `taken` adds that up over all joints.",
            "`free = 3 * (bodies - 1)` and `taken = taken + (___ - f)`",
        ],
        why="`3 * (bodies - 1)` gives every body but the ground its 3 freedoms in the plane, and `taken + (3 - f)` adds up what every joint takes. For the loop of four bars: 9 − 4 · 2 = 1, one degree of freedom. The triangle of bars comes out at 3 · 2 − 3 · 2 = 0: it cannot move at all.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hand():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where is the hand?

        The arm of the picture has an upper arm `L1` of 0.5 m and a forearm `L2` of 0.4 m. `hand(theta1, theta2)` gets the shoulder angle `theta1` and the elbow angle `theta2` in degrees, and should give where the hand is. The elbow is already there: `a1` turns `theta1` into radians, and `elbow_x` and `elbow_y` place the elbow with `np.cos` and `np.sin`. Replace the three `...`: `a2`, the direction of the forearm in radians, and the `x` and `y` of the hand. Keep in mind that `theta2` is measured from the upper arm. The check calls `hand(30, 60)`, the arm of the picture, and tries six other settings, among them the arm stretched out and the arm folded back. The picture draws your hand for every stop of the slider.
        """),
        L.task("Fill in the three `...`, so `hand` gives where the hand of the arm is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hand():
    box_hand = L.code_box("hand", lines=13)
    box_hand
    return (box_hand,)


@app.cell(hide_code=True)
def check_hand(box_hand):
    result_hand = L.check("hand", box_hand.value)
    result_hand
    return (result_hand,)


@app.cell(hide_code=True)
def hints_hand():
    L.hints(
        "hand",
        [
            "Step 4 of the recipe. In which direction does the forearm point, if the upper arm points at `theta1` and the elbow turns it `theta2` further?",
            "`a2` is `theta1 + theta2`, turned into radians just like `a1`. The hand lies `L2` from the elbow in that direction: add `L2 * np.cos(a2)` to `elbow_x`, and `L2 * np.sin(a2)` to `elbow_y`.",
            "`a2 = (theta1 + theta2) * np.pi / 180`, `x = elbow_x + L2 * np.cos(a2)` and `y = ___ + L2 * np.sin(a2)`",
        ],
        why="`(theta1 + theta2) * np.pi / 180` is the direction of the forearm in radians: at 30 and 60 degrees, that is 90 degrees, straight up. `elbow_x + L2 * np.cos(a2)` and `elbow_y + L2 * np.sin(a2)` go from the elbow at (0.433, 0.25) 0.4 m in that direction, to the hand at (0.433, 0.65).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.md(r"""
    ### Exercise 3. How many numbers?

    Give each of the nine things its degrees of freedom, as one rigid body: a car counts as one body, and the turning of its wheels does not count. Ask about each: does it move along one line, over a flat surface, or freely through air or water?
    """)
    return


@app.cell(hide_code=True)
def exercise_count():
    sort_count = L.sort("count")
    sort_count
    return (sort_count,)


@app.cell(hide_code=True)
def check_count(sort_count):
    result_count = L.check("count", sort_count)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "For each thing, ask where it can be: anywhere along one line, anywhere on a flat surface, or anywhere in the air or the water? Then count the numbers you need, the direction it points included.",
            "Along a line, one number says where something is. On a flat surface, you need two for the place and one for the direction it points. In air or water, three for the place and three for how it is turned.",
            "The train, the elevator and the drawer get 1; the drone, the submarine and the ___ get 6. What is left for 3?",
        ],
        why="**1 degree of freedom:** the train, the elevator, the drawer. **3 degrees of freedom:** the car on a parking lot, the robot vacuum, the puck on ice. **6 degrees of freedom:** the drone, the submarine, the thrown ball. Along a track, a shaft or a rail, one number is enough. On a flat surface, it takes x, y and a direction. Free in air or water, three numbers for the place and three angles for how the body is turned.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_six():
    mo.md(r"""
    ### Exercise 4. Six joints
    """)
    return


@app.cell(hide_code=True)
def choice_six_cell():
    choice_six = L.choice(
        "six",
        question="Most industrial robot arms have six revolute joints. Why six?",
        options={
            "right": "Three numbers fix where the gripper is, and three how it is turned",
            "load": "Six joints share the load, so each motor can be smaller",
            "computer": "Six is the most joints one controller can steer at once; a seventh would need a second computer to keep up",
        },
        correct="right",
        why={
            "right": "To pick up an object from any side, the gripper has to reach every place within reach, which takes three numbers, and every way of being turned, which takes three more: six degrees of freedom, one for each joint. An arm with fewer joints cannot reach every pose; an arm with seven, like the human arm, reaches the same pose in more than one way.",
            "load": "Joints do share the work, but would a seventh joint then make every motor smaller still? How many numbers does the pose of the gripper need?",
            "computer": "Arms with seven joints exist, and snake robots with many more: what, then, does six have to do with the gripper?",
        },
    )
    choice_six
    return (choice_six,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Counting the degrees of freedom of a mechanism goes back to the 19th century, when engineers designed linkages of bars and hinges for their machines. The formula of this lesson carries the names of Pafnuty Chebyshev, Martin Grübler and Karl Kutzbach. Grübler (1851–1935) taught mechanics at the technical university of Dresden from 1900 to 1921, and was one of the founders of the theory of mechanisms; in 1917, Grübler published a book on how mechanisms in the plane move. In 1983, Tomás Lozano-Pérez of MIT showed how to plan the motions of a robot in its configuration space: the robot becomes one point, and every obstacle becomes a region that point has to avoid. Planners for arms and mobile robots still work this way.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Motors and grippers: how a robot moves things](/course/open/rob-actuators?lang=en), a motor turned one joint. In this lesson you counted in how many ways a whole robot can move: 3 freedoms for every body in the plane, minus what every joint takes. You placed the hand of an arm of two links from its two angles, and saw the arm and a box as one point and a region in its configuration space. The domain *Robotics and embodied AI* builds on this: a planner looks for a path through the configuration space, and the next lesson, *Steering with two wheels: the kinematics of a mobile robot*, follows a robot with three degrees of freedom on the floor that steers with just two wheels.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_six, result_count, result_grubler, result_hand):
    L.wrap_up(result_grubler, result_hand, result_count, choice_six)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
