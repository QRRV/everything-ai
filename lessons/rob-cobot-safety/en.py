# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-cobot-safety. Route: course/route/lessen/robotica.yaml. Checks, the limits of ISO/TS 15066, the times of the robot of the lesson, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-cobot-safety", "en")
    C = L.checks   # HUMAN, REACH, TOP, LIMITS, BUMP, the times of the robot of the lesson, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Distance, gaze and looks: robots among people](/course/open/rob-among-people?lang=en) and [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_stop():
    quick_stop = L.choice(
        "quick-stop",
        question="A robot is 2.5 m from a person and should stop 1.2 m from the person. How far does it drive?",
        options={
            "right": "1.3 m",
            "keep": "1.2 m: the distance to keep",
            "sum": "3.7 m: the distance plus the distance to keep",
        },
        correct="right",
        why={
            "right": "The robot drives the distance to the person minus the distance to keep: 2.5 − 1.2 = 1.3 m. In this lesson, the distance a robot keeps also depends on how fast it moves and how quickly it can stop.",
            "keep": "Is 1.2 m the distance the robot drives, or the distance it ends up from the person? See [Distance, gaze and looks: robots among people](/course/open/rob-among-people?lang=en).",
            "sum": "Does the robot drive past the person, or stop before the person? See [Distance, gaze and looks: robots among people](/course/open/rob-among-people?lang=en).",
        },
    )
    quick_stop
    return (quick_stop,)


