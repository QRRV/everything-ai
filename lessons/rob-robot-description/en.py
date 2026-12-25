# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robot-description. Route: course/route/lessen/robotica.yaml. Checks, the robots as URDF texts, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robot-description", "en")
    C = L.checks   # the robots as URDF texts, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Programs that talk: how ROS 2 organizes a robot's software](/course/open/rob-ros?lang=en) and [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tree():
    quick_tree = L.choice(
        "quick-tree",
        question="In the transform tree of a robot, `laser` hangs from `base_link`, and `base_link` from `odom`. What does every frame have, except the root?",
        options={
            "right": "Exactly one parent, and a matrix to it",
            "two": "Two parents, one on each side, so that a point can go both ways",
            "all": "A matrix to every other frame in the tree, and no parent",
        },
        correct="right",
        why={
            "right": "Every frame but the root hangs from one parent, with the matrix from the frame to that parent. In this lesson, the same kind of tree comes out of a file: the parts of a robot and the joints between them.",
            "two": "With two parents, which way would a point go up to the root? See [Programs that talk: how ROS 2 organizes a robot's software](/course/open/rob-ros?lang=en).",
            "all": "With a matrix to every other frame, each part would keep dozens of matrices up to date: how does tf2 put a point on the map? See [Programs that talk: how ROS 2 organizes a robot's software](/course/open/rob-ros?lang=en).",
        },
    )
    quick_tree
    return (quick_tree,)


