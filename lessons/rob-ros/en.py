# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-ros. Route: course/route/lessen/robotica.yaml. Checks, the cart as four nodes, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-ros", "en")
    C = L.checks   # the cart as four nodes, the transform tree, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_push():
    quick_push = L.choice(
        "quick-push",
        question="A cart stands at 0.6 m, its goal is at 1 m, and proportional control has a gain K = 2. How hard does the motor push?",
        options={
            "right": "0.8 m/s², forward",
            "where": "1.2 m/s² forward, K times where the cart is",
            "error": "0.4 m/s² forward, as large as the control error",
        },
        correct="right",
        why={
            "right": "The control error is the goal minus where the cart is, 1 − 0.6 = 0.4 m, and the push is K times the error: 2 · 0.4 = 0.8 m/s². In this lesson, a program of its own works this out for every new measurement.",
            "where": "K times where the cart is would push hardest when the cart is already at the goal: which difference does proportional control multiply by K? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "error": "0.4 m is the control error itself: what does the gain K do with it? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
        },
    )
    quick_push
    return (quick_push,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="A feedback controller steers the cart in time steps of 0.05 s. What does it do in every step?",
        options={
            "right": "It measures, compares with the setpoint, and corrects",
            "plan": "It follows a plan made at the start, without measuring, so that it needs no sensor",
            "end": "It measures once, at the end of the trip, and corrects the next trip",
        },
        correct="right",
        why={
            "right": "Measure where the cart is, compare with the setpoint, correct with a push, and start again with a new measurement. In this lesson, measuring, correcting and driving the motor each become a program of their own.",
            "plan": "A plan without measuring does not notice a slope or a slipping wheel: what does feedback control do in every step? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
            "end": "A measurement at the end leaves the whole trip without a correction: how often does the cart measure where it is? See [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In the earlier lessons, the program of a robot was one function: measure, decide, move. A real robot runs dozens of programs at once. A robot in a warehouse has a program for its laser scanner, one for its wheels, one that works out where it is on the map, one that plans a path, one that steers, one that drives the motors and one that shows it all on a screen. The scanner software comes from one company, the planner from another, and the steering may be your own. **ROS 2**, the Robot Operating System 2, is open-source software that many robots use to let such programs work together. In this lesson you build a small version of its core in Python, with the cart of [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en), and look up where a point lies through the coordinate frames of a robot.

    **An everyday example.** A radio station sends out its program on one frequency, and every radio tuned to that frequency plays it. The station does not know who listens, and a radio that is switched off does not stop the station. A second station sends on a frequency of its own.
    """)
    return


@app.cell(hide_code=True)
def predict_crash():
    guess_crash = L.guess(
        "crash",
        question="The software of a cart is split into four programs that send each other messages: one measures where the cart is, one works out the push, one drives the motor, and one writes everything to a log. After 3 s, the program that writes the log crashes. What does the cart do?",
        options={
            "right": "It drives to the goal, as before",
            "stop": "It stops at once, since the messages between the other programs go through the log",
            "wait": "It stops a moment later, since the program that measures waits for the log",
        },
        reveal="**It drives to the goal, as before.** The program that measures sends its message to whoever listens, and waits for nobody; the other programs do not even know the log exists. Only the log stops, after 120 of its 400 lines.",
    )
    guess_crash
    return (guess_crash,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        Despite its name, ROS 2 is not an operating system: it runs on top of one, mostly Linux, as a set of libraries and tools for building the software of a robot out of separate programs.

        Each of those programs is a **node**: a program with one job, such as reading the laser scanner or driving the motors. Nodes do not call each other's functions. They send each other messages, small records with fixed fields, such as a distance in meters. A message goes over a **topic**: a channel with a name, such as `/scan` or `/position`. A node publishes a message on a topic, and every node that subscribed to that topic gets a copy. This is **publish-subscribe**: the node that publishes does not know who listens, or whether anyone does, and a node that subscribes does not know who publishes. A topic carries a stream: a laser scanner publishes ten or more scans a second.

        Below, the cart of [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en) as four nodes. Every 0.05 s, the node `sensor` measures where the cart is and publishes it on `/position`. The node `controller` subscribed to `/position`: it works out the push with K = 2 and publishes it on `/push`. The node `motors` subscribed to `/push`, and pushes the cart until the next push arrives. The node `logger` subscribed to both topics and writes every message down.
        """),
        mo.Html(C.graph_html(L.lang)),
        mo.md(r"""
        In the code of this lesson, a list of subscriptions says which node listens to which topic, with one pair (node, topic) for each:

        ```
        SUBSCRIPTIONS = [("controller", "/position"), ("logger", "/position"),
                         ("motors", "/push"), ("logger", "/push")]
        ```

        Handing a message to the nodes that subscribed to its topic is the job of the **middleware**, the layer under the nodes. ROS 2 uses DDS, the Data Distribution Service: a standard for exchanging data between programs, also between computers on a network. The nodes find each other on the network themselves, without a central program. A new node, such as a screen that shows where the cart is, needs one more subscription, and the other nodes do not change. When the logger crashes, the cart drives on, exactly as in the lesson on feedback control: it shoots 3.6 cm past the goal and then stands still at 1 m.

        **Two more ways to talk.** Not everything is a stream. A **service** is a question with one answer: a node sends a request and gets one response, such as "give me the map". An **action** is for a long task: a node sends a goal, such as "drive to the dock", gets feedback along the way, such as the distance still to go, and a result at the end; it can also cancel the goal halfway. In ROS 2, an action is itself built from services and topics.
        """),
        mo.Html(C.talk_html(L.lang)),
        mo.md(r"""
        **Where is everything? The transform tree.** Each part of a robot has a coordinate frame of its own, as in [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en). The laser scanner sees a wall 1 m straight ahead in its own frame, but the planner needs to know where that wall is on the map. ROS 2 keeps the frames of a robot in a **transform tree**, with its library tf2: every frame has one parent, and a matrix that takes coordinates from the frame to its parent. The frames of the robot of this lesson:

        - `map`: the map of the building, at the root of the tree
        - `odom`: the place from which the robot counts its wheel turns, 0.5 m from the origin of the map
        - `base_link`: the middle of the robot, with x straight ahead; it stands at (2, 1) in `odom`, turned a quarter turn
        - `laser`: the scanner, 0.2 m in front of the middle
        - `camera`: a camera 0.1 m behind the middle, looking backward

        In code, a dict gives each frame its parent and its matrix, made with `frame_matrix(x, y, theta)` from the lesson on coordinates: the matrix of a frame at (x, y), turned by theta.

        ```
        TREE = {"odom": ("map", frame_matrix(0.5, 0.0, 0.0)),
                "base_link": ("odom", frame_matrix(2.0, 1.0, np.pi / 2)),
                "laser": ("base_link", frame_matrix(0.2, 0.0, 0.0)),
                "camera": ("base_link", frame_matrix(-0.1, 0.0, np.pi))}
        ```

        To find where a point the laser sees lies on the map, start at `laser` and go up the tree to the root: multiply by the matrix to `base_link`, then by the one to `odom`, then by the one to `map`. The point 1 m ahead of the laser, (1, 0), is (1.2, 0) in `base_link`, (2, 2.2) in `odom` and (2.5, 2.2) on the map.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **ROS 2** | the Robot Operating System 2: libraries and tools to build the software of a robot from nodes that send each other messages; not an operating system | — |
        | **node** | in ROS 2: a program with one job, which talks to other nodes only through messages | `"controller"` |
        | **topic** | a channel with a name, for messages of one kind; every node that subscribed gets every message published on it | `"/position"` |
        | **publish-subscribe** | a node publishes on a topic without knowing who listens, and every node that subscribed to the topic gets a copy | `deliver(subscriptions, topic, message)` |
        | **middleware** | the layer under the nodes that hands every message to the nodes that subscribed; in ROS 2, DDS | — |
        | **service** | a request with one response, such as "give me the map" | — |
        | **action** | a long task: a goal, feedback along the way and a result, which can be canceled halfway | — |
        | **transform tree** | the frames of a robot in a tree: each frame has one parent and a matrix to it; tf2 keeps it | `TREE` |
        """),
        L.watch_out("Elsewhere in the course, a node is also a point in a drawing of points joined by lines; in ROS 2, a node is a program. And an action in ROS 2 is a long task with feedback, not the action of an agent in reinforcement learning, which is one move in one step."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To build the software of a robot from nodes:

    1. Split it into nodes, each with one job: a node gets a message, does its job, and gives back the messages it publishes.
    2. Give every stream of messages a topic, and let each node subscribe to the topics it needs.
    3. Deliver every message to each node that subscribed to its topic, and to no other.
    4. Use a service for a question with one answer, and an action for a long task with feedback.
    5. Give every part of the robot a frame, with its parent and the matrix to it. To put a point on the map, multiply by the matrices from its frame up to the root.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Two tools for this lesson. A `for` loop over the pairs of the subscriptions, with an `if`, picks out the nodes that subscribed to one topic. And a point in homogeneous coordinates, (x, y, 1), goes from one frame to the next with `@`: here the point 1 m ahead of the laser goes to `base_link` and from there to `odom`, with both matrices written out. Run the cell.
    """)
    return


@app.cell
def example_nodes():
    import numpy as np

    _subscriptions = [("controller", "/position"), ("logger", "/position"),
                      ("motors", "/push"), ("logger", "/push")]
    for _node, _topic in _subscriptions:
        if _topic == "/push":
            print(_node, "gets the push")

    _laser = np.array([[1.0, 0.0, 0.2], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    _base = np.array([[0.0, -1.0, 2.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    _p = np.array([1.0, 0.0, 1.0])   # 1 m ahead of the laser
    print(_laser @ _p)
    print(_base @ _laser @ _p)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The pairs with `/push` are those of `motors` and `logger`: they get the push, and `controller` does not. The point 1 m ahead of the laser is (1.2, 0, 1) in `base_link`, 0.2 m further from the middle, and (2, 2.2, 1) in `odom`: the quarter turn takes the x-axis of the robot to the y-axis of `odom`, and the move adds (2, 1). Read `_base @ _laser @ _p` from right to left: first the laser, then the robot.

    Below, the four nodes during the run. The slider sets the time, from 0 to 5 s in steps of 0.1 s, and each topic shows its message of that moment.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Time (s)", lambda _v: C.time_frame(_v, L.lang),
                             start=1.0, values=list(C.TIMES), role="",
                             task="Find the moment the push turns negative: the cart is past the goal, and the motors brake.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    The push is 2 m/s² at the start, with the cart 1 m short, and shrinks as the cart comes closer. At 2.4 s, the cart is just past 1 m, and the push turns negative: the motors brake. In every step of 0.05 s, two messages go out and each reaches two nodes: in 10 s, 400 messages, 800 deliveries and 400 lines in the log.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_deliver():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Deliver a message

        `deliver(subscriptions, topic, message)` gets the `subscriptions`, a list of (node, topic) pairs, and one `message` that was published on `topic`. It should give what the middleware does with it: a list with a pair (node, message) for every node that subscribed to that topic. The loop goes over the pairs as `node` and `wanted`, the topic that node wants, and `out` collects the pairs. Replace the two `...`: the test whether `wanted` is the `topic` of the message, and the pair that goes into `out` with `out.append`. The check calls `deliver(SUBSCRIPTIONS, "/position", 0.43)`, for the cart of the lesson, and tries six other messages and lists. The picture hands out four messages with your function, in a robot with six nodes.
        """),
        L.task("Fill in the two `...`, so `deliver` hands the message to every node that subscribed to its topic."),
    ])
    return


