# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robots-at-work. Route: course/route/lessen/robotica.yaml. Checks, the robots, the line, the warehouse, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robots-at-work", "en")
    C = L.checks   # the robots ROBOTS and the job JOB, the line LINE, the warehouse and ORDER, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cycle():
    quick_cycle = L.choice(
        "quick-cycle",
        question="One cycle of a pick-and-place robot takes 4 s. How many parts does the robot place in an hour?",
        options={
            "right": "900",
            "minute": "15",
            "times": "240: 4 s for each of the 60 minutes",
        },
        correct="right",
        why={
            "right": "An hour has 3600 s, and every 4 s a part is done: 3600 / 4 = 900. In this lesson, a line of such cells makes as many parts as its slowest cell lets through.",
            "minute": "15 is 60 / 4, the parts in one minute: how many seconds does an hour have? See [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en).",
            "times": "Does a longer cycle give more parts an hour, or fewer? See [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en).",
        },
    )
    quick_cycle
    return (quick_cycle,)


@app.cell(hide_code=True)
def quick_check_gantry():
    quick_gantry = L.choice(
        "quick-gantry",
        question="A gantry robot has three prismatic joints at right angles, along x, y and z. What do its three joint values give?",
        options={
            "right": "The position of the gripper itself",
            "angles": "Three angles, from which the position still has to be worked out",
            "height": "Only the height of the gripper",
        },
        correct="right",
        why={
            "right": "Each joint slides along one axis, so the three joint values are the place of the gripper. In this lesson, the gantry robot is one of four kinds of robot in a factory.",
            "angles": "Do prismatic joints turn, or slide? See [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en).",
            "height": "Which of the three joints moves along z, and what do the other two do? See [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en).",
        },
    )
    quick_gantry
    return (quick_gantry,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most robots at work today do not walk or talk. They are arms that weld, paint and assemble in factories, and robots that carry shelves and boxes in warehouses. In 2025, factories around the world installed 603,000 new industrial robots, and more than 5 million were at work. In June 2025, Amazon put its millionth robot to work. In this lesson, you look at the kinds of robots in a factory and pick one for a job, work out how many parts a line of robot cells makes, and see why warehouses let the shelves come to the people.

    **An everyday example.** In a self-service restaurant, you walk past the counters with a tray to get your food. In a sushi restaurant with a conveyor belt, you stay in your seat and the dishes come past you. The kitchen is the same; what changes is who moves. Warehouses made the same change: the shelves now come to the person who picks.
    """)
    return


@app.cell(hide_code=True)
def predict_walking():
    guess_walking = L.guess(
        "walking",
        question="In a warehouse without robots, a picker walks from shelf to shelf with a cart to collect the items of each order. What share of the working time goes to walking?",
        options={
            "right": "About half",
            "tenth": "About a tenth",
            "none": "Almost none: most of the time goes to taking items off the shelves",
        },
        reveal="**About half.** A review of the research on order picking from 2007 puts walking at about 50% of a picker's time; searching for the right spot, taking the items and the paperwork share the rest. Walking adds nothing to an order, so warehouses cut it first: with shorter walks, or with robots that bring the shelves.",
    )
    guess_walking
    return (guess_walking,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Robots in factories.** An **industrial robot** is a robot that welds, paints, assembles or moves parts in a factory: the same cycle thousands of times a day, fast and precisely. Most stand behind a fence, so nobody gets in the way. Four kinds are common. An arm with six revolute joints, like a human arm, reaches around things and holds its tool at any angle: arms like this weld car bodies, about 5,000 spot welds each. A **SCARA robot** has two revolute joints that turn in a flat, horizontal plane, and a prismatic joint that moves up and down: it gives a little to the side and stays stiff from above, so it pushes small parts into place fast, as in electronics. A gantry robot, as in [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en), moves along x, y and z over a large area and carries heavy loads. A delta robot hangs three light arms above a conveyor belt and picks small, light items very fast, such as chocolates.
        """),
        mo.Html(C.kinds_html(L.lang)),
        mo.md(r"""
        **Robots next to people.** A **cobot**, short for collaborative robot, is an industrial robot built to work next to people without a fence. It moves more slowly, limits its force, and stops when it touches something, so a person can work at the same table. It lifts less than an arm behind a fence, takes much less floor, and is easy to move to a new job. In 2025, cobots were 11% of the new industrial robots. To pick a robot for a job, you look at how far it has to reach, how heavy the parts are, and how much floor there is.

        **A line of cells.** A robot cell does one job on each part, in a fixed cycle time. The cells stand in a line, and every cell works at the same time on a part of its own. A part comes out at the end as often as the slowest cell lets it: with cells of 45, 60, 50 and 40 s, one part every 60 s.

        **Robots in warehouses.** In a warehouse without robots, a picker walks to the shelves with a cart. An **autonomous mobile robot**, an AMR, drives through a building on its own: it has a map, sees people and obstacles with sensors such as a lidar, and plans its own way around them. The older AGV, an automated guided vehicle, follows a fixed track of tape or wire in the floor, and stops when something blocks it. Kiva Systems, which Amazon bought in 2012, built robots that drive under a shelf, lift it, and bring it to a picker at a station: the goods come to the person.
        """),
        mo.Html(C.warehouse_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **industrial robot** | a robot in a factory that welds, paints, assembles or moves parts in a fixed cycle, usually behind a fence | `ROBOTS` |
        | **SCARA robot** | an arm with two revolute joints that turn in a flat plane and a prismatic joint that moves up and down; fast at putting parts in from above | `"scara"` |
        | **cobot** | a collaborative robot: an industrial robot built to work next to people without a fence; it moves more slowly and stops when it touches something | `"cobot"` |
        | **autonomous mobile robot** (AMR) | a robot that drives through a building on its own: it has a map, sees obstacles with its sensors and plans its own way around them | — |
        """),
        L.watch_out("A faster robot speeds up only the cell it works in. If another cell is slower, the line makes no more parts than before: find the slowest step first."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out what robots can do in a factory or a warehouse:

    1. Write down what the job needs: how far to reach, how heavy the parts are, and how much floor there is.
    2. Keep the kinds of robot that meet all three.
    3. Work out the cycle time of each cell, as in pick-and-place.
    4. A line makes 3600 divided by its longest cycle time parts an hour.
    5. In a warehouse, count the meters a picker walks, and how many robots it takes to keep a picker at a station busy.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 5 of the recipe, at a station. Robots bring shelves to a picker who stays in one place. One robot needs `_trip`, 120 s, to fetch a shelf and bring it back, and the picker needs `_pick`, 6 s, to take one item off a shelf. The robots bring `_robots * 3600 / _trip` shelves an hour, and the picker can take `3600 / _pick` items an hour: the slower of the two decides, so the cell takes the `min`. It prints, for 1, 10, 20 and 30 robots, the shelves an hour the robots bring and the items the picker takes. Run the cell.
    """)
    return