@app.cell(hide_code=True)
def quick_check_dof():
    quick_dof = L.choice(
        "quick-dof",
        question="An arm has five joints in a row: four that turn and one that slides, each in one way. How many degrees of freedom does the arm have?",
        options={
            "right": "5",
            "four": "4, since only the joints that turn count",
            "ten": "10, two for each joint: where it sits and how it turns",
        },
        correct="right",
        why={
            "right": "In a chain without loops, each joint adds the motions it allows: one for a joint that turns, one for a joint that slides. In this lesson, you count them in a file.",
            "four": "A joint that slides moves the hand as well: how many ways does it allow? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
            "ten": "Where a joint sits does not change while the arm moves: how many numbers set a joint that turns about one axis? See [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en).",
        },
    )
    quick_dof
    return (quick_dof,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Programs that talk: how ROS 2 organizes a robot's software](/course/open/rob-ros?lang=en), the transform tree knew where the laser sits: 0.2 m in front of the middle of the robot. Someone had to write that down, and much more: how long the upper arm is, which way each joint turns, how far it may turn, what each part looks like and how heavy it is. The planner needs it to move the arm without hitting the robot itself, the simulator to let the arm fall under gravity, and the screen to draw it. Rather than each program keeping its own copy, they all read one file: a **robot description**. In this lesson you read such a file with Python, find the tree of its parts and joints, count its degrees of freedom and work out where its hand is.

    **An everyday example.** A flat-pack cupboard comes with a list of its parts and a drawing of which part fits onto which: the side onto the bottom with four pins, the door onto the side with two hinges. Anyone can build the same cupboard from that list, without having seen it before.
    """)
    return


@app.cell(hide_code=True)
def predict_loop():
    guess_loop = L.guess(
        "loop",
        question="A loop of four bars with four hinges, as in the lesson on degrees of freedom, closes on itself. URDF, the robot file of ROS, writes every joint as a parent part and a child part, and every part has at most one parent. Can a URDF file describe the loop?",
        options={
            "right": "No: every part has one parent, so a loop does not fit",
            "yes": "Yes: the fourth hinge simply points back at the first bar, and the loop closes",
            "fixed": "Yes, but only when all four hinges are fixed, so that nothing moves",
        },
        reveal="**No: every part has one parent, so a loop does not fit.** With one parent each, the parts form a tree: from every part, one way leads to the root. In a loop, the last bar would need a second parent. Software that needs a loop leaves one hinge out of the tree and adds it as an extra rule, or uses a format that can close a loop, such as MJCF below.",
    )
    guess_loop
    return (guess_loop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A robot description says what a robot is built of, with two kinds of things. A **link** is a rigid part, such as the base, the upper arm or a wheel. A **joint** connects two links, a parent and a child, and says how the child may move relative to the parent. Each joint has:

        - a type: `revolute` turns about an axis within limits, `continuous` turns without limits, as a wheel does, `prismatic` slides along an axis, and `fixed` does not move at all
        - a parent link and a child link
        - an origin: where the joint sits, in the frame of the parent link
        - an axis: about which the child turns, or along which it slides
        - limits: how far it may move, and how much force and speed it may use

        A link can also carry what it looks like, the shape a planner checks for collisions, and its mass. This lesson leaves those out.

        **URDF**, the Unified Robot Description Format, is the robot description of ROS: a file in XML. Here the arm of [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en) as a URDF file, with an upper arm of 0.5 m, a forearm of 0.4 m and a hand on a fixed wrist. The arm lies flat on a table, so both joints turn about the z-axis, `0 0 1`; the limits are in radians.

        ```xml
        <robot name="arm">
          <link name="base"/>
          <link name="upper_arm"/>
          <link name="forearm"/>
          <link name="hand"/>
          <joint name="shoulder" type="revolute">
            <parent link="base"/>
            <child link="upper_arm"/>
            <origin xyz="0 0 0"/>
            <axis xyz="0 0 1"/>
            <limit lower="-1.57" upper="1.57" effort="10" velocity="2"/>
          </joint>
          <joint name="elbow" type="revolute">
            <parent link="upper_arm"/>
            <child link="forearm"/>
            <origin xyz="0.5 0 0"/>
            <axis xyz="0 0 1"/>
            <limit lower="-2.5" upper="2.5" effort="10" velocity="2"/>
          </joint>
          <joint name="wrist" type="fixed">
            <parent link="forearm"/>
            <child link="hand"/>
            <origin xyz="0.4 0 0"/>
          </joint>
        </robot>
        ```

        XML writes a tree of **elements**. An element starts with a tag, such as `<joint>`, and ends with `</joint>`, or closes itself, as `<link name="base"/>` does. Inside its tag, an element has **attributes**: `name="elbow"` and `type="revolute"` are two attributes of a joint. Between its start and its end are its child elements, such as `<parent>` and `<origin>`.

        Python reads XML with the module `xml.etree.ElementTree`, imported as `ET`. `ET.fromstring(text)` reads a text and gives the outer element, here `<robot>`. `robot.findall("joint")` gives the child elements called `joint`, in the order of the file; `joint.find("parent")` gives the first child element called `parent`; and `joint.get("type")` gives the value of an attribute, always as a text: `"revolute"`, or `"0.5 0 0"` for the origin of the elbow.

        **The kinematic tree.** Every joint has one parent and one child, and every link but one is the child of exactly one joint. The links then form a tree, the **kinematic tree**: its root is the one link that hangs from nothing, here `base`, and from every link one way leads back to the root. ROS turns this tree into the transform tree: the program `robot_state_publisher` reads the URDF file and the angles of the joints, and publishes the frame of every link. Below, the tree of a mobile robot with an arm, which comes back in the exercises: ten links and nine joints.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        **Degrees of freedom from the file.** Every joint that moves adds one degree of freedom: a `revolute`, `continuous` or `prismatic` joint each allow one motion, and a `fixed` joint none. The arm has three joints, and the wrist is fixed: 2 degrees of freedom, as in the lesson on degrees of freedom. The mobile robot has two wheels, two joints in its arm and two fingers: 6.

        **Where is the hand?** Each joint gives a frame: at its origin in the frame of the parent link, turned by the angle of the joint. Along a chain, multiply the frame matrices of [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en) from the root out: T = F(shoulder) · F(elbow) · F(wrist). The hand sits at the origin of the last frame, T · (0, 0, 1). With the shoulder at 30° and the elbow at 60°, that is (0.43, 0.65), the same point as with sines and cosines.
        """),
        mo.Html(C.arm_html(L.lang)),
        mo.md(r"""
        **MJCF** is the format of MuJoCo, a simulator that computes how robots move. It is XML too, but it writes the tree in another way: a child body sits inside its parent body, and a joint inside a body says how that body moves relative to its parent. The same arm in MJCF:

        ```xml
        <mujoco model="arm">
          <worldbody>
            <body name="upper_arm">
              <joint name="shoulder" type="hinge" axis="0 0 1" range="-90 90"/>
              <geom type="capsule" fromto="0 0 0 0.5 0 0" size="0.02"/>
              <body name="forearm" pos="0.5 0 0">
                <joint name="elbow" type="hinge" axis="0 0 1" range="-143 143"/>
                <geom type="capsule" fromto="0 0 0 0.4 0 0" size="0.02"/>
                <body name="hand" pos="0.4 0 0"/>
              </body>
            </body>
          </worldbody>
        </mujoco>
        ```

        The top body, `worldbody`, is the world itself. A `geom` gives a body its shape, here a rod with a radius of 2 cm. A body without a joint, such as `hand`, is fixed to its parent: a fixed joint is simply no joint at all. MJCF writes angles in degrees, unless the file says otherwise, so the limits read −90 to 90 and −143 to 143. Its joints are `hinge` (turns), `slide` (slides), `ball` (turns every way, 3 degrees of freedom) and `free` (a body that moves freely, 6). MuJoCo also reads URDF files, and one MJCF file can hold a whole scene: the floor, a table, lights, motors and sensors.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robot description** | a file that says what a robot is built of: its links and the joints between them, often with shapes and masses | `ARM` |
        | **link** | a rigid part of a robot, such as the base, an upper arm or a wheel | `<link name="base"/>` |
        | **joint** | connects a parent link and a child link, and says how the child may move: type, origin, axis and limits | `<joint type="revolute">` |
        | **URDF** | the Unified Robot Description Format of ROS: a robot description in XML, in which every link hangs from one parent | — |
        | **MJCF** | the XML format of the simulator MuJoCo, in which a child body sits inside its parent | `<body>` |
        | **kinematic tree** | the links and joints of a robot as a tree: one root, and one parent for every other link | `parents(ARM)` |
        | **element, attribute** | an element of XML runs from its start tag to its end tag and can hold other elements; an attribute is a name with a value inside the tag | `joint.get("type")` |
        """),
        L.watch_out("A link of a robot is a rigid part, not a link on a web page, and a joint is the connection between two links, not a part of its own. And `get` gives a text: `\"0.5 0 0\"` is one text, not three numbers, until `numbers` turns it into three."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read a robot from a URDF file:

    1. Read the text with `ET.fromstring`: it gives the element `<robot>`.
    2. Go over its joints with `findall("joint")`. Read an attribute with `get`, and a child element, such as `<parent>` or `<origin>`, with `find`.
    3. Count the degrees of freedom: one for every joint whose type differs from `fixed`.
    4. Build the kinematic tree: for every joint, its child link hangs from its parent link.
    5. Along a chain, multiply the frame of each joint, at its origin and turned by its angle, from the root out. The hand sits at the origin of the last frame.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A door in a wall, with one joint: the hinge, which may open the door up to 1.6 rad. `ET.fromstring` reads the text, and the loop prints the name and the type of each joint, its parent and its child, and its upper limit. Run the cell.
    """)
    return


@app.cell
def example_door():
    import xml.etree.ElementTree as ET

    _text = """<robot name="door">
      <link name="wall"/>
      <link name="door"/>
      <joint name="hinge" type="revolute">
        <parent link="wall"/>
        <child link="door"/>
        <limit lower="0" upper="1.6" effort="5" velocity="1"/>
      </joint>
    </robot>"""
    _robot = ET.fromstring(_text)
    print(_robot.get("name"))
    for _joint in _robot.findall("joint"):
        _parent = _joint.find("parent").get("link")
        _child = _joint.find("child").get("link")
        print(_joint.get("name"), _joint.get("type"))
        print(_parent, "->", _child)
        print(_joint.find("limit").get("upper"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The robot is called `door`, and its one joint, `hinge`, turns: `revolute`. It connects `wall`, the parent, to `door`, the child: the door hangs from the wall. `get` gives every value as a text, `"1.6"` as well: to compute with it, turn it into a number with `float`.

    Below, the arm of the file with the shoulder at 30°. The slider sets the elbow, from −140° to 140° in steps of 10°; the dashed arc shows how far the file lets the elbow turn.
    """)
    return