@app.cell(hide_code=True)
def exercise_deliver():
    box_deliver = L.code_box("deliver", lines=8)
    box_deliver
    return (box_deliver,)


@app.cell(hide_code=True)
def check_deliver(box_deliver):
    result_deliver = L.check("deliver", box_deliver.value)
    result_deliver
    return (result_deliver,)


@app.cell(hide_code=True)
def hints_deliver():
    L.hints(
        "deliver",
        [
            "Step 3 of the recipe. Which subscriptions are for the topic of this message?",
            "`wanted == topic` is `True` for a subscription to this topic. The node gets a pair: its own name, and the message.",
            "`out.append((node, ___))`",
        ],
        why="`wanted == topic` picks the subscriptions to this topic, and `out.append((node, message))` hands each of those nodes the message. For `/position`, `controller` and `logger` get 0.43, and `motors`, which subscribed only to `/push`, gets nothing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_controller():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The node controller

        `controller(position)` is the node `controller` of the cart. It gets each message on `/position`, where the cart is in meters, and should give the messages it publishes, as a list of (topic, message) pairs: here one, the push of proportional control on `/push`. `GOAL` is the goal, 1 m, and `GAIN` the gain K = 2. Replace the two `...`: the `push`, `GAIN` times the control error, and the topic the motors subscribed to. The check calls `controller(0.0)`, for the cart standing still at the start, and tries five other positions. The picture runs the cart for 10 s with your node in place of the course's.
        """),
        L.task("Fill in the two `...`, so `controller` publishes the push on the topic of the motors."),
    ])
    return


@app.cell(hide_code=True)
def exercise_controller():
    box_controller = L.code_box("controller", lines=8)
    box_controller
    return (box_controller,)


@app.cell(hide_code=True)
def check_controller(box_controller):
    result_controller = L.check("controller", box_controller.value)
    result_controller
    return (result_controller,)


@app.cell(hide_code=True)
def hints_controller():
    L.hints(
        "controller",
        [
            "Step 1 of the recipe. What does proportional control push, and which topic do the motors listen to?",
            "The control error is `GOAL - position`, and the push is `GAIN` times it. The motors subscribed to `/push`.",
            "`push = GAIN * (___)`",
        ],
        why="`GAIN * (GOAL - position)` is the push of proportional control, and `\"/push\"` the topic of the motors. Your node does not know who listens: the motors and the logger each subscribed to `/push` themselves.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Up the transform tree

        `where(tree, frame, point)` gets a transform `tree`, a `frame` and a `point` (x, y) in that frame. It should give where the point lies at the root of the tree, such as `map`. The `tree` is a dict like `TREE` above: for each frame, its parent and the matrix `T` from the frame to its parent. The point `p` starts in homogeneous coordinates, made with `np.array`. The loop `for _ in range(len(tree))` goes up at most one step for each frame, and `if frame in tree` stops at the root, which has no parent. Replace the two `...`: the point in the coordinates of the `parent`, and the frame the next step starts from. At the end, `p[:2]` gives x and y. The check calls `where(TREE, "laser", (1.0, 0.0))`, for the point 1 m ahead of the laser, and tries eight other frames, points and trees. The picture puts what the laser and the camera see on the map with your function.
        """),
        L.task("Fill in the two `...`, so `where` takes the point from frame to parent, up to the root."),
    ])
    return