@app.cell(hide_code=True)
def quick_check_cobot():
    quick_cobot = L.choice(
        "quick-cobot",
        question="What makes a cobot different from an industrial robot behind a fence?",
        options={
            "right": "It may work next to people, without a fence",
            "faster": "It moves faster, so the work at the table is done sooner",
            "heavier": "It lifts heavier parts than an arm behind a fence",
        },
        correct="right",
        why={
            "right": "A cobot is built to work next to people without a fence: it moves more slowly, limits its force and stops when it touches something. In this lesson, you work out how slow and how soft that has to be.",
            "faster": "Does a cobot move faster or more slowly than an arm behind a fence? See [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en).",
            "heavier": "Does a cobot lift more or less than an arm behind a fence? See [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en).",
        },
    )
    quick_cobot
    return (quick_cobot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A cobot works at the same table as a person: it hands over parts, holds a piece while the person screws it tight, or packs boxes. Without a fence, nothing keeps the person out of reach of the arm, so the robot itself has to make sure it never hurts anyone. It can do that in two ways: keep enough distance to stop before a person reaches it, or move so softly that a touch does not hurt. Both come down to numbers: how fast a person walks, how quickly the robot notices the person and brakes, and how hard a touch may be on each part of the body. In this lesson, you compute the distance a robot needs to stop in time, the highest speed it may have at a given distance, and the highest force allowed on a part of the body.

    **An everyday example.** On a highway, a driver keeps a gap to the car ahead. The faster both cars go, the bigger the gap has to be: the driver first needs a moment to see the brake lights, and then the car needs room to stop. A gap of two seconds grows with the speed by itself. A robot next to a person works the same way: the faster it moves, the more room it needs.
    """)
    return


@app.cell(hide_code=True)
def predict_walk():
    guess_walk = L.guess(
        "walk",
        question="A person walks toward a robot at 1.6 m/s. The robot needs 0.1 s to notice the person and 0.4 s to stop. How far does the person walk in that time?",
        options={
            "right": "0.8 m, almost a meter",
            "short": "0.16 m: only the time to notice counts",
            "long": "1.6 m: one second of walking",
        },
        reveal="**0.8 m, almost a meter.** The person keeps walking until the robot stands still: 0.1 + 0.4 = 0.5 s, and 1.6 m/s × 0.5 s = 0.8 m. The safety standards assume 1.6 m/s for a person who walks up to a machine, so a robot that only starts to stop when the person is close stops too late.",
    )
    guess_walk
    return (guess_walk,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four ways.** Since 2006, the safety standard for industrial robots, ISO 10218, has described how a robot may work with a person in the same space, and its edition of 2011 named four ways. The robot stops and waits while the person is in the shared space: a safety-rated monitored stop. The person guides the robot by hand. The robot watches how far away the person is, and slows down or stops in time: **speed and separation monitoring**. Or the robot is so light, slow and soft that a touch stays below set limits of force and pressure: **power and force limiting**. In February 2016, the technical specification ISO/TS 15066 added the numbers for the last two. This lesson is about those two.

        **Keeping distance.** With speed and separation monitoring, a sensor, such as a laser scanner on the floor or a camera above the table, measures where the person is. The robot needs a moment to notice the person, the reaction time T_r: a safety laser scanner reports a person within about 0.07 to 0.1 s. Then the robot brakes, which takes the stopping time T_s: up to about 0.4 s for a cobot like the UR5. All that time, the person keeps walking, and the standards assume 1.6 m/s for a person whose speed nobody measures. The **protective separation distance** is the smallest distance at which the robot can still stop before the person reaches it. For a robot at a constant speed v_r, it adds four parts: what the person walks, v_h × (T_r + T_s); what the robot drives on before it brakes, v_r × T_r; what the robot covers while it brakes, v_r × T_s / 2 when it brakes evenly; and a margin C, for a hand that reaches past the edge of what the sensor sees and for errors of the sensor. This lesson uses a margin of 0.2 m, as for a camera above a table; for a scanner on the floor, where a whole body walks in, the safety standard ISO 13855 of 2024 asks a margin of 1.2 m.
        """),
        mo.Html(C.parts_html(L.lang)),
        mo.md(r"""
        **Slowing down.** Turn the sum around, and you get the highest speed the robot may have at a given distance. Take off what the person walks and the margin: the room that is left is for the robot, which covers v_r × (T_r + T_s / 2) of it. Divide the room by T_r + T_s / 2, and you have the speed. For the robot of the lesson, the room is gone closer than 1 m, and the robot has to stand still; from 1.3 m on, it may move at its top speed of 1 m/s; in between, its speed goes up with the distance. A real cobot does this many times a second, with the distance its sensor measures.
        """),
        mo.Html(C.speed_html(L.lang)),
        mo.md(r"""
        **Touching softly.** With power and force limiting, the robot may touch a person, but never too hard. ISO/TS 15066 gives limits for each region of the body, in newtons of force and in newtons per square centimeter of pressure. A clamp, where the body part cannot move away, as a hand caught against the table, may be at most 140 N on the hand, 65 N on the face and 220 N on the thigh. A short bump, where the body part can move away, may be twice as hard, except on the skull, the forehead and the face, where it may not be harder than a clamp. The pressure limits are built on a study at the University of Mainz from 2011 to 2014, where researchers pressed a small tip on 29 spots of the body of 100 healthy volunteers until it began to hurt. From a force limit and how much the body part gives way, you can work out how fast a robot may move: an arm with an effective mass of 10 kg may bump a hand at up to about 1.4 m/s.
        """),
        mo.Html(C.limits_html(L.lang)),
        mo.md(r"""
        **What it means.** Neither way makes a robot safe by itself. A cobot that carries a knife, or a sharp sheet of metal, can hurt someone even at a low force. The new edition of ISO 10218, of February 2025, speaks of collaborative applications rather than collaborative robots: whether working together is safe depends on the robot, the tool, the part and the task together. Before a cobot goes to work, someone checks the whole task, measures the stopping times, and sets the speeds and distances.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **speed and separation monitoring** | the robot watches how far away a person is, and slows down or stops in time | `allowed_speed` |
        | **protective separation distance** | the smallest distance at which a robot can still stop before a person reaches it: what the person walks, what the robot drives on and brakes, and a margin | `separation` |
        | **power and force limiting** | the robot may touch a person, but stays below set limits of force and pressure for each region of the body | `LIMITS` |
        | T_r, T_s | the reaction time and the stopping time of the robot, in seconds | `t_react`, `t_stop` |
        """),
        L.watch_out("The numbers in this lesson are examples. A real robot cell uses the stopping times measured on that robot, with that tool and that load, the margins of the sensor it has, and the limits of the standard in force, and someone checks the whole cell before people work in it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out how close a cobot may get to a person:

    1. Find the reaction time T_r of the sensor and the robot, and the stopping time T_s of the robot.
    2. Work out what the person walks meanwhile: 1.6 m/s × (T_r + T_s).
    3. Add what the robot covers: its speed × T_r before it brakes, and its speed × T_s / 2 while it brakes.
    4. Add the margin for the sensor: the sum is the protective separation distance.
    5. If the robot may touch the person, keep the force below the limit for that region of the body: a short bump may be twice a clamp, except on the head.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, for three robots. `_robots` holds the reaction time and the stopping time of each robot, in seconds, and the `for` line takes each pair apart into `_react` and `_stop`. `_walk` is how far a person walks at 1.6 m/s until the robot stands still. It prints both times and the distance, rounded to two decimals. Run the cell.
    """)
    return


@app.cell
def example_walk():
    _robots = [(0.1, 0.3), (0.1, 0.4), (0.2, 0.5)]    # reaction and stopping time in s
    for _react, _stop in _robots:
        _walk = 1.6 * (_react + _stop)    # meters the person walks meanwhile
        print(_react, _stop, round(_walk, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A robot that notices a person in 0.1 s and stops in 0.3 s lets the person come 0.64 m closer; with 0.4 s of braking, 0.8 m. The slowest robot, with 0.2 s and 0.5 s, needs 1.12 m for the walking alone: every tenth of a second costs 16 cm.

    Below, the slider sets the speed of the robot of the lesson, with a reaction time of 0.1 s and a stopping time of 0.4 s; a person stands 1.2 m away.
    """)
    return