@app.cell(hide_code=True)
def explore_elbow_cell():
    explore_elbow = L.explore("elbow", "Elbow (°)", lambda _v: C.elbow_frame(_v, L.lang),
                              start=60, values=list(C.ELBOWS), role="",
                              task="Find the elbow angle at which the hand comes down to the x-axis, at y = 0.")
    explore_elbow
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At −70°, the hand comes down to (0.74, −0.01), just past the x-axis. The file stops the elbow at 2.5 rad, 143°, each way: a little further, and the forearm would fold onto the upper arm. A planner reads that limit from the file and never asks the elbow for more.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dof():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count the degrees of freedom

        `dof(urdf)` gets the text of a URDF file, `urdf`, and should give its degrees of freedom: the number of joints that move. `ET.fromstring` reads the text into `robot`, the loop goes over elements as `joint`, and `count` counts. Replace the two `...`: the name of the elements `robot.findall` looks for, and the test whether the type of `joint` differs from `"fixed"`, with `!=`. The check calls `dof(ARM)`, for the arm of the lesson, and tries six other robots, among them the mobile robot `ROVER` and a box without joints. The picture counts six robots with your function.
        """),
        L.task("Fill in the two `...`, so `dof` counts every joint that moves."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dof():
    box_dof = L.code_box("dof", lines=11)
    box_dof
    return (box_dof,)


@app.cell(hide_code=True)
def check_dof(box_dof):
    result_dof = L.check("dof", box_dof.value)
    result_dof
    return (result_dof,)


@app.cell(hide_code=True)
def hints_dof():
    L.hints(
        "dof",
        [
            "Step 3 of the recipe. Which elements have a type, and which type does not move?",
            "`robot.findall(\"joint\")` gives the joints. `joint.get(\"type\")` gives the type as a text, such as `\"revolute\"` or `\"fixed\"`.",
            "`if joint.get(\"type\") ___ \"fixed\":`",
        ],
        why="`findall(\"joint\")` goes over the joints, and `joint.get(\"type\") != \"fixed\"` counts each one that moves. In the arm, the shoulder and the elbow move and the wrist is fixed: 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_parents():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The kinematic tree

        `parents(urdf)` should give the kinematic tree of a URDF file as a dict: for every link that hangs from another link, the link it hangs from. `ET.fromstring` reads the text into `robot`, and the loop goes over its joints as `joint`; `parent` reads the attribute `link` of the element `<parent>`. Replace the two `...`: the name of the `child` link, read in the same way from the element `<child>`, and the value that `out[child]` gets. The root hangs from nothing, so it gets no place in `out`. The check calls `parents(ARM)`, for the arm of the lesson, and tries six other robots. The picture draws the tree of `ROVER` with the parent your function gives each link.
        """),
        L.task("Fill in the two `...`, so `parents` gives every link the link it hangs from."),
    ])
    return


