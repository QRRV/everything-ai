# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-behavior-trees. Route: course/route/lessen/robotica.yaml. Checks, the room, the robot vacuum and its battery, the state machine, the tree, the runs, the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-behavior-trees", "en")
    C = L.checks   # the room and the robot vacuum, the course's step, blocks, sequence, fallback and tree, and the runs


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_highest():
    quick_highest = L.choice(
        "quick-highest",
        question="A robot has three levels of behavior. Right now, level 0 (wander) proposes to drive straight ahead, level 1 (follow the wall) proposes to drive along a wall, and level 2 (avoid) proposes to turn left on the spot. What does the robot do?",
        options={
            "right": "It turns left on the spot",
            "middle": "It drives along the wall, since that level is in the middle",
            "sum": "It adds the three proposals up and drives a curve to the left",
        },
        correct="right",
        why={
            "right": "The highest level that proposes something wins: avoid, level 2, overrides the two levels below it.",
            "middle": "Which level wins in a stack of levels: the one in the middle, or the highest that proposes something? See [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en).",
            "sum": "Does a higher level add its proposal to the ones below it, or replace them? See [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en).",
        },
    )
    quick_highest
    return (quick_highest,)


@app.cell(hide_code=True)
def quick_check_none():
    quick_none = L.choice(
        "quick-none",
        question="In a robot with behaviors stacked in levels, one level has nothing to say about what the sensors read now. What should it give?",
        options={
            "right": "`None`",
            "stand": "`(0.0, 0.0)`: a proposal to stand still",
            "last": "The proposal it gave a tenth of a second ago, so the robot keeps doing the same",
        },
        correct="right",
        why={
            "right": "`None` lets the levels below it drive. Standing still would be a proposal too, and would override them.",
            "stand": "Standing still is a proposal too: what happens then to the levels below it? See [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en).",
            "last": "Does a reactive level remember what it proposed before, or react to what the sensors read now? See [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en).",
        },
    )
    quick_none
    return (quick_none,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot does more than react. A robot vacuum cleans a room, goes back to its dock when its battery runs low, charges, and goes on where it left off: whole tasks, each lasting minutes, one after the other. The reflexes of [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en) react to what the sensors read now; for tasks, a robot has to know what it is busy with, and when to switch. A **finite-state machine** writes that down as states and the transitions between them. A **behavior tree** builds the same from small blocks, and is easier to extend: Nav2, the navigation software of ROS 2, runs on behavior trees.

    **An everyday example.** A washing machine runs its program in states: fill, wash, rinse, spin. A full drum moves it from filling to washing, and a timer from washing to rinsing. A pause button has to work in every one of those states.
    """)
    return


@app.cell(hide_code=True)
def predict_arrive():
    guess_arrive = L.guess(
        "arrive",
        question="The robot vacuum of this lesson drives at 0.25 m/s and uses 1% of its battery for every second it drives. Once the battery drops below 20%, it stops cleaning and drives straight back to its dock, 3.2 m away at that moment. With how much battery does it arrive?",
        options={
            "right": "7%",
            "twenty": "20%, since the way back costs nothing",
            "empty": "0%: the battery runs out on the way, before the robot reaches its dock",
        },
        reveal="**7%.** At 80.1 s, the battery is at 19.9%, and the robot is at (3.40, 1.80), 3.21 m from the dock. At 0.25 m/s, the way back takes 12.9 s and costs 12.9%: the robot arrives at 93.0 s with 7.0%. The point of the path furthest from the dock is 3.70 m away, 14.8% of the battery: 20% leaves room for the way back from anywhere.",
    )
    guess_arrive
    return (guess_arrive,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The robot of this lesson is a robot vacuum, round and 30 cm across, in a room of 4 by 3 m. Its dock stands against the left wall, at (0.2, 1.5): there, and only there, it charges, 5% a second. It cleans the room row by row: nine rows of 3.4 m, 0.3 m apart, 33.0 m in all, at 0.25 m/s. Every second it drives costs 1% of its battery; standing still costs nothing. Ten times a second, its control looks at a dict `robot`, such as `{"battery": 19.9, "at_dock": False, "paused": False}`, and picks one task: clean, go to the dock, or charge.

        A **finite-state machine** picks the task with states. Here, the state is the task: `"clean"`, `"dock"` or `"charge"`. A transition moves the machine from one state to the next: from cleaning to the dock when the battery drops below `LOW` = 20%, from the dock to charging once the robot is there, and back to cleaning when the battery reaches `FULL` = 100%. In code, a function `step(state, robot)` gives the next state, and with no transition, the state stays the same.
        """),
        mo.Html(C.machine_html(L.lang)),
        mo.md(r"""
        A **behavior tree** builds the same from small blocks, and picks the task anew at every tick: ten times a second, the robot calls the block at the top, the root. Each block gives back `"success"`, `"failure"` or `"running"`. The blocks at the bottom, the leaves, are conditions, which test something, and tasks, which do something. Above them:

        - a **sequence**, drawn as →, ticks its children in turn, as long as they succeed; at the first that does not, it stops and gives back what that child gave;
        - a **fallback**, drawn as ?, ticks its children in turn, until one does not fail; that one's answer is its answer.

        The tree of the robot vacuum is a fallback: try to recharge, and when that fails, clean. Recharging is a sequence: does the robot need to charge, then go to the dock, then charge.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        The blocks are short functions. A condition gives `"success"` or `"failure"`; a task sets `robot["task"]` and gives `"running"` while it is busy, or `"success"` when it is done:

        ```python
        LOW = 20     # battery in percent: below this, go back to the dock
        FULL = 100   # battery in percent: charging ends here


        def needs_charge(robot):
            if robot["battery"] < LOW or (robot["at_dock"] and robot["battery"] < FULL):
                return "success"
            return "failure"


        def go_to_dock(robot):
            if robot["at_dock"]:
                return "success"
            robot["task"] = "dock"
            return "running"


        def charge(robot):
            if robot["battery"] >= FULL:
                return "success"
            robot["task"] = "charge"
            return "running"


        def clean(robot):
            robot["task"] = "clean"
            return "running"


        def fallback(children, robot):
            for child in children:
                result = child(robot)
                if result != "failure":
                    return result
            return "failure"


        def recharge(robot):
            return sequence([needs_charge, go_to_dock, charge], robot)


        def tree(robot):
            return fallback([recharge, clean], robot)
        ```

        The tree keeps nothing from one tick to the next: every tick starts again at the root. So `needs_charge` succeeds at the dock as long as the battery is not full; with only the test of 20%, the robot would drive off again as soon as it had charged past 20%. The task `clean` drives the robot along the rows, and remembers where it left off: after charging, it first drives back there.
        """),
        mo.Html(C.run_html(L.lang)),
        mo.md(r"""
        The state machine and the tree give the same run, tick for tick. The robot cleans until 80.1 s, when its battery drops below 20% at (3.40, 1.80). It drives to the dock and arrives at 93.0 s with 7.0%, charges until 111.6 s, drives back to where it left off and cleans on; at 150 s, its battery is at 61.6%.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **finite-state machine** | a fixed set of states, with one thing to do in each, and transitions that move it from one state to the next | `step(state, robot)` |
        | state | where the machine is now: here, the task the robot does | `"clean"` |
        | transition | a test that moves the machine from one state to another | `if state == "clean" and robot["battery"] < LOW:` |
        | **behavior tree** | a tree of small blocks, ticked from its root ten times a second, that picks the task anew at every tick | `tree(robot)` |
        | tick | one call of the tree from its root, and of the blocks it reaches | `tree(robot)` |
        | `"success"`, `"failure"`, `"running"` | what a block gives back: done, did not work, still busy | `return "running"` |
        | sequence (→) | a block that ticks its children in turn, as long as they succeed | `sequence(children, robot)` |
        | fallback (?) | a block that ticks its children in turn, until one does not fail | `fallback(children, robot)` |
        | condition | a leaf that tests something, and gives success or failure | `needs_charge(robot)` |
        | task | a leaf that does something: running while busy, success when done | `charge(robot)` |
        | a function as a value | a function in a list, called later with `(...)` | `child(robot)` |
        """),
        L.watch_out("The word fallback means two things in this course. In the lessons on building apps, a fallback is a backup that an app switches to when a step fails, such as another model. In a behavior tree, a fallback is a block that tries its children in turn until one does not fail. Both try the next option when one fails."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To pick a task with a behavior tree, ten times a second:

    1. Tick the root: call it with the dict `robot`.
    2. A fallback ticks its children from left to right, and stops at the first that does not give `"failure"`: it gives what that child gave. When all fail, it gives `"failure"`.
    3. A sequence ticks its children from left to right, and stops at the first that does not give `"success"`: it gives what that child gave. When all succeed, it gives `"success"`.
    4. A condition tests the robot and gives `"success"` or `"failure"`. A task sets `robot["task"]` and gives `"running"`, or `"success"` when it is done.
    5. The robot does the task that was set, for 0.1 s.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell does three small parts: the battery after 80.1 s of driving, the test of a transition, and a loop over a list of functions, as in step 3 of the recipe. Run the cell.
    """)
    return


@app.cell
def example_blocks():
    _battery = 100.0 - 1.0 * 80.1   # driving at 1% a second
    print(round(_battery, 1))

    _state = "clean"
    if _state == "clean" and _battery < 20:
        _state = "dock"
    print(_state)

    _blocks = [min, max, len]   # three functions in a list
    for _block in _blocks:
        print(_block([3, 1, 2]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    After 80.1 s of driving, 19.9% is left: below 20%, so the state goes from `"clean"` to `"dock"`. A function is a value, as a number is: `[min, max, len]` is a list of three functions, and `_block([3, 1, 2])` calls each in turn, which prints 1, 3 and 3. A sequence does the same with its children: `child(robot)` calls them one by one.

    Below, the run of 150 s with the course's tree: the room from above, with the floor cleaned so far and the trail in the color of the task, and under it the tree at that tick, with what each block gives. Dashed blocks are not ticked; the block that sets the robot's task is filled in its color. Drag the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Time (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Find the tick at which the robot stops cleaning, and the one at which it stops charging: which block changes its answer?")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At the start, the robot stands at its dock with a full battery: `needs_charge` fails, and the fallback ticks `clean`. Until 80.1 s, every tick goes the same way. At 80.1 s, the battery is at 19.9%: `needs_charge` succeeds, `go_to_dock` gives `"running"`, and `clean` is not ticked any more. From 93.0 s, the robot is at the dock: `go_to_dock` succeeds right away, and `charge` runs. At 111.6 s, the battery is full, `needs_charge` fails again, and `clean` takes the robot back to where it left off, which it reaches at 124.5 s. No block remembers what it did a tick before: the tree picks the task anew from the dict `robot`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The state machine

        `step(state, robot)` gets the `state` the robot is in, `"clean"`, `"dock"` or `"charge"`, and the dict `robot`, with `robot["battery"]` in percent and `robot["at_dock"]`, which is `True` at the dock. It gives the next state. The first transition is there: from `"clean"` to `"dock"` when the battery drops below `LOW`. Replace the three `...`: the test that ends `"dock"`, the state that comes after it, and the state that ends when the battery reaches `FULL`. With no transition, the last line keeps the state. The check calls `step("dock", {"battery": 7.0, "at_dock": True})` and tries eight other states and readings. The picture lets your `step` drive the robot for 150 s.
        """),
        L.task("Fill in the three `...`, so `step` moves the robot from the dock to charging, and from charging back to cleaning."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=14)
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
            "Look at the state machine in the figure: which arrow leaves `\"dock\"`, and what is written next to it?",
            "From `\"dock\"`, the robot goes on to `\"charge\"` once `robot[\"at_dock\"]` is `True`. The state that ends with a full battery is `\"charge\"` too.",
            "`if state == \"dock\" and robot[\"at_dock\"]:`, `return \"charge\"` and `if state == ___ and robot[\"battery\"] >= FULL:`",
        ],
        why="`robot[\"at_dock\"]`, `\"charge\"` and `\"charge\"`: at the dock, the machine goes from `\"dock\"` to `\"charge\"`, and once the battery is full, from `\"charge\"` back to `\"clean\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sequence():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Sequence

        `sequence(children, robot)` ticks its `children`, a list of blocks, one by one with `robot`. At the first `child` whose `result` is not `"success"`, it stops and gives back that `result`; when all succeed, the last line gives `"success"`. It is `fallback` the other way around: compare the test in `fallback`, in the code of the idea. Replace the two `...`. The check calls `sequence([needs_charge, go_to_dock, charge], {"battery": 15.0, "at_dock": False})` and tries eight other lists and robots. The picture lets the course's tree drive the robot for 150 s, with your `sequence` in `recharge`.
        """),
        L.task("Fill in the two `...`, so `sequence` stops at the first child that does not succeed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sequence():
    box_sequence = L.code_box("sequence", lines=8)
    box_sequence
    return (box_sequence,)


@app.cell(hide_code=True)
def check_sequence(box_sequence):
    result_sequence = L.check("sequence", box_sequence.value)
    result_sequence
    return (result_sequence,)


@app.cell(hide_code=True)
def hints_sequence():
    L.hints(
        "sequence",
        [
            "Compare with `fallback` in the code of the idea: which `result` makes a fallback stop, and which one should make a sequence stop?",
            "A sequence stops at the first child that does not succeed: `result != \"success\"`. It then gives back what that child gave.",
            "`if result != \"success\":` and `return ___`",
        ],
        why="`if result != \"success\":` and `return result`: with 15.0%, `go_to_dock` gives `\"running\"`, and the sequence passes that on, so the fallback above it stops too.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tree():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A pause button

        The robot vacuum gets a pause button: while it is pressed, the robot stands still where it is, whatever it was doing, and once it is released, the robot goes on. Two new blocks are ready. The condition `paused` succeeds while the button is pressed, and the task `stand_still` sets `robot["task"]` to `"still"`:

        ```python
        def paused(robot):
            if robot["paused"]:
                return "success"
            return "failure"


        def stand_still(robot):
            robot["task"] = "still"
            return "running"
        ```

        Replace the two `...` in `pause`, so it stands still while the button is pressed, and put `pause` in the list of `tree`, where it can stop the robot at any moment. The box can use the course's `sequence`, `fallback`, `recharge` and `clean`. The check calls `tree({"battery": 15.0, "at_dock": False, "paused": True})`, on the way to the dock, and tries six other robots: what counts is the task the robot gets. The picture lets your `tree` drive the robot for 150 s, with the button pressed from 30 to 40 s and from 95 to 100 s.
        """),
        L.task("Fill in the two `...` and add `pause` to `tree`, so the pause button stops the robot at any moment."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tree():
    box_tree = L.code_box("tree", lines=8)
    box_tree
    return (box_tree,)


@app.cell(hide_code=True)
def check_tree(box_tree):
    result_tree = L.check("tree", box_tree.value)
    result_tree
    return (result_tree,)


@app.cell(hide_code=True)
def hints_tree():
    L.hints(
        "tree",
        [
            "Step 2 of the recipe: a fallback ticks its children from left to right. Which block should come first, so the button works whatever the robot is doing?",
            "`pause` is a sequence of the condition `paused` and the task `stand_still`, in that order. In `tree`, `pause` goes in front of `recharge` and `clean`.",
            "`sequence([paused, stand_still], robot)` and `fallback([___, recharge, clean], robot)`",
        ],
        why="`sequence([paused, stand_still], robot)` and `fallback([pause, recharge, clean], robot)`: while the button is pressed, `pause` gives `\"running\"` and the fallback stops there; otherwise `paused` fails, so `pause` fails, and the tree goes on as before.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_remember():
    mo.md(r"""
    ### Exercise 4. Pause in the state machine
    """)
    return


@app.cell(hide_code=True)
def choice_remember_cell():
    choice_remember = L.choice(
        "remember",
        question="The pause button should work in the state machine of exercise 1 too: in every state, a press stops the robot, and after the press, the robot goes on with what it was doing. What does `step` need for that?",
        options={
            "right": "A pause state, and a way to know which state to go back to",
            "one": "One transition more: from `\"clean\"` to a pause state and back",
            "nothing": "Nothing new: `return state` already keeps the robot in its state while the button is pressed",
        },
        correct="right",
        why={
            "right": "Each of the three states needs a transition to a pause state, and the pause state needs to know where to go back to: three pause states, one for each, or a note of the state it came from. In the tree, one block in front did it all, at any moment.",
            "one": "Can the button be pressed on the way to the dock, or while charging?",
            "nothing": "In the state `\"clean\"`, what does the robot do while `step` keeps it there?",
        },
    )
    choice_remember
    return (choice_remember,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Machines with a finite number of states come from the design of switching circuits: George Mealy described them in 1955 in "A Method for Synthesizing Sequential Circuits", in the Bell System Technical Journal, and Edward Moore in 1956 in "Gedanken-experiments on Sequential Machines", in the book Automata Studies. In 2004, the Roomba Discovery of iRobot came with a self-charging Home Base: "Once it is done cleaning or its battery runs low, Roomba Discovery simply returns to the Home Base to charge." Behavior trees became known in computer games: in 2005, Damian Isla described at the Game Developers Conference how the AI of Halo 2 kept its many behaviors in hand with a tree, in "Handling Complexity in the Halo 2 AI". In 2012, Petter Ögren of FOI in Stockholm showed how behavior trees from games make the control of unmanned aircraft more modular, and with Michele Colledanchise, Ögren wrote the book "Behavior Trees in Robotics and AI: An Introduction" (2018). Nav2, the navigation software of ROS 2, runs its navigation as a behavior tree, built with the library BehaviorTree.CPP: when navigating fails, a fallback turns to recoveries, such as clearing its maps, spinning on the spot, waiting and backing up.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Layers of reflexes: behavior-based robots](/course/open/rob-subsumption?lang=en), levels of reflexes each turned a reading straight into a pair of speeds. Here, a robot switched between whole tasks: a finite-state machine with three states and three transitions, and a behavior tree of small blocks that gave the same run, and took a pause button with one block in front. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Cars, omni wheels and mecanum: other ways to roll*, the wheels themselves decide which moves a robot can make.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_remember, result_sequence, result_step, result_tree):
    L.wrap_up(result_step, result_sequence, result_tree, choice_remember)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