@app.cell(hide_code=True)
def explore_speed_cell():
    explore_speed = L.explore("speed", "Speed of the robot", lambda _v: C.speed_frame(_v, L.lang),
                              start=C.START_SPEED, values=list(C.STOPS), role="",
                              task="Find the highest speed at which the robot can still stop in time for the person 1.2 m away.")
    explore_speed
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Standing still, the robot needs 1 m: 0.8 m for the walking person and 0.2 m of margin. Each 0.1 m/s adds 0.03 m: 0.01 m of driving on and 0.02 m of braking. Up to 0.6 m/s, the robot needs at most 1.18 m and stops in time; at 0.7 m/s, it needs 1.21 m, more than the 1.2 m to the person. Of the speeds on the slider, 0.6 m/s is the highest at which the robot stops in time.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_separation():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The protective separation distance

        `separation(v_robot, t_react, t_stop)` gets the speed of the robot in m/s, its reaction time and its stopping time in seconds, and should give the protective separation distance in meters. `HUMAN` is the walking speed of the person, 1.6 m/s, and `REACH` the margin, 0.2 m. `walk` is how far the person walks until the robot stands still, `drive` how far the robot drives on at full speed before it brakes, and `brake` how far it covers while braking, at half its speed on average. Replace the two `...`: the second time in `walk`, and the time in `drive`. The `return` line adds the four parts. The check calls `separation(1.0, 0.1, 0.4)` and tries six other robots. The picture shows the distance your function gives at five speeds.
        """),
        L.task("Fill in the two `...`, so `separation` gives the protective separation distance of a robot."),
    ])
    return


@app.cell(hide_code=True)
def exercise_separation():
    box_separation = L.code_box("separation", lines=7)
    box_separation
    return (box_separation,)


@app.cell(hide_code=True)
def check_separation(box_separation):
    result_separation = L.check("separation", box_separation.value)
    result_separation
    return (result_separation,)


@app.cell(hide_code=True)
def hints_separation():
    L.hints(
        "separation",
        [
            "Steps 2 and 3 of the recipe. The person keeps walking until the robot stands still. Which two times does that take?",
            "The person walks during the reaction time and the stopping time. The robot drives on at full speed only during the reaction time, and the line of `brake` takes care of the stopping time.",
            "`walk = HUMAN * (t_react + t_stop)`, and `drive = v_robot * ___`",
        ],
        why="`HUMAN * (t_react + t_stop)` is 1.6 × 0.5 = 0.8 m, `v_robot * t_react` is 1 × 0.1 = 0.1 m, and `brake` adds 1 × 0.4 / 2 = 0.2 m: with the margin of 0.2 m, 1.3 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_allowed_speed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The highest speed at a distance

        `allowed_speed(distance, t_react, t_stop)` gets the distance to the person in meters and the two times in seconds, and should give the highest speed, in m/s, at which the robot still stops in time. `room` is the `distance` minus what the person walks, `HUMAN * (t_react + t_stop)`, and minus the margin `REACH`: the room left for the robot. The robot covers its speed times `t_react` before it brakes, and its speed times `t_stop / 2` while braking, so `speed` is `room` divided by the sum of those two times. Replace the two `...`. The `return` line keeps the speed between 0, standing still, and `TOP`, the top speed of the robot, 1 m/s: `max` gives the bigger of two numbers and `min` the smaller. The check calls `allowed_speed(1.15, 0.1, 0.4)` and tries six other distances and times. The picture draws the speed your function gives at each distance from 0.6 to 2 m.
        """),
        L.task("Fill in the two `...`, so `allowed_speed` gives the highest speed at which the robot still stops in time."),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed_speed():
    box_allowed_speed = L.code_box("allowed_speed", lines=6)
    box_allowed_speed
    return (box_allowed_speed,)


@app.cell(hide_code=True)
def check_allowed_speed(box_allowed_speed):
    result_allowed_speed = L.check("allowed_speed", box_allowed_speed.value)
    result_allowed_speed
    return (result_allowed_speed,)


