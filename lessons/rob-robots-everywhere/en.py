# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robots-everywhere. Route: course/route/lessen/robotica.yaml. Checks, the room, the two robots, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robots-everywhere", "en")
    C = L.checks   # the room, the robot in lanes and the bouncing robot, BOUNCE and SHARES, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en) and [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slowest():
    quick_slowest = L.choice(
        "quick-slowest",
        question="A line has three robot cells with cycle times of 30, 45 and 40 s. How many parts does it make in an hour?",
        options={
            "right": "80",
            "fastest": "120: 3600 / 30, the fastest cell",
            "sum": "31: 3600 / 115, the three added up",
        },
        correct="right",
        why={
            "right": "The slowest cell, 45 s, decides: 3600 / 45 = 80. In this lesson, robots leave the factory, and the question becomes how much work a robot gets done in a home or a field.",
            "fastest": "Does the fastest cell decide, or does it wait for the others? See [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en).",
            "sum": "Every cell works at the same time on a part of its own: does a part come out only once every 115 s? See [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en).",
        },
    )
    quick_slowest
    return (quick_slowest,)


@app.cell(hide_code=True)
def quick_check_wheels():
    quick_wheels = L.choice(
        "quick-wheels",
        question="A robot with two driven wheels turns both at 0.2 m/s, the same way. What does it do?",
        options={
            "right": "Drives straight at 0.2 m/s",
            "spot": "Turns on the spot, since both wheels turn",
            "sum": "Drives straight at 0.4 m/s, the two added up",
        },
        correct="right",
        why={
            "right": "Its speed is the average of the two wheels, 0.2 m/s, and it turns as fast as their difference: 0. In this lesson, a robot vacuum drives straight like this until it bumps into a wall.",
            "spot": "To turn on the spot, the wheels turn opposite ways: what does their difference say here? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "sum": "Is the speed of the robot the sum of its two wheels, or their average? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_wheels
    return (quick_wheels,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Robots also work outside factories and warehouses. In 2025, companies bought almost 250,000 robots for professional work outside the factory, almost half of them to move goods, and people bought almost 34.2 million robots for their homes, most of them robot vacuums. Surgeons did about 3.1 million operations with a robot that year. In this lesson, you look at robots in hospitals, on farms and in homes, see why a field or a home is harder for a robot than a factory, and compare two robot vacuums: one that drives in lanes and one that bounces at random.

    **An everyday example.** When you mow a lawn, you push the mower in straight lanes, back and forth, each lane next to the last. Nobody mows by walking about at random: you would mow some strips three times and miss others. A robot vacuum that bounces at random does just that, and still gets the floor clean in the end; it only needs more time.
    """)
    return


@app.cell(hide_code=True)
def predict_bounce():
    guess_bounce = L.guess(
        "bounce",
        question="A room has 80 cells. A robot in lanes covers all 80 in 80 steps. A robot that bounces at random also drives 80 steps. What share of the floor has it covered?",
        options={
            "right": "About two thirds",
            "all": "All of it, since it drove just as far as the robot in lanes",
            "tenth": "About a tenth",
        },
        reveal="**About two thirds.** In the simulation of this lesson, the bouncing robot has covered 52 of the 80 cells after 80 steps, 65%: it drives over some cells two or three times and misses others. It needs 165 steps for 90%, and 377 for the last cell.",
    )
    guess_bounce
    return (guess_bounce,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Robots in hospitals.** A **surgical robot** holds the instruments in an operation, while a surgeon steers it from a console a few meters away. It copies the movements of the surgeon's hands, made smaller: at a scale of 3:1, 3 cm of hand moves the instrument 1 cm, through small cuts in the skin. It also filters out the fast tremor every hand has. The robot decides nothing on its own; the surgeon does. At the end of 2025, hospitals had 11,106 da Vinci robots of Intuitive Surgical, and surgeons did about 3.1 million operations with them that year. In research, robots now do a part of an operation themselves: in 2025, a robot called SRT-H did the clipping and cutting part of a gallbladder removal on its own, on eight gallbladders of pigs outside the body. Other robots in hospitals drive carts with medicine, meals and laundry through the corridors.
        """),
        mo.Html(C.surgery_html(L.lang)),
        mo.md(r"""
        **Robots on the land.** A **field robot** works outdoors or in a barn: in mud, rain and changing sunlight, among plants where no two look the same. Milking robots are the ones that made it: the first went to Dutch farms in 1992, and in 2022 almost 5,000 of the more than 15,000 Dutch dairy farms milked with robots. The cow walks into the robot when it wants, about 2.5 to 3 times a day. Picking fruit is much harder. In 2018, the robot SWEEPER picked sweet peppers in a Dutch greenhouse: 61% of the peppers when the plants were grown to suit the robot, at 24 s a pepper, and 18% in the crop as growers usually grow it.

        **Robots in homes and elsewhere.** A **service robot** is a robot that does useful work for people or for equipment, at home or at work: it cleans, carries, guides or inspects. In 2018, the four-legged robot ANYmal made inspection rounds on an offshore platform of TenneT in the North Sea. The robot vacuum is the service robot in most homes. The first ones, such as the Trilobite of 2001 and the Roomba of 2002, drove in a straight line until they bumped into something, and then turned to a new, random heading. Since the Roomba 980 of 2015, the better ones map the room with a camera and drive in lanes.

        **Covering a floor.** Split the floor into cells as wide as the robot, and write down the cell it is in after each step. The share covered is the number of different cells it has been in, divided by all the cells of the room. In lanes, every step lands on a new cell, until the floor is done. Bouncing at random, more and more steps land on cells it has already cleaned: the share rises fast at first, then slower and slower.
        """),
        mo.Html(C.rooms_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **surgical robot** | a robot that holds the instruments in an operation while a surgeon steers it from a console; it makes the hand movements smaller and filters out the tremor | — |
        | **field robot** | a robot that works outdoors or in a barn, in places not built for robots, such as fields, greenhouses and farms | — |
        | **service robot** | a robot that does useful work for people or equipment, at home or at work: it cleans, carries, guides or inspects | `lanes` |
        """),
        L.watch_out("Lanes need a robot that knows where it is. A robot without a map drifts off its lanes after a few rows; bouncing at random needs only a bumper, and still covers the whole floor in the end."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare how robots cover a floor:

    1. Split the floor into cells as wide as the robot: here 10 by 8 cells, each 30 cm.
    2. Write down the path of the robot: the cell `(x, y)` it is in after each step, with `(0, 0)` the corner where it starts.
    3. Keep a set of the cells it has driven over: a set holds every cell once.
    4. After each step, divide the size of the set by the number of cells of the room: that is the share covered.
    5. Look for the first step at which the share reaches a goal, such as 90%.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 4 of the recipe, at the end of a short drive. A room of 4 by 3 cells, `_width` and `_depth`, and 12 steps of each robot: `_lanes` drives row by row, and `_bounce` bounces at random. `set(_path)` keeps every cell of a path once, so `len(_cells)` counts the cells the robot covered, and dividing by `_width * _depth` gives the share. It prints, for each robot, its steps, the cells it covered and the share. Run the cell.
    """)
    return


@app.cell
def example_rooms():
    _width, _depth = 4, 3                    # the room: 4 by 3 cells
    _lanes = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1),
              (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (3, 2)]
    _bounce = [(0, 0), (1, 1), (2, 2), (3, 1), (2, 0), (1, 1),
               (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (2, 1)]
    for _name, _path in [("lanes", _lanes), ("bounce", _bounce)]:
        _cells = set(_path)                  # every cell once
        print(_name, len(_path), len(_cells), round(len(_cells) / (_width * _depth), 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In 12 steps, the robot in lanes covers all 12 cells; the bouncing robot drove over three cells twice and covers 9, 75%. In a bigger room the gap grows.

    Below, the slider sets how many steps both robots have driven in the room of 10 by 8 cells, up to 400.
    """)
    return


@app.cell(hide_code=True)
def explore_steps_cell():
    explore_steps = L.explore("steps", "Steps driven", lambda _v: C.steps_frame(_v, L.lang),
                              start=C.START_STEPS, values=list(C.STOPS), role="",
                              task="Find the first stop at which the bouncing robot has covered 90% of the floor.")
    explore_steps
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 170 steps, the bouncing robot has passed 90%: after 165 steps exactly, as exercise 3 finds, more than twice the 80 steps the robot in lanes needs for the whole floor. The last cell takes it until step 377. A robot vacuum with a map cleans a room in less time and on one charge of its battery; a cheaper robot without a map just drives longer.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_lanes():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Back and forth

        `lanes(width, depth)` gets the size of a room in cells and gives the path of a robot that drives in lanes: the cells `(x, y)` it is in, one after each step, starting in the corner `(0, 0)`. Row 0 goes from left to right; at the wall the robot moves one cell up and drives row 1 from right to left, and so on. `path` starts empty, the first `for` line goes through the rows `y` in `range(depth)`, and `xs` holds `list(range(width))`: the `x` of every cell of a row, from left to right. `y % 2` is the remainder of `y` divided by 2, so `y % 2 == 1` is true on every second row. Replace the two `...`: the row turned around, and the cell that `path.append` adds. The check calls `lanes(10, 8)`. It tries six other rooms. The picture draws your path in the room.
        """),
        L.task("Fill in the two `...`, so `lanes` gives the path of a robot that drives back and forth."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lanes():
    box_lanes = L.code_box("lanes", lines=10)
    box_lanes
    return (box_lanes,)


@app.cell(hide_code=True)
def check_lanes(box_lanes):
    result_lanes = L.check("lanes", box_lanes.value)
    result_lanes
    return (result_lanes,)


@app.cell(hide_code=True)
def hints_lanes():
    L.hints(
        "lanes",
        [
            "Steps 1 and 2 of the recipe. Which way does row 1 go, and how do you get the numbers of `xs` in the other order?",
            "A slice with a step of −1, `xs[::-1]`, gives the list the other way round. A cell is a tuple of two numbers, `x` first.",
            "`xs = xs[::-1]`, and `path.append(___)`",
        ],
        why="`xs[::-1]` turns every second row around, so the robot drives back along it, and `(x, y)` is the cell it is in: 80 cells in 80 steps, each once.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The share covered

        `covered(path, width, depth)` gets a path, the cell `(x, y)` of a robot after each step, and the size of the room. It should give the share of the room covered after each step, as a list: one share for each step, from 0 to 1. `seen` starts as an empty set, `set()`: `seen.add(...)` puts a cell in the set, and a set holds every cell once, however often you add it. `shares` starts empty, and the `for` line goes through every `cell` of the path. `len(seen)` counts the cells in the set. Replace the two `...`: the cell that `seen.add` keeps, and the share that `shares.append` adds. The check calls `covered(BOUNCE, 10, 8)`: the first 240 steps of the bouncing robot. It tries five other paths and rooms. The picture draws your shares over the steps, next to the right ones.
        """),
        L.task("Fill in the two `...`, so `covered` gives the share of the room covered after each step."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=8)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "Steps 3 and 4 of the recipe. Which cell has the robot just driven over, and how many cells does the room have?",
            "`seen.add(cell)` keeps the cell, once. The room has `width * depth` cells; put that in parentheses, so Python divides by all of it.",
            "`seen.add(cell)`, and `shares.append(len(seen) / ___)`",
        ],
        why="`seen.add(cell)` remembers each cell once, and `len(seen) / (width * depth)` is the share of the room covered: 65% after 80 steps, 90% after 165 and 95% after 240.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps_to():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Steps to a goal

        `steps_to(shares, goal)` gets the share covered after each step and a goal, such as 0.9 for 90%. It should give after how many steps the share first reaches the goal, and `None` when it never does. The `for` line goes through the places `i` in `range(len(shares))`, and `shares[i]` is the share after step `i + 1`, since place 0 holds the share after the first step. The `return` inside the `if` stops the function at the first share that reaches the goal; `return None` comes only when none does. Replace the two `...`. The check calls `steps_to(SHARES, 0.9)`: the shares of the bouncing robot after each of its 240 steps. It tries six other lists and goals. The picture marks your steps on the line of `SHARES`.
        """),
        L.task("Fill in the two `...`, so `steps_to` gives the steps until the share first reaches the goal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps_to():
    box_steps_to = L.code_box("steps_to", lines=6)
    box_steps_to
    return (box_steps_to,)


@app.cell(hide_code=True)
def check_steps_to(box_steps_to):
    result_steps_to = L.check("steps_to", box_steps_to.value)
    result_steps_to
    return (result_steps_to,)


@app.cell(hide_code=True)
def hints_steps_to():
    L.hints(
        "steps_to",
        [
            "Step 5 of the recipe. Is the goal reached only when the share is more than the goal, or as soon as it equals the goal? And how many steps is place `i`?",
            "`shares[i] >= goal` holds from the first step at which the share reaches the goal. Place 0 is the first step, so place `i` is step `i + 1`.",
            "`if shares[i] >= goal:`, and `return ___`",
        ],
        why="`shares[i] >= goal` is true for the first time at place 164, where the share is exactly 0.9, and `i + 1` turns the place into steps: 165.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_field():
    mo.md(r"""
    ### Exercise 4. Fruit and cows
    """)
    return


@app.cell(hide_code=True)
def choice_field_cell():
    choice_field = L.choice(
        "field",
        question="Milking robots work on thousands of farms, while robots that pick peppers are still being tested. Why is picking fruit so much harder for a robot?",
        options={
            "right": "Every pepper hangs in another place, often behind leaves",
            "heavy": "Peppers weigh more than the arm of a robot can lift, so it drops most of them",
            "dark": "A greenhouse is too dark for a camera",
        },
        correct="right",
        why={
            "right": "A milking robot works in one stall, and the cow walks in on its own, each time to the same spot. A pepper robot has to find each pepper among leaves and stems, and every plant grows differently: in the crop as growers usually grow it, SWEEPER picked 18%.",
            "heavy": "A pepper weighs less than a bag of sugar: is its weight the problem, or finding it?",
            "dark": "A greenhouse is built to let in as much light as it can: is too little light the problem, or what the camera has to find?",
        },
    )
    choice_field
    return (choice_field,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1984, Joseph Engelberger, who had brought the Unimate to the factory, set up Transitions Research Corporation, and in 1988 it sold its first HelpMate, a robot that carried meals and medicine through the corridors, to Danbury Hospital. The first milking robots went to Dutch farms in 1992, and Lely brought its Astronaut milking robot to the market in 1995. In July 2000, the American FDA allowed the da Vinci of Intuitive Surgical in operations through small cuts, such as removing a gallbladder. Electrolux sold its Trilobite robot vacuum in 2001, and iRobot its Roomba in September 2002; iRobot has sold more than 50 million robots. In 2015, the Roomba 980 mapped the room with a camera and cleaned in parallel lines. In 2018, TenneT tried the four-legged robot ANYmal on an offshore platform in the North Sea. In 2022, the STAR robot of Axel Krieger's team at Johns Hopkins University sewed two ends of intestine together inside four living pigs; in 2025, their SRT-H did the clipping and cutting part of a gallbladder removal on its own. The ISO standard 8373 of 2021 calls a service robot a robot in personal or professional use that does useful tasks for people or equipment. The International Federation of Robotics counts them: in 2025, almost 250,000 robots were sold for professional work, 47% of them to move goods, besides 8,400 surgical robots, and almost 34.2 million robots for homes.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robots of [Robots in factories and warehouses](/course/open/rob-robots-at-work?lang=en) work where everything has its place; outside the factory, the place itself is the hard part. The bouncing robot drives straight and turns as in [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en): one cell a step along its heading. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Humanoid robots: the machines and the reality*, you look at robots with a human shape, and at what they can and cannot do yet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_field, result_covered, result_lanes, result_steps_to):
    L.wrap_up(result_lanes, result_covered, result_steps_to, choice_field)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
