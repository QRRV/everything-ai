# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-actuators. Route: course/route/lessen/robotica.yaml. Checks, the gears, the arm, the gearboxes and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-actuators", "en")
    C = L.checks   # the gears, the arm of the slider, the gearboxes, the course's geared and pick_ratio


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ticks():
    quick_ticks = L.choice(
        "quick-ticks",
        question="A wheel encoder counts 360 ticks for each turn of its wheel, and it counted 90. How far did the wheel turn?",
        options={
            "right": "A quarter of a turn",
            "ninety": "90 turns, since the encoder counts one tick for every whole turn of the wheel",
            "half": "Half a turn",
        },
        correct="right",
        why={
            "right": "90 of 360 ticks is 90 / 360 = 0.25 turn: a quarter of a turn. For a wheel with a radius of 5 cm, that rolls the robot 7.9 cm.",
            "ninety": "One tick is a small piece of a turn: how many ticks make one whole turn? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
            "half": "Half a turn is 180 ticks: what part of 360 is 90? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
        },
    )
    quick_ticks
    return (quick_ticks,)


@app.cell(hide_code=True)
def quick_check_outside():
    quick_outside = L.choice(
        "quick-outside",
        question="Which of these sensors is an exteroceptive sensor?",
        options={
            "right": "A lidar",
            "gyro": "A gyroscope, since it measures how fast the robot turns in the room around it",
            "encoder": "A wheel encoder",
        },
        correct="right",
        why={
            "right": "A lidar measures the distance to the walls and the things around the robot: the world outside it.",
            "gyro": "The gyroscope turns along with the robot: does it measure the robot itself, or something outside it? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
            "encoder": "A wheel encoder counts how far a wheel of the robot turned: is that the robot itself, or the world? See [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en).",
        },
    )
    quick_outside
    return (quick_outside,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), the robot got senses. Sensing is one end of the sense-plan-act loop; the other end is acting. A robot arm in a factory lifts a box, a robot vacuum drives its wheels, a robot hand closes around a strawberry: each time, an actuator turns a command into movement. An electric motor spins thousands of times a minute but pushes weakly, while a joint has to turn slowly and hold a heavy load. In this lesson you see what a gearbox does about that, work out which gearbox lets a motor hold a load, sort objects by the gripper that fits them, and choose the actuator for a robot leg.

    **An everyday example.** On a bicycle, the lowest gear makes a steep hill easy: you pedal fast while the wheel turns slowly, with a lot of force. In the highest gear, every turn of the pedals takes you far, and starting to ride is hard work.
    """)
    return


@app.cell(hide_code=True)
def predict_spin():
    guess_spin = L.guess(
        "spin",
        question="A motor turns at 3000 rpm (turns per minute) with a torque of 0.5 N·m: that is how hard it turns. It drives a joint through a gearbox of 50:1. Ignoring friction, what does the joint get?",
        options={
            "right": "60 rpm and 25 N·m",
            "same": "3000 rpm and 25 N·m, since a gearbox raises the torque and leaves the speed as it is",
            "fast": "150000 rpm and 0.01 N·m",
        },
        reveal="**60 rpm and 25 N·m.** A gearbox of 50:1 turns the joint once for every 50 turns of the motor: 3000 / 50 = 60 rpm. What the joint loses in speed, it gains in torque: 0.5 · 50 = 25 N·m. A gearbox cannot give more of both at once: it trades one for the other. In a real gearbox, friction between the teeth takes a part of the torque, often a tenth or more.",
    )
    guess_spin
    return (guess_spin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        How hard something turns is called its **torque**. Push on a door near its hinges and it hardly moves; push just as hard at the handle and it swings open. The same force does more at a larger distance from the axle: torque is the force times that distance, in newton meters, N·m. Gravity pulls on each kilogram with a force of 9.81 newtons. A box of 2 kg at the end of an arm 0.5 m long pulls with 2 · 9.81 = 19.62 N, and turns the arm down with 19.62 · 0.5 = 9.81 N·m. To hold the box level, the joint has to push back with at least that torque.

        An electric motor turns fast, often thousands of turns a minute (rpm), with little torque. A gearbox helps: a small gear on the motor drives a larger gear on the joint. The **gear ratio** says how many times the motor turns for one turn of the joint. With a gear ratio of n:1, the joint turns n times slower, with n times the torque. Friction between the teeth takes a part of the torque: in this lesson 10%, so 0.9 of it gets through. Below, a gear ratio of 3:1.
        """),
        mo.Html(C.gears_html(L.lang)),
        mo.md(r"""
        A large gear ratio has a price. The joint gets slower, and it also gets stiff: a push on the arm cannot turn the motor back, so a bump goes straight into the teeth of the gears. Robots use several kinds of actuator:

        | Actuator | How it works | Good at | Found in |
        |---|---|---|---|
        | electric motor with a gearbox | a motor spins, and gears make it slow and strong | precise, cheap, easy to control | most robot arms, robot vacuums |
        | hydraulic | oil under high pressure pushes a piston | great force from a small part | excavators, the Unimate of 1961, Atlas until 2024 |
        | pneumatic | air under pressure pushes a piston or fills a soft finger | fast, cheap, soft | grippers, suction cups, soft robots |
        | series elastic actuator | a motor with a gearbox, and a spring between the gearbox and the load | measures force, takes bumps softly | robot arms next to people, walking robots |
        | quasi-direct drive | a large motor with a small gear ratio, 10:1 or less | can be pushed back, feels the ground | robot dogs, jumping robots |

        A **series elastic actuator** puts a spring between the gearbox and the load. How far the spring stretches tells how hard the joint pushes, and the spring softens a bump: useful for a robot arm that works next to people. A **quasi-direct drive** goes the other way: a large motor with a small gear ratio. A push on the joint turns the motor back, and the current through the motor tells how hard the push was. A legged robot lands on such legs and feels the ground through them.

        At the end of an arm sits a **gripper**, the hand of the robot. Two hard fingers close around something small and strong, such as a bolt. A suction cup sucks the air out from under itself and holds on to a flat, smooth side, such as the top of a box. Soft fingers of silicone, bent by air pressure, close gently around a strawberry or a bread roll. A hand with five fingers can do much more, and is much harder to build and to control.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **torque** | how hard something turns: a force times its distance from the axle, in newton meters (N·m) | `torque` |
        | **gear ratio** | how many times the motor turns for one turn of the joint; n:1 makes the joint n times slower and n times stronger | `ratio` |
        | **gripper** | the hand at the end of a robot arm, such as two fingers, a suction cup or soft fingers | |
        | **series elastic actuator** | a motor with a gearbox and a spring between the gearbox and the load, which measures force and softens bumps | |
        | **quasi-direct drive** | an actuator with a large motor and a small gear ratio, which a push on the joint can turn back | |
        """),
        L.watch_out("Torque is not a force. A force is in newtons (N); a torque is a force times a distance, in newton meters (N·m). The same box needs twice the torque at the end of an arm twice as long."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To pick a gearbox for a joint:

    1. Work out the torque the load needs: mass · 9.81 · the distance from the joint.
    2. Look up the speed and the torque of the motor.
    3. For a gear ratio n:1, the joint turns at rpm / n, with torque · n · 0.9.
    4. Take the smallest ratio that gives at least the torque of step 1: every larger ratio only makes the joint slower.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A box of 2 kg at the end of an arm 0.5 m long, and the motor of the guess, 3000 rpm and 0.5 N·m, behind a gearbox of 10:1. The cell does step 1 of the recipe, then step 3, and rounds to two decimals. Run the cell.
    """)
    return


@app.cell
def example_gearbox():
    _mass = 2.0
    _arm = 0.5
    print(round(_mass * 9.81 * _arm, 2))

    _motor_rpm = 3000
    _motor_torque = 0.5
    _ratio = 10
    print(_motor_rpm / _ratio, round(_motor_torque * _ratio * 0.9, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The load needs 9.81 N·m, and behind 10:1 the joint gets 4.5 N·m, less than half of that. The arm sags. It does turn fast: 300 rpm, five turns a second.

    The picture below shows the same arm, box and motor, with the torque at the joint as a bar and the torque the load needs as a dashed mark. Move the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_ratio_cell():
    explore_ratio = L.explore("ratio", "gear ratio", lambda r: C.arm_frame(r, L.lang), start=10,
                              values=list(C.SLIDER_RATIOS), role="",
                              task="Find the smallest gear ratio at which the arm holds the box level.")
    explore_ratio
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 20:1 the joint gets 9 N·m, just short of the 9.81 it needs. From 30:1 on, it holds the box: 13.5 N·m, at 100 rpm. At 100:1 it holds the box with plenty to spare, at 30 rpm, more than three times slower. Step 4 of the recipe takes 30:1. Without friction, 20:1 would give 10 N·m and just hold: the lost 10% decides it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_geared():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Through a gearbox

        `geared(rpm, torque, ratio)` gets the speed of a motor in rpm, its torque in N·m and the gear ratio of its gearbox, and should give the speed and the torque at the joint. The box knows `EFFICIENCY`, 0.9: the part of the torque that gets through the gears. Replace the two `...`: `joint_rpm` and `joint_torque`. The function gives both back with `return joint_rpm, joint_torque`. The check calls `geared(3000, 0.5, 50)`, and tries five other motors and gearboxes, among them a gear ratio of 1 and a motor that stands still. The picture draws your torque at the joint for gear ratios from 1 to 100.
        """),
        L.task("Fill in the two `...`, so `geared` gives the speed and the torque at the joint."),
    ])
    return