@app.cell(hide_code=True)
def hints_allowed_speed():
    L.hints(
        "allowed_speed",
        [
            "Step 3 of the recipe, turned around. During which time does the robot move at its full speed, and during which time at half of it on average?",
            "The robot covers `speed * t_react` before it brakes and `speed * t_stop / 2` while braking; together they have to fit in `room`.",
            "`speed = room / (t_react + ___)`",
        ],
        why="`room` is 1.15 − 0.8 − 0.2 = 0.15 m, and `t_react + t_stop / 2` is 0.1 + 0.2 = 0.3 s: 0.15 / 0.3 = 0.5 m/s, between 0 and `TOP`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_max_force():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The force limit of a body region

        `max_force(region, bump)` gets a region of the body, such as `"hand"`, and `bump`: `True` for a short bump, where the body part can move away, and `False` for a clamp. It should give the highest force allowed, in newtons. `LIMITS` holds the limit for a clamp on six regions, such as `"face": 65` and `"hand": 140`, and `BUMP` how many times harder a bump may be on each region: 1 on the face and the skull, 2 on the other four. `force` starts as the limit for a clamp: the key goes between the square brackets of `LIMITS[...]`. The `if` line makes `force` bigger for a bump. Replace the two `...`. The check calls `max_force("face", True)` and tries six other regions and contacts. The picture shows the limits your function gives for all six regions.
        """),
        L.task("Fill in the two `...`, so `max_force` gives the highest force allowed on a region of the body."),
    ])
    return


@app.cell(hide_code=True)
def exercise_max_force():
    box_max_force = L.code_box("max_force", lines=6)
    box_max_force
    return (box_max_force,)


@app.cell(hide_code=True)
def check_max_force(box_max_force):
    result_max_force = L.check("max_force", box_max_force.value)
    result_max_force
    return (result_max_force,)


@app.cell(hide_code=True)
def hints_max_force():
    L.hints(
        "max_force",
        [
            "Step 5 of the recipe. `LIMITS` is a dict with the regions as keys. Which name holds the region?",
            "`LIMITS[region]` is the limit for a clamp, and `BUMP[region]` says how many times harder a bump may be on that region.",
            "`force = LIMITS[region]`, and `force = force * ___`",
        ],
        why="`LIMITS[\"face\"]` is 65 and `BUMP[\"face\"]` is 1: a bump on the face may be 65 N, no harder than a clamp. On the hand, a bump may be 140 × 2 = 280 N.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ssm():
    mo.md(r"""
    ### Exercise 4. A person comes close
    """)
    return


@app.cell(hide_code=True)
def choice_ssm_cell():
    choice_ssm = L.choice(
        "ssm",
        question="A person stands 1.15 m from the robot of the lesson, which moves at 1 m/s and needs 1.3 m to stop in time. What should the robot do?",
        options={
            "right": "Slow down until it can stop within 1.15 m",
            "touch": "Keep its speed: nobody has touched it yet",
            "off": "Switch off until someone restarts it by hand",
        },
        correct="right",
        why={
            "right": "With speed and separation monitoring, the robot slows down as the person comes closer: at 1.15 m, 0.5 m/s is slow enough to stop in time, as in exercise 2. Closer than 1 m it stands still, and it goes on by itself when the person walks away.",
            "touch": "Does the robot need room to stop before a touch, or after it?",
            "off": "Does speed and separation monitoring stop the robot for good, or slow it down while the person is close?",
        },
    )
    choice_ssm
    return (choice_ssm,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    On 25 January 1979, Robert Williams, a worker of 25 at a casting plant of Ford in Flat Rock, Michigan, was struck by a robot that fetched parts from a storage rack: the earliest known death caused by a robot. On 4 July 1981, Kenji Urada, a maintenance worker of 37 at a plant of Kawasaki in Akashi, Japan, stepped over a barrier to check a robot that had broken down, and died pinned against a machine. The American safety standard for industrial robots, ANSI/RIA R15.06, appeared in 1986, and the international ISO 10218 in 1992; both mostly kept people away from moving robots, behind fences and gates. Working together entered ISO 10218 in 2006, the edition of 2011 named the four ways, and ISO/TS 15066 added the numbers for speed and force in February 2016. In June 2015, a worker of 22 from an outside firm died at a Volkswagen plant in Baunatal, Germany, inside the cage of a robot the team was setting up. Since 5 February 2025, the new edition of ISO 10218 holds most of ISO/TS 15066 itself.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robot of [Distance, gaze and looks: robots among people](/course/open/rob-among-people?lang=en) keeps a polite distance; next to a person at work, the distance also has to be safe, and it grows with the speed of the robot. The cobots of [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en) work without a fence because they keep that distance, or touch softly enough. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Who is driving? Levels of driving automation*, you sort cars that drive themselves by how much they do on their own.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_ssm, result_allowed_speed, result_max_force, result_separation):
    L.wrap_up(result_separation, result_allowed_speed, result_max_force, choice_ssm)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
