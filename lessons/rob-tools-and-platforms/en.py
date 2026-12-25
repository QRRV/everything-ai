# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-tools-and-platforms. Route: course/route/lessen/robotica.yaml. Checks, the platforms, the leader, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-tools-and-platforms", "en")
    C = L.checks   # the platforms, the leader and the follower, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_dof():
    quick_dof = L.choice(
        "quick-dof",
        question="A URDF file has seven joints: four of type `revolute`, one `continuous`, one `prismatic` and one `fixed`. How many degrees of freedom does it describe?",
        options={
            "right": "6",
            "four": "4, since only the joints of type `revolute` turn",
            "seven": "7, one for every joint in the file",
        },
        correct="right",
        why={
            "right": "Every joint that moves adds one degree of freedom: four that turn within limits, one that turns without limits and one that slides. Only the `fixed` joint adds none. The SO-101 arm of this lesson has six motors: five joints and a gripper.",
            "four": "A wheel on a `continuous` joint and a slide on a `prismatic` joint move as well: how many motions does each allow? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
            "seven": "A `fixed` joint holds two links together: which motion does it allow? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
        },
    )
    quick_dof
    return (quick_dof,)


@app.cell(hide_code=True)
def quick_check_tree():
    quick_tree = L.choice(
        "quick-tree",
        question="In a URDF file, the joint `elbow` holds `<parent link=\"upper_arm\"/>` and `<child link=\"forearm\"/>`. Which link hangs from which?",
        options={
            "right": "`forearm` hangs from `upper_arm`",
            "reverse": "`upper_arm` hangs from `forearm`, since a child holds its parent up",
            "joint": "Both hang from `elbow`, the parent of every link at the joint",
        },
        correct="right",
        why={
            "right": "The child link of a joint hangs from its parent link. Software such as MoveIt 2 and Drake reads that tree from the file to know which part moves when a joint turns.",
            "reverse": "When the elbow turns, which part moves: the forearm or the upper arm? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
            "joint": "A joint is not a part of its own, so nothing hangs from it: what does a joint connect? See [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en).",
        },
    )
    quick_tree
    return (quick_tree,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en), you read the file that describes a robot. Nobody writes the rest of the software from zero either: free tools plan the motions of an arm, drive a mobile robot to a goal, simulate a robot, or record what a person shows it and train a model on that. And to practice, you no longer need a lab: a pair of small arms costs about as much as a cheap phone. In this lesson you meet those tools and those robots, choose a robot for a goal and a budget, and see how one arm, moved by hand, steers a second arm, and how that records what a robot should learn.

    **An everyday example.** Someone who learns to cook does not forge pans or grow wheat. They buy a cheap pan, flour and a book of recipes that others wrote, and spend their time on the cooking itself.
    """)
    return


@app.cell(hide_code=True)
def predict_lag():
    guess_lag = L.guess(
        "lag",
        question="Two arms of the same build: you turn the first one quickly by hand, and 30 times a second a program sends its angles to the second one, whose motors may turn at most 6° per thirtieth of a second. What does the second arm do while your hand moves fast?",
        options={
            "right": "It falls behind, and catches up once your hand slows down",
            "same": "It moves exactly with the first arm, since it gets every angle straight away, 30 times a second",
            "stop": "It stops at once, since the first arm asks for more than its motors may do",
        },
        reveal="**It falls behind, and catches up once your hand slows down.** Each thirtieth of a second, the second arm turns toward the angle of the first one, but at most 6°: when your hand turns faster than that, the gap grows, and when your hand slows down, the second arm closes it. The slider below shows by how much.",
    )
    guess_lag
    return (guess_lag,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Nobody starts from zero.** The software of a robot is built from parts that others wrote and share for free. Four of them come back again and again:

        | Tool | For | What it does |
        |---|---|---|
        | **MoveIt 2** | arms | plans how an arm moves to a goal without hitting anything, and works out the joint angles for a place of the hand; runs on ROS 2 |
        | **Nav2** | mobile robots | drives a mobile robot to a goal on a map and steers around what is in its way; runs on ROS 2 |
        | **Drake** | arms, legs, hands | simulates robots and optimizes their motions from a model of their physics; a library for Python and C++, from MIT and Toyota Research Institute |
        | **LeRobot** | learning | records what a person shows a robot, keeps it as a dataset, and trains models on it in PyTorch; from Hugging Face, made for cheap arms |

        MoveIt 2, Nav2 and Drake start from a description of the robot, as in the lesson on URDF: MoveIt 2 reads the URDF of the robot through ROS 2, Nav2 uses the transform tree that ROS 2 builds from it, and Drake reads URDF files itself.

        **Cheap robots to practice on.** For practice at home or in a class, a robot no longer costs a fortune:

        - The **SO-101** is an arm with six small motors, five joints and a gripper, which you print on a 3D printer and build yourself. It comes as a pair: a leader and a follower. A kit with the twelve motors and the electronics for both cost 220 dollars in 2025, and the printed parts about 35 more. It follows the SO-100, by The Robot Studio with Hugging Face.
        - The **Duckiebot** drives by one camera through a Duckietown: a small town of roads with lanes, signs and traffic lights, with rubber ducks as its citizens. It began in a class at MIT in 2016, at about 150 dollars a robot; in 2026, the shop asked 429 dollars, without its computer.
        - The **TurtleBot 4** is a mobile robot on a round base, an iRobot Create 3, with a lidar, a depth camera and a Raspberry Pi with ROS 2. At its launch in 2022, the Lite cost 1,195 dollars and the standard one 1,850.
        - The **RoboRacer**, until recently F1TENTH, is a race car at a tenth of the size of a real one, with a lidar and an NVIDIA Jetson computer. It began at the University of Pennsylvania in 2016, and teams race it in competitions around the world.

        Which one fits depends on what you want to practice and what you can spend: an arm, driving by camera, or driving with a lidar. In the first exercise, a function picks the cheapest platform for a goal within a budget.
        """),
        mo.Html(C.platforms_html(L.lang)),
        mo.md(r"""
        **A leader and a follower.** More and more, robots learn from what a person shows them: a model learns from recordings of the task. To show a task to an arm, the usual way is **teleoperation**: a person steers the robot from a distance. The SO-101 does it with a **leader-follower arm** pair, two arms of the same build. The motors of the leader do not push, since their torque is off: a hand moves the leader freely, and its motors only report where they are. The motors of the follower do push. Many times a second, a program reads the six angles of the leader and sends them to the follower as its goal, and the follower turns to them. Before that, both arms are calibrated: you put each one in the middle of its range and move every joint through its full range, so that the same pose gives the same numbers on both.
        """),
        mo.Html(C.pair_html(L.lang)),
        mo.md(r"""
        A motor of the SO-101 reports where it is as a number from 0 to 4095 for one full turn: 4096 steps of about 0.09°. The follower cannot jump to a new angle. Its motors turn at a top speed, and LeRobot can also limit how far one goal may lie from where a motor is now, for safety, with a setting called `max_relative_target`. Say the program sends a new goal 30 times a second, once per **frame**. With a limit of `step` degrees per frame, the follower turns each frame by the gap to the leader, but never by more than `step`. When the hand moves fast, the follower falls behind; when the hand stops, it catches up.

        **A recording.** While the person steers, the program saves every frame, as in a film: its number, its time, what the robot observes and what the person asked for. What the robot observes is the angles of the follower, the **state**, and the images of its cameras; what the person asked for is the angles of the leader, the **action**. Three frames of the recording of the slider below, at 30 frames per second, for the first joint:

        | `frame_index` | `timestamp` | `observation.state` | `action` |
        |---|---|---|---|
        | 9 | 0.3 | 13.0 | 15.0 |
        | 10 | 0.333 | 19.0 | 24.8 |
        | 11 | 0.367 | 25.0 | 35.2 |

        From many recordings like this, a model learns later which action fits which state; a later lesson shows how.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **MoveIt 2** | software on ROS 2 that plans how an arm moves without hitting anything | — |
        | **Nav2** | the navigation software of ROS 2, which drives a mobile robot to a goal | — |
        | **Drake** | a library that simulates robots and optimizes their motions | — |
        | **LeRobot** | a library from Hugging Face to record what a person shows a robot and train models on it | — |
        | **teleoperation** | a person steering a robot from a distance, such as with a second arm | — |
        | **leader-follower arm** | two arms of the same build: the leader is moved by hand, the follower copies it | `follow(leader, step)` |
        | **frame** | one moment of a recording, as in a film | `frames.append(frame)` |
        | **state, action** | what the robot observes in a frame, and what the person asked for | `"observation.state"`, `"action"` |
        """),
        L.watch_out("A frame here is one moment of a recording, as in a film, and not a coordinate frame as in the transform tree. And a price in the figure is a snapshot: kits change, and the price of the Duckiebot leaves out its computer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To practice with a cheap robot and record what it should learn:

    1. Choose a goal, such as an arm, driving by camera or driving with a lidar, and a budget.
    2. Take the cheapest platform that can do the goal and costs at most the budget.
    3. Use the tools that exist: MoveIt 2 for arms, Nav2 for driving, Drake to simulate and optimize, LeRobot to record and learn.
    4. Calibrate the leader and the follower. Then, every frame, read the angles of the leader and let the follower turn to them, by at most `step` degrees.
    5. Save every frame: its number, its time in seconds, the angles of the follower as the state and those of the leader as the action.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The six motors of a leader report numbers from 0 to 4095. With 2048 as the middle of each joint, the cell turns each number into degrees: 4096 steps are 360°. Run the cell.
    """)
    return


@app.cell
def example_ticks():
    _readings = {"shoulder_pan": 2048, "shoulder_lift": 1365, "elbow_flex": 2731,
                 "wrist_flex": 2048, "wrist_roll": 3072, "gripper": 2300}
    for _name, _ticks in _readings.items():
        _degrees = (_ticks - 2048) * 360 / 4096
        print(_name, _ticks, round(_degrees, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `shoulder_lift` reads 1365, 683 steps below the middle: −60.0°. `wrist_roll` reads 3072, a quarter turn above the middle: 90.0°. In degrees like these, the follower gets its goals.

    Below, the leader of the recording: the hand turns its first joint from 0° to 60° between 0.2 s and 0.5 s, and back to 20° between 1.1 s and 1.4 s. The slider sets how far the follower may turn in one frame, at 30 frames per second, from 2° to 12°.
    """)
    return