@app.cell(hide_code=True)
def exercise_geared():
    box_geared = L.code_box("geared", lines=6)
    box_geared
    return (box_geared,)


@app.cell(hide_code=True)
def check_geared(box_geared):
    result_geared = L.check("geared", box_geared.value)
    result_geared
    return (result_geared,)


@app.cell(hide_code=True)
def hints_geared():
    L.hints(
        "geared",
        [
            "Step 3 of the recipe: a gear ratio of 50:1 makes the joint 50 times slower. What does it do to the torque?",
            "Divide `rpm` by `ratio` for the speed. Multiply `torque` by `ratio`, and then by `EFFICIENCY` for the friction.",
            "`joint_rpm = rpm / ratio` and `joint_torque = torque * ratio * ___`",
        ],
        why="`rpm / ratio` makes the joint `ratio` times slower, and `torque * ratio * EFFICIENCY` makes it `ratio` times stronger, minus the 10% lost to friction. For 3000 rpm and 0.5 N·m behind 50:1, that is 60 rpm and 22.5 N·m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ratio():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The smallest gearbox that holds

        `pick_ratio(mass, arm, motor_torque)` gets a load of `mass` kg at the end of an arm `arm` m long and a motor with a torque of `motor_torque` N·m, and should give the smallest gearbox that holds the load level. The box knows `G`, 9.81, `EFFICIENCY`, 0.9, and `RATIOS`, the gear ratios to choose from, smallest first: 5, 10, 20, 30, 50 and 100. Replace the two `...`: `needed`, the torque the load needs, and the test in the `if`: does this `ratio` give enough torque at the joint? When no gearbox is enough, the function ends with `return None`. The check calls `pick_ratio(2.0, 0.5, 0.5)`, the arm of the slider, and tries five other loads and motors, among them one that no gearbox can hold. The picture draws the torque of every gearbox in `RATIOS` and marks the one your function picks.
        """),
        L.task("Fill in the two `...`, so `pick_ratio` gives the smallest gearbox that holds the load."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ratio():
    box_ratio = L.code_box("ratio", lines=9)
    box_ratio
    return (box_ratio,)


@app.cell(hide_code=True)
def check_ratio(box_ratio):
    result_ratio = L.check("ratio", box_ratio.value)
    result_ratio
    return (result_ratio,)


@app.cell(hide_code=True)
def hints_ratio():
    L.hints(
        "ratio",
        [
            "Step 1 of the recipe gives `needed`. Inside the loop, steps 3 and 4: which torque does the joint get with this `ratio`, and is that enough?",
            "`needed` is `mass` times `G` times `arm`. In the `if`, compare `motor_torque * ratio * EFFICIENCY` with `needed`: at least as much is enough.",
            "`needed = mass * G * arm` and `if motor_torque * ratio * EFFICIENCY >= ___:`",
        ],
        why="`mass * G * arm` is the torque the load needs, 9.81 N·m for 2 kg at 0.5 m. `RATIOS` goes from small to large, so the first `ratio` with `motor_torque * ratio * EFFICIENCY >= needed` is the smallest gearbox that holds the load: 30:1, with 13.5 N·m. When none is enough, the loop ends and the function gives `None`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_grippers():
    mo.md(r"""
    ### Exercise 3. A gripper for each object

    Give each object the gripper that fits it. Ask about each: is there a flat, smooth side for a suction cup? And what does a hard squeeze do to it?
    """)
    return


@app.cell(hide_code=True)
def exercise_grippers():
    sort_grippers = L.sort("grippers")
    sort_grippers
    return (sort_grippers,)


@app.cell(hide_code=True)
def check_grippers(sort_grippers):
    result_grippers = L.check("grippers", sort_grippers)
    result_grippers
    return (result_grippers,)


@app.cell(hide_code=True)
def hints_grippers():
    L.hints(
        "grippers",
        [
            "For each object, ask two questions: is there a flat, smooth side for a suction cup to seal on? And what happens when hard fingers squeeze it?",
            "The box, the sheet of glass and the envelope have a flat, smooth side. The strawberry, the bread roll and the peach get damaged by a hard squeeze.",
            "The suction cup gets the box, the glass and the envelope; soft fingers get the strawberry, the bread roll and the ___. What is left for two hard fingers?",
        ],
        why="**A suction cup:** the cardboard box, the sheet of glass, the envelope. **Two hard fingers:** the bolt, the test tube, the screwdriver. **Soft fingers:** the strawberry, the bread roll, the peach. The glass is too wide for fingers and the envelope too thin, while the bolt and the test tube are too small and round for a suction cup to seal on.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leg():
    mo.md(r"""
    ### Exercise 4. A leg that lands
    """)
    return


@app.cell(hide_code=True)
def choice_leg_cell():
    choice_leg = L.choice(
        "leg",
        question="A walking robot lands on its legs with every step, and the ground pushes back hard. Which actuator fits its knees best?",
        options={
            "right": "A large motor with a small gear ratio",
            "high": "A small motor with a gear ratio of 100:1, since the high ratio gives the most torque",
            "rigid": "Any motor, as long as the leg is as stiff as possible, so it never gives way",
        },
        correct="right",
        why={
            "right": "A large motor gives enough torque with a small gear ratio, 10:1 or less: a quasi-direct drive. The landing pushes the joint back, the motor gives way a little, like your own knee, and its current tells the robot how hard it landed. Behind 100:1, the bump would go straight into the gears.",
            "high": "100:1 gives plenty of torque, but can the ground push such a joint back when the foot lands? Where does the bump go?",
            "rigid": "A leg that never gives way takes the whole bump at once: what does that do to the gears, and to the robot?",
        },
    )
    choice_leg
    return (choice_leg,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1961, the robot arm Unimate went to work in a General Motors factory in New Jersey, lifting hot metal parts out of a die-casting machine; hydraulics moved its arm. In 1995, Gill Pratt and Matthew Williamson of MIT described the series elastic actuator: a spring between the motor and the load, so the robot can measure its force and take a bump. In 2015, a team of the TU Berlin won the Amazon Picking Challenge, in which robots took items from warehouse shelves, with a suction cup on a robot arm. In April 2024, Boston Dynamics retired its hydraulic robot Atlas and showed a new Atlas, moved by electric motors only.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en), the robot got senses; in this lesson it got muscles and hands. Sensing and acting are the two ends of the sense-plan-act loop. The domain *Robotics and embodied AI* builds on both: the motors of two wheels drive a robot, their encoders count how far each wheel turned, and a controller compares that with where the robot should be and sets the motors again. The next lesson, *Two noisy sensors know more than one: sensor fusion*, returns to the sensors: two of them together tell more than either one alone.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_leg, result_geared, result_grippers, result_ratio):
    L.wrap_up(result_geared, result_ratio, result_grippers, choice_leg)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