@app.cell
def example_station():
    _trip = 120                    # s for one robot to fetch a shelf and bring it back
    _pick = 6                      # s for the picker to take one item
    _picker = 3600 / _pick         # items an hour when the picker never waits
    for _robots in [1, 10, 20, 30]:
        _shelves = _robots * 3600 / _trip    # shelves an hour the robots bring
        print(_robots, round(_shelves), round(min(_shelves, _picker)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Up to 20 robots, every robot adds 30 items an hour. From 20 robots on, the picker is the slowest part, 600 items an hour, and more robots only wait their turn: 20 robots is a trip of 120 s divided by 6 s an item. Kiva aimed at a shelf every 6 s for each picker, in 2008.

    Below, the slider sets how long one trip takes, from 60 to 240 s, with 20 robots. In a bigger warehouse, the shelves stand further from the station.
    """)
    return


@app.cell(hide_code=True)
def explore_trip_cell():
    explore_trip = L.explore("trip", "Seconds a trip", lambda _v: C.trip_frame(_v, L.lang),
                             start=C.START_TRIP, values=list(C.TRIPS), role="",
                             task="Find the longest trip for which 20 robots still keep the picker busy.")
    explore_trip
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to a trip of 120 s, 20 robots keep the picker busy; at 240 s, the picker waits half the time. A bigger warehouse needs more robots for each station, and its software decides which robot fetches which shelf. Amazon said in 2025 that a model trained on its own fleet made the trips of its robots 10% shorter.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fits():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A robot for the job

        `fits(robots, job)` gets `robots`, a list with one dict for each robot, and `job`, a dict with what the job needs. Each robot has a `"name"`, a `"reach"` in m, a `"payload"` in kg, and a `"floor"`: the m² its cell takes, fence included. `job` has the reach and the payload it needs, and the floor there is. The function should give the names of the robots that meet all three: at least the reach, at least the payload, and at most the floor. `names` starts empty, the `for` line goes through every `robot`, and the first `if` already checks the reach; `names.append` adds a name at the end. Replace the two `...`, each with a comparison. The check calls `fits(ROBOTS, JOB)`: one robot of each kind, `"arm"`, `"scara"`, `"delta"`, `"gantry"` and `"cobot"`, and a job that puts parts of 5 kg into boxes at a table, with a reach of 0.6 m and 4 m² of floor. It tries five other jobs and lists of robots. The picture puts your list next to the numbers of each robot.
        """),
        L.task("Fill in the two `...`, so `fits` gives the names of the robots that meet the job."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fits():
    box_fits = L.code_box("fits", lines=9)
    box_fits
    return (box_fits,)


@app.cell(hide_code=True)
def check_fits(box_fits):
    result_fits = L.check("fits", box_fits.value)
    result_fits
    return (result_fits,)


@app.cell(hide_code=True)
def hints_fits():
    L.hints(
        "fits",
        [
            "Steps 1 and 2 of the recipe. The first `if` shows how the reach is checked: what is the same for the payload, and what goes the other way for the floor?",
            "A robot has to lift at least the payload of the job: `>=`. Its cell may take at most the floor of the job: `<=`.",
            "`if robot[\"payload\"] >= job[\"payload\"]:`, and `if robot[\"floor\"] ___ job[\"floor\"]:`",
        ],
        why="`robot[\"payload\"] >= job[\"payload\"]` keeps the robots that can lift the parts, and `robot[\"floor\"] <= job[\"floor\"]` the robots whose cell fits on the floor: the SCARA robot and the cobot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_per_hour():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The slowest cell

        `per_hour(cycles)` gets `cycles`, the cycle time of each cell of a line, in seconds. It should give how many parts the line makes in an hour. Every cell works at the same time on a part of its own, so a part comes out at the end as often as the slowest cell lets it. `slowest` should hold the cycle time of that cell. Replace the two `...`. The check calls `per_hour(LINE)`: four cells of 45, 60, 50 and 40 s. It tries six other lines. The picture draws the cells of `LINE`, and the time between two parts that your answer means.
        """),
        L.task("Fill in the two `...`, so `per_hour` gives the parts the line makes in an hour."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_hour():
    box_per_hour = L.code_box("per_hour", lines=4)
    box_per_hour
    return (box_per_hour,)


@app.cell(hide_code=True)
def check_per_hour(box_per_hour):
    result_per_hour = L.check("per_hour", box_per_hour.value)
    result_per_hour
    return (result_per_hour,)


@app.cell(hide_code=True)
def hints_per_hour():
    L.hints(
        "per_hour",
        [
            "Step 4 of the recipe. Which cell holds the others up: the fastest, or the slowest?",
            "The slowest cell has the longest cycle time, `max(cycles)`. An hour has 3600 seconds.",
            "`slowest = max(cycles)`, and `return ___ / slowest`",
        ],
        why="`max(cycles)` is the cycle time of the slowest cell, 60 s, and `3600 / slowest` counts how many of those fit in an hour: 60 parts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_walked():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The walk of a picker

        `walked(picks)` gets `picks`, the shelves of one order, each as `(x, depth)` in meters: `x` is the aisle, measured along the front from the station, and `depth` is how far into the aisle the shelf stands. There is one shelf in each aisle. The function should give how many meters the picker walks: along the front from the station to the farthest aisle and back, and into each aisle to the shelf and back out. The order of the list does not count, as the picker passes the aisles in order. `far = max(far, x)` keeps the farthest aisle so far, and `meters` adds up the walks into the aisles. Replace the two `...`. The check calls `walked(ORDER)`: four shelves, at 17, 5, 26 and 11 m along the front and 12, 9, 6 and 4 m deep. It tries six other orders. The picture draws the walk through the warehouse, and its length next to yours.
        """),
        L.task("Fill in the two `...`, so `walked` gives the meters the picker walks for one order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_walked():
    box_walked = L.code_box("walked", lines=8)
    box_walked
    return (box_walked,)


@app.cell(hide_code=True)
def check_walked(box_walked):
    result_walked = L.check("walked", box_walked.value)
    result_walked
    return (result_walked,)


@app.cell(hide_code=True)
def hints_walked():
    L.hints(
        "walked",
        [
            "Step 5 of the recipe. How many times does the picker walk the `depth` of an aisle, and how many times the front up to `far`?",
            "Into the aisle and back out is `2 * depth`, inside the loop. The front, to the farthest aisle and back, comes once, after the loop.",
            "`meters = meters + 2 * depth`, and `return meters + ___`",
        ],
        why="`2 * depth` adds the way into each aisle and out, and `2 * far` the way along the front to the aisle at 26 m and back: 62 + 52 = 114 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_amr():
    mo.md(r"""
    ### Exercise 4. Robots that find their own way
    """)
    return


@app.cell(hide_code=True)
def choice_amr_cell():
    choice_amr = L.choice(
        "amr",
        question="A warehouse moves its shelves to new places every few weeks, and people walk across its floor all day. Which robots fit best to carry boxes there?",
        options={
            "right": "AMRs, which plan their own way on a map",
            "agv": "AGVs on magnetic tape, which never leave their track",
            "belt": "A conveyor belt along the aisles, which needs no driver at all",
        },
        correct="right",
        why={
            "right": "An AMR has a map and sensors, and plans its own way: after the shelves move, it gets a new map, and it drives around a person who stands in its way. An AGV needs its tape laid again after every move, and waits at an obstacle until it is gone.",
            "agv": "The tape stays where it is when the shelves move: what has to happen after every move, and what does an AGV do when a person stands on its track?",
            "belt": "A belt stands in one place: what happens to it when the shelves move every few weeks?",
        },
    )
    choice_amr
    return (choice_amr,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Factory robots started with the Unimate, which went to work at a General Motors plant in New Jersey in 1961, and AGVs with the Guide-O-Matic of Barrett Electronics in 1954, a tow truck that followed a wire. In 1978, a team led by Hiroshi Makino at the University of Yamanashi built a SCARA robot, and from 1981, companies sold their own versions for putting together electronics; today, a SCARA robot moves 300 mm and back in less than half a second. In 1996, J. Edward Colgate and Michael Peshkin at Northwestern University built robots that guide a load together with a worker, and the word cobot came from Brent Gillespie, in their team; in December 2008, Universal Robots sold its UR5, a robot arm made to work without a fence, to a Danish company. In warehouses, Mick Mountz started Kiva Systems in 2003 with Peter Wurman and Raffaello D'Andrea, to bring the shelves to the picker. Amazon bought Kiva in March 2012 for 775 million dollars, renamed it Amazon Robotics in 2015, and in June 2025 sent its millionth robot to a warehouse in Japan. The International Federation of Robotics counts the robots in factories every year: in 2025, 603,000 new ones were installed, 59% of them in China, and South Korea had 1,066 robots for every 10,000 people working in factories, against a world average of 152.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The cycle time of a cell is the cycle time of [Pick it up, put it down: pick-and-place](/course/open/rob-pick-and-place?lang=en), and the gantry robot and the delta robot of that lesson are two of the four kinds here. A line runs at the pace of its slowest cell, and a station at the pace of its slowest part: the picker, or the robots. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Robots in hospitals, fields and homes*, you look at robots outside factories and warehouses, from robots that help a surgeon to robots that vacuum a room.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_amr, result_fits, result_per_hour, result_walked):
    L.wrap_up(result_fits, result_per_hour, result_walked, choice_amr)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