@app.cell(hide_code=True)
def exercise_where():
    box_where = L.code_box("where", lines=12)
    box_where
    return (box_where,)


@app.cell(hide_code=True)
def check_where(box_where):
    result_where = L.check("where", box_where.value)
    result_where
    return (result_where,)


@app.cell(hide_code=True)
def hints_where():
    L.hints(
        "where",
        [
            "Step 5 of the recipe. How does a point go from a frame to its parent, and where is it after that step?",
            "The matrix `T` acts on the point: `T @ p`. After the step, the point is in the coordinates of `parent`, and the next step starts there.",
            "`p = T @ p` and `frame = ___`",
        ],
        why="`T @ p` takes the point from `frame` to `parent`, and `frame = parent` moves one step up the tree. For the laser, (1, 0) becomes (1.2, 0) in `base_link`, (2, 2.2) in `odom` and (2.5, 2.2) on the map.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_talk():
    mo.md(r"""
    ### Exercise 4. Topic, service or action?
    """)
    return


@app.cell(hide_code=True)
def choice_talk_cell():
    choice_talk = L.choice(
        "talk",
        question="A cleaning robot should drive to its charging dock, which takes up to a minute. An app on a phone sends it there, should show how far it still has to go, and may call the drive off. Which way of talking fits?",
        options={
            "right": "An action: a goal, feedback on the way, and a result",
            "service": "A service: the app asks once, and gets one answer when the robot is at the dock",
            "topic": "A topic: the app publishes the dock as a goal, and the robot subscribes to it",
        },
        correct="right",
        why={
            "right": "An action sends a goal, reports how far the robot still has to go while it drives, gives a result at the end, and can be canceled halfway. Nav2, the navigation software for ROS 2, offers driving to a goal as exactly such an action.",
            "service": "A service answers once, at the end: how would the app show the distance still to go, or call the drive off?",
            "topic": "A topic carries messages one way, without an answer: how does the app hear that the robot reached the dock?",
        },
    )
    choice_talk
    return (choice_talk,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    At Stanford University, in the robotics lab of Ken Salisbury, two students, Eric Berger and Keenan Wyrobek, saw lab after lab write the same robot software again. They wanted to break, in the words of Wyrobek, “this cycle of 90 percent duplicating what someone else has already done”. The company Willow Garage in Palo Alto took the work on, and on 7 November 2007 its code got the name ROS. Willow Garage built the PR2 robot around it and gave copies to research labs, which had to share their work on it as open source. ROS 2 was rebuilt on DDS, for robots in products, for several robots on one network and without a central program; its first full release, Ardent, came out in December 2017. ROS 1 reached its end of life on 31 May 2025, and a new release of ROS 2, Lyrical Luth, came out in May 2026.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measure, compare, correct: feedback control](/course/open/rob-feedback?lang=en), one function measured, compared and pushed. Here the same loop is four nodes that send each other messages over two topics, and the cart drives exactly the same. You wrote what the middleware does with a message, the node that works out the push, and the walk up a transform tree that puts what a laser sees on the map, with the matrices of [Move, turn and scale: coordinates and transformations](/course/open/math-coordinates-rotation?lang=en). The domain *Robotics and embodied AI* builds on this: in the next lesson, *A robot in a file: URDF and MJCF*, a file describes what a robot is built of, its links and its joints, and the tree of its frames comes from that file.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_talk, result_controller, result_deliver, result_where):
    L.wrap_up(result_deliver, result_controller, result_where, choice_talk)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