@app.cell(hide_code=True)
def exercise_parents():
    box_parents = L.code_box("parents", lines=12)
    box_parents
    return (box_parents,)


@app.cell(hide_code=True)
def check_parents(box_parents):
    result_parents = L.check("parents", box_parents.value)
    result_parents
    return (result_parents,)


@app.cell(hide_code=True)
def hints_parents():
    L.hints(
        "parents",
        [
            "Step 4 of the recipe. Which element of a joint names the link that hangs from it, and from which link does that one hang?",
            "`joint.find(\"child\").get(\"link\")` gives the name of the child link. The child hangs from `parent`.",
            "`out[child] = ___`",
        ],
        why="`child = joint.find(\"child\").get(\"link\")` and `out[child] = parent`: every joint adds one link to the tree. In the arm, `upper_arm` hangs from `base`, `forearm` from `upper_arm` and `hand` from `forearm`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hand():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Where is the hand?

        `hand(urdf, angles)` gets the URDF file of an arm whose joints form one chain, and `angles`, a dict with the angle of each joint that turns, in radians. It should give where the end of the arm lies, (x, y), in the frame of the root. `ET.fromstring` reads the file into `robot`. `T` starts as the frame of the root, `frame_matrix(0.0, 0.0, 0.0)`: `frame_matrix(x, y, theta)` gives the matrix of a frame at (x, y), turned by theta, as in the lesson on coordinates. For each `joint`, `numbers` turns the text of its origin into the numbers `x, y, _`, and `angles.get(...)` gives its angle `theta`: it works like `get` on an element, and gives 0.0 for a joint without an angle, such as the fixed wrist. Replace the `...`: `T` times the frame of this joint. The `return` takes the origin of the last frame with `np.array` and keeps x and y. The check calls `hand(ARM, {"shoulder": np.pi / 6, "elbow": np.pi / 3})`, for the arm at 30° and 60°, and tries seven other angles and arms. The picture puts the hand at nine elbow angles with your function.
        """),
        L.task("Fill in the `...`, so `hand` multiplies the frames of the joints from the root out."),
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
            "Step 5 of the recipe. On which side of `T` does the frame of the next joint go?",
            "The frame of a joint is `frame_matrix(x, y, theta)`. It sits in the frame of the link before it, so it comes to the right of `T`.",
            "`T = T @ ___`",
        ],
        why="`T = T @ frame_matrix(x, y, theta)` adds one joint to the chain, from the root out. In the arm, the shoulder turns 30°, the elbow sits 0.5 m along the upper arm and turns 60° more, and the wrist adds 0.4 m: the hand at (0.43, 0.65).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wheel():
    mo.md(r"""
    ### Exercise 4. Which joint for a wheel?
    """)
    return


@app.cell(hide_code=True)
def choice_wheel_cell():
    choice_wheel = L.choice(
        "wheel",
        question="A wheel of a mobile robot may turn on and on, as far as the robot drives. Which type of joint fits the wheel in a URDF file?",
        options={
            "right": "`continuous`: it turns, without limits",
            "revolute": "`revolute`, with the limits −3.14 and 3.14, half a turn each way",
            "prismatic": "`prismatic`, since the wheel moves the robot forward along a line",
        },
        correct="right",
        why={
            "right": "A `continuous` joint turns about its axis without limits: a `revolute` joint without `lower` and `upper`. The mobile robot `ROVER` of the exercises has two of them, one for each wheel.",
            "revolute": "After half a turn forward, the limit stops the wheel: how far could the robot drive then?",
            "prismatic": "A `prismatic` joint slides the wheel along its axis, relative to the robot: does the wheel slide relative to the robot, or turn?",
        },
    )
    choice_wheel
    return (choice_wheel,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    The developers of ROS introduced URDF in 2009. From the start it had a limit, which the ROS documentation states itself: “only tree structures can be represented, ruling out all parallel robots.” A parallel robot, such as a delta robot that picks parts from a belt, holds its gripper with several arms at once, and so has loops. MuJoCo, by Emanuel Todorov, Tom Erez and Yuval Tassa, was presented in 2012 with a format of its own, MJCF, in which a body sits inside its parent and an extra constraint can close a loop. DeepMind bought MuJoCo in October 2021 and made it free, and in 2022 it became open source. In 2024, Matthew Chignoli, Jean-Jacques Slotine, Patrick Wensing and Sangbae Kim proposed URDF+, an extension for loops, since “the current URDF can only represent robots as kinematic trees.”
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Programs that talk: how ROS 2 organizes a robot's software](/course/open/rob-ros?lang=en), the transform tree said where every part of a robot sits. Here that tree comes from a file. You read a URDF file with the XML parser of Python, counted its degrees of freedom as in [How many ways can it move? Degrees of freedom](/course/open/rob-degrees-of-freedom?lang=en), found the parent of every link, and placed the hand of the arm by multiplying the frames of its joints from the root out. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Tools and cheap robots to practice on*, you meet the software that reads such files, such as MoveIt 2 for arms and Nav2 for mobile robots, and robots cheap enough to practice on.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_wheel, result_dof, result_hand, result_parents):
    L.wrap_up(result_dof, result_parents, result_hand, choice_wheel)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