@app.cell(hide_code=True)
def explore_step_cell():
    explore_step = L.explore("step", "Limit per frame (°)", lambda _v: C.step_frame(_v, L.lang),
                             start=6, values=list(C.STEPS), role="",
                             task="Find the smallest limit at which the follower never falls more than 5° behind the leader.")
    explore_step
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 9° per frame, 270° per second, the follower is never more than 3° behind the leader; at 8°, it falls 6° behind. In the fastest part of its turn, the hand moves the leader 10.4° in one frame: with a lower limit, the follower falls behind there, and catches up once the hand slows down.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Choose a platform

        `pick(platforms, goal, budget)` gets a list of platforms, each a dict with `"name"`, `"price"` in dollars and `"can"`: a list of what you can practice on it, such as `"lidar"`. It should give the name of the cheapest platform that can do `goal` and costs at most `budget`, or `None` when there is none. `choice` starts as `None` and `lowest` as the budget, and the loop goes over the platforms as `p`. Replace the two `...`: the test whether `goal` is in the list `p["can"]`, and the test whether the price of `p` is at most `lowest`. A platform that passes both becomes the `choice`, and its price the new `lowest`. The check calls `pick(PLATFORMS, "lidar", 1500)`, with the four platforms of the figure, and tries seven other goals and budgets. The picture shows your choices for four of them.
        """),
        L.task("Fill in the two `...`, so `pick` gives the cheapest platform for the goal within the budget."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=11)
    box_pick
    return (box_pick,)


@app.cell(hide_code=True)
def check_pick(box_pick):
    result_pick = L.check("pick", box_pick.value)
    result_pick
    return (result_pick,)


@app.cell(hide_code=True)
def hints_pick():
    L.hints(
        "pick",
        [
            "Step 2 of the recipe. Which two things must a platform have to become the choice?",
            "`goal in p[\"can\"]` asks whether the list holds the goal. Compare the price with `lowest`, not with `budget`: `lowest` starts at the budget and drops with every platform that wins.",
            "`if p[\"price\"] ___ lowest:`",
        ],
        why="`if goal in p[\"can\"]:` and `if p[\"price\"] <= lowest:` let a platform win only when it can do the goal and is not dearer than the best so far. For a lidar and 1,500 dollars, the TurtleBot 4 Lite wins at 1,195; the TurtleBot 4 costs 1,850.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The follower

        `follow(leader, step)` gets `leader`, the angle of one joint of the leader in each frame, and `step`, the most the follower may turn in one frame. It should give the angle of the follower in each frame. `follower` starts at the first angle of the leader, and the loop goes over the angles of the leader as `goal`. Replace the two `...`: the `gap` from `follower` to `goal`, and where `follower` is after it turns by `gap`. The line between them uses `max` and `min` to keep `gap` between `-step` and `step`, and `path.append` keeps the angle of each frame in `path`. The check calls `follow(LEADER, 6)`, for the leader of the slider at 6° per frame, and tries five other leaders and limits. The picture draws your follower beside the leader.
        """),
        L.task("Fill in the two `...`, so `follow` turns the follower to the leader, by at most `step` per frame."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow", lines=12)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow",
        [
            "Step 4 of the recipe. How far is the follower from the goal, and where is it after one turn?",
            "The gap is the goal minus where the follower is now. After the line with `max` and `min`, the follower turns by that gap: add it to `follower`.",
            "`gap = goal - ___`",
        ],
        why="`gap = goal - follower` and `follower = follower + gap` turn the follower to the leader, by at most `step` per frame. At 6° per frame, the follower falls up to 16° behind the fast turn of the hand, and is with the leader again at 0.57 s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_record():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The recording

        `record(leader, follower, fps)` gets the angles of the leader and the follower in each frame, and `fps`, the number of frames per second. It should give the recording: a list with one dict for each frame, as in the table of the idea. The loop goes over the frame numbers `i` with `range(len(leader))`, `frame` gets four keys, and `frames.append` keeps it. Replace the two `...`: the time of frame `i` in seconds, and the action of that frame. The check calls `record(LEADER, FOLLOWER, 30)`, for the recording of the slider at 30 frames per second, and tries three other recordings. The picture draws the action of your frames at their time.
        """),
        L.task("Fill in the two `...`, so `record` saves the time and the action of every frame."),
    ])
    return


@app.cell(hide_code=True)
def exercise_record():
    box_record = L.code_box("record", lines=14)
    box_record
    return (box_record,)


@app.cell(hide_code=True)
def check_record(box_record):
    result_record = L.check("record", box_record.value)
    result_record
    return (result_record,)


@app.cell(hide_code=True)
def hints_record():
    L.hints(
        "record",
        [
            "Step 5 of the recipe. How many seconds after the start does frame `i` come, and which arm says what the person asked for?",
            "Each frame lasts 1 / `fps` of a second, so frame `i` comes `i` of those after the start. The action is the angle of the leader in that same frame.",
            "`\"timestamp\": i / ___,`",
        ],
        why="`\"timestamp\": i / fps` and `\"action\": leader[i]` give every frame its time and what the leader asked. At 30 frames per second, frame 60 comes at 2 s: 61 frames from 0 s to 2 s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tool():
    mo.md(r"""
    ### Exercise 4. Which tool?
    """)
    return


@app.cell(hide_code=True)
def choice_tool_cell():
    choice_tool = L.choice(
        "tool",
        question="A mobile robot must drive through an office to its charging dock, and steer around chairs that people move. Which of the four tools does that job?",
        options={
            "right": "Nav2",
            "moveit": "MoveIt 2, since it plans motions that avoid hitting anything",
            "lerobot": "LeRobot, since it learns the drive from recordings of a person steering",
        },
        correct="right",
        why={
            "right": "Nav2 drives a mobile robot to a goal on a map, and steers around what is in its way, even when that moves. MoveIt 2 does the same kind of planning for the joints of an arm.",
            "moveit": "MoveIt 2 plans the joints of an arm: which tool drives a mobile robot to a goal?",
            "lerobot": "LeRobot could learn a drive, after many recordings: which tool drives to a goal on a map today, without recordings?",
        },
    )
    choice_tool
    return (choice_tool,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    An arm moved by hand and a second arm that copies it are older than robots that learn. From 1947, Raymond Goertz worked at Argonne National Laboratory in the United States on handling radioactive material from behind a wall. In 1949 Goertz patented a mechanical manipulator with two arms: the one on the side of the operator was moved by hand, and the one behind the wall made the same motions. By 1954 an electrical one followed. In 2023, Tony Zhao, Vikash Kumar, Sergey Levine and Chelsea Finn presented ALOHA, two pairs of leader and follower arms for under 20,000 dollars, which recorded 50 times a second; from 50 demonstrations, their model put a battery into a slot in 96% of the tries. The same year, Philipp Wu and others at Berkeley built GELLO, a leader at half the size of the robot arm it steers, for under 300 dollars. Hugging Face released LeRobot in May 2024. “LeRobot is to robotics what the Transformers library is to NLP,” said Remi Cadene, who came from Tesla. By September 2025, more than 16,000 datasets had been shared in its format.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [A robot in a file: URDF and MJCF](/course/open/rob-robot-description?lang=en), you read the file that describes a robot; MoveIt 2, Nav2 and Drake start from such a file. Here you picked a platform for a goal and a budget, let a follower copy a leader at a limited speed, and saved a recording of states and actions. The domain *Robotics and embodied AI* builds on this: in the next lesson, *A world in a computer: physics simulators*, you write a small simulator for a bouncing ball, and see why robots are tried out in a computer first.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_tool, result_follow, result_pick, result_record):
    L.wrap_up(result_pick, result_follow, result_record, choice_tool)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
