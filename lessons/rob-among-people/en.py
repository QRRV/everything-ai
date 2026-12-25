# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-among-people. Route: course/route/lessen/robotica.yaml. Checks, the zones of Hall, the scene of the exercises, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-among-people", "en")
    C = L.checks   # ZONES, the robot and the person of the exercises, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en) and [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_heading():
    quick_heading = L.choice(
        "quick-heading",
        question="A robot stands at the origin with a heading of π / 2. Which way does it face?",
        options={
            "right": "Up, along the y-axis",
            "x-axis": "To the right, along the x-axis",
            "degrees": "Almost to the right: π / 2 is only 1.57 degrees",
        },
        correct="right",
        why={
            "right": "A heading is an angle from the x-axis, counterclockwise, in radians: 0 is to the right and π / 2, a quarter turn, is up. In this lesson, you work out the heading at which a robot faces a person.",
            "x-axis": "Which heading faces along the x-axis: 0, or a quarter turn of π / 2? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
            "degrees": "Is a heading in degrees or in radians, and how many degrees is π / 2 radians? See [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en).",
        },
    )
    quick_heading
    return (quick_heading,)


@app.cell(hide_code=True)
def quick_check_proof():
    quick_proof = L.choice(
        "quick-proof",
        question="Which number shows best that a humanoid robot can work a full shift?",
        options={
            "right": "Hours measured at a customer, with a date",
            "video": "A video of the robot doing a task at a trade show",
            "claim": "The hours the maker states for one battery",
        },
        correct="right",
        why={
            "right": "Hours of real work at a customer, with a date, show what the robot did. A humanoid robot has the shape of a person; in this lesson, you see what people expect of a robot that works among them: the distance it keeps, where it looks, and how human it looks.",
            "video": "Does a video of one task show how many hours the robot works, day after day? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
            "claim": "Who states that number, and was it measured in a real shift? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
        },
    )
    quick_proof
    return (quick_proof,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot that works among people has to do more than reach its goal. It passes people in a hallway, waits beside a bed in a hospital, stops to ask someone something. People keep distances to each other without thinking about it, read where another person looks, and expect the same of a robot. A delivery robot that drives up to 30 cm from your feet and stops there feels rude, or scary, even when it never touches you. In this lesson, you find the zone of a distance, compute the heading at which a robot faces a person, and work out where a robot should stop: at a polite distance, facing the person.

    **An everyday example.** At an ATM, the next person in line waits a few steps back, not right behind your shoulder. Nobody wrote that rule down, and everybody notices when someone breaks it. A robot does not notice anything by itself: the distance to keep has to be in its code.
    """)
    return


@app.cell(hide_code=True)
def predict_friends():
    guess_friends = L.guess(
        "friends",
        question="Edward T. Hall measured how far apart people stand when they talk with friends. About how far is that?",
        options={
            "right": "Half a meter to 1.2 meters",
            "close": "Less than half a meter",
            "far": "Two to three meters, a few steps apart",
        },
        reveal="**Half a meter to 1.2 meters.** Hall called it the personal zone, for friends and family. Closer than about half a meter is the intimate zone, for the people closest to someone; people one does not know well stay farther away, from 1.2 m on. Hall measured these distances for adults in the northeastern United States.",
    )
    guess_friends
    return (guess_friends,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Distance.** **Human-robot interaction** is the study and design of how people and robots communicate and work together: through speech, gestures, touch and the space they share. Part of it is distance. In the 1960s, the anthropologist Edward T. Hall described how people use the space around them, and called its study **proxemics**. Hall sorted the distances into four zones: intimate, up to about 0.46 m (18 inches), for the people closest to someone; personal, up to 1.2 m (4 feet), for friends and family; social, up to 3.7 m (12 feet), for people one does not know well, as at a counter or a desk; and public, from 3.7 m on, the distance between a speaker and an audience. Hall measured these distances for adults in the northeastern United States, and wrote that they differ between cultures; they also change with the person and the place.
        """),
        mo.Html(C.zones_html(L.lang)),
        mo.md(r"""
        **People and robots.** People keep such zones around robots too, though not always the same ones. In a study of 2005 by Walters and others, 28 adults walked up to a robot 1.1 m tall that looked like a machine: about 4 in 10 came closer than 0.45 m, into the intimate zone, and the others stopped in the personal or the social zone. Takayama and Pantofaru found in 2009 that people with pets, or with experience of robots, let a robot come closer. And in a study by Mumm and Mutlu of 2011, people who disliked a robot kept more distance when it looked at them.

        **Gaze.** People look where they are going and at what they are about to take, and others read it; two people who look at the same thing and know it share their attention, which psychologists call joint attention. A robot can use its gaze in the same way. In a game by Mutlu and others of 2009, a robot had secretly picked one of 14 objects on a table, and people found it by asking questions with a yes or a no for an answer; when the robot glanced at its pick twice, briefly, people needed fewer questions. In a hallway study of 2020, a robot that showed with a turning head which side it would pass on was understood better than one with a blinking light. Before it talks, a robot turns to face the person it means: a heading, in radians.

        **Looks.** In 1970, the Japanese robotics engineer Masahiro Mori wrote a short essay about how people feel about robots that look more and more human. Mori expected people to like a robot more as it looks more human, up to a point: something that looks almost, but not quite, human feels eerie, and the liking drops sharply, until it rises again for a real person. Mori called the dip the **uncanny valley**. In the first figure of the essay, an industrial robot sits low on the left, a toy robot halfway up the first hill, a prosthetic hand near the bottom of the valley, and a healthy person at the top on the right. Movement makes the hills and the valley deeper, Mori wrote: a prosthetic hand that moves feels eerier still. Mori advised designers to aim for the first hill, a moderate likeness that people like a lot. The curve was not measured: in 2012, Mori called it an intuition, more advice for designers than a scientific statement. Later studies tested it. In 2016, Mathur and Reichling had people rate 80 photos of real robot faces, and found the dip: liking fell below neutral for faces close to human, and rose again for the most humanlike ones.
        """),
        mo.Html(C.valley_html(L.lang)),
        mo.md(r"""
        **What it means for a robot.** A robot among people keeps a distance that fits what it comes to do, turns to face the person it means, and looks like what it is. All three can be measured and set in code: a distance in meters, a heading in radians, and a design that does not pretend to be human.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **human-robot interaction** | the study and design of how people and robots communicate and work together, through speech, gestures, touch and shared space | — |
        | **proxemics** | the study of how people use the distance between them; Hall sorted it into four zones: intimate, personal, social and public | `ZONES` |
        | **uncanny valley** | the dip in how much people like a robot that looks almost, but not quite, human; an idea of Mori from 1970 | — |
        | `np.arctan2(dy, dx)` | the angle of the direction `(dx, dy)`, from the x-axis and counterclockwise, in radians from −π to π | `np.arctan2` |
        """),
        L.watch_out("The zones of Hall are averages for one group of people, in one country, in the 1960s. A robot that works in another place, or with children, may need other distances, and the people it works with can tell you which."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To let a robot approach a person politely:

    1. Find the difference to the person, dx and dy, and the distance: the norm of (dx, dy).
    2. Look up the zone of that distance: intimate, personal, social or public.
    3. Choose the distance to stop at: for a person the robot does not know, outside the personal zone, 1.2 m or more.
    4. Drive along the straight line to the person, the distance minus the distance to keep, and stop.
    5. Turn to face the person: the heading np.arctan2(dy, dx).
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 of the recipe, for four people around a robot at the origin, (0, 0). `_people` holds where each person stands, as (x, y) in meters, and the `for` line takes each place apart into `_x` and `_y`. With the robot at the origin, the difference to a person is the place of the person itself, so `np.linalg.norm([_x, _y])` is the distance `_gap`. `_gap < 1.2` says whether the person is closer than 1.2 m: in the personal zone or closer. It prints the place, the distance rounded to two decimals, and `True` or `False`. Run the cell.
    """)
    return


@app.cell
def example_gaps():
    import numpy as np

    _people = [(0.3, 0.2), (1.0, 0.6), (2.4, 1.8), (6.0, 0.0)]
    for _x, _y in _people:
        _gap = np.linalg.norm([_x, _y])     # meters from the robot at the origin
        print(_x, _y, round(_gap, 2), _gap < 1.2)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first person stands 0.36 m away, in the intimate zone, and the second 1.17 m away, just inside the personal zone. The third is 3 m away, in the social zone, and the fourth 6 m away, in the public zone: one person in each zone.

    Below, the slider sets the distance at which the robot stops; it starts 5 m from a person and drives straight to the person.
    """)
    return


@app.cell(hide_code=True)
def explore_stop_cell():
    explore_stop = L.explore("stop", "Distance to stop at", lambda _v: C.stop_frame(_v, L.lang),
                             start=C.START_STOP, values=list(C.STOPS), role="",
                             task="Find the smallest distance at which the robot stays out of the personal zone.")
    explore_stop
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 0.2 and 0.4 m, the robot stops in the intimate zone, and from 0.6 to 1 m in the personal zone. From 1.2 m on, it stays in the social zone, and at 4 m it is in the public zone, too far for a talk. A robot that comes to talk with a person it does not know stops in the social zone, between 1.2 and 3.7 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_zone():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The zone of a distance

        `zone(distance)` gets a distance in meters and should give the name of its zone of Hall. `ZONES` holds the first three zones as pairs, such as `("personal", 1.2)`: a name and an edge, the distance where the zone ends. The `for` line takes each pair apart into `name` and `edge`, from the closest zone out. Replace the two `...`: what `distance` has to be under to fall in the zone, and what the function gives back then. A distance past all three edges is in the public zone: `return "public"`. A distance exactly at an edge belongs to the next zone, with `<`. The check calls `zone(1.5)` and tries six other distances. The picture shows the zones your function gives for 1.5 m and for the four people of the worked example.
        """),
        L.task("Fill in the two `...`, so `zone` gives the zone of Hall of a distance."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zone():
    box_zone = L.code_box("zone", lines=6)
    box_zone
    return (box_zone,)


@app.cell(hide_code=True)
def check_zone(box_zone):
    result_zone = L.check("zone", box_zone.value)
    result_zone
    return (result_zone,)


@app.cell(hide_code=True)
def hints_zone():
    L.hints(
        "zone",
        [
            "Step 2 of the recipe. The zones go from close to far. When is a distance inside a zone: under its edge, or over it?",
            "`distance < edge` holds for the first zone that reaches past the distance, and the `name` of that zone is the answer.",
            "`if distance < edge:`, and `return ___`",
        ],
        why="`distance < edge` finds the first zone that reaches past the distance, and `return name` gives its name: 1.5 m is not under 0.46 or 1.2, and is under 3.7, so it is in the social zone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_facing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Facing the person

        `facing(robot, person)` gets the place of the robot and the place of the person, as `(x, y)` in meters, and should give the heading at which the robot faces the person: in radians, 0 to the right and π / 2 up. `dx` is how far the person is to the right of the robot, and `dy` how far up. `np.arctan2(dy, dx)` gives the angle of the direction `(dx, dy)`, from the x-axis and counterclockwise, from −π to π; mind the order, `dy` first. Replace the two `...`: what `dy` takes from `person[1]`, and which difference goes first in `np.arctan2`. The check calls `facing((1.0, 0.5), (3.0, 2.0))`: the person 2 m to the right and 1.5 m up. It tries six other places. The picture draws the robot, the person and the heading your function gives.
        """),
        L.task("Fill in the two `...`, so `facing` gives the heading at which the robot faces the person."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facing():
    box_facing = L.code_box("facing", lines=8)
    box_facing
    return (box_facing,)


@app.cell(hide_code=True)
def check_facing(box_facing):
    result_facing = L.check("facing", box_facing.value)
    result_facing
    return (result_facing,)


@app.cell(hide_code=True)
def hints_facing():
    L.hints(
        "facing",
        [
            "Step 5 of the recipe. `dx` takes the x of the robot from the x of the person. What does `dy` take from the y of the person?",
            "`dy` takes `robot[1]`, the y of the robot, from `person[1]`. `np.arctan2` gets how far up first, and how far to the right second.",
            "`dy = person[1] - robot[1]`, and `return np.arctan2(___, dx)`",
        ],
        why="`dy = person[1] - robot[1]` is 1.5 m up, and `np.arctan2(dy, dx)` turns 1.5 m up and 2 m to the right into 0.6435 radians: 36.9 degrees to the left of the x-axis.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_approach():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Stop at a polite distance

        `approach(robot, person, stop)` gets the place of the robot, the place of the person and the distance `stop` to keep, and should give where the robot stops and the heading that faces the person: `(x, y, heading)`. `dx` and `dy` are as in exercise 2, and `gap` is the distance to the person, `np.linalg.norm` of `[dx, dy]`. The robot drives along the straight line to the person: of each meter it drives, `dx / gap` goes to the right and `dy / gap` up. Replace the two `...`: how far `go` the robot drives, from `gap` and `stop`. The `return` line then moves the robot `go` meters along the line, and turns it with `np.arctan2(dy, dx)`. When the person is closer than `stop`, `go` is negative and the robot backs away. The check calls `approach((1.0, 0.5), (3.0, 2.0), 1.2)` and tries six other robots, people and distances. The picture draws the way and the pose your function gives.
        """),
        L.task("Fill in the two `...`, so `approach` gives where the robot stops, `stop` meters from the person, facing the person."),
    ])
    return


@app.cell(hide_code=True)
def exercise_approach():
    box_approach = L.code_box("approach", lines=10)
    box_approach
    return (box_approach,)


@app.cell(hide_code=True)
def check_approach(box_approach):
    result_approach = L.check("approach", box_approach.value)
    result_approach
    return (result_approach,)


@app.cell(hide_code=True)
def hints_approach():
    L.hints(
        "approach",
        [
            "Step 4 of the recipe. The person is `gap` meters away, and the robot should end `stop` meters from the person. How far does it drive?",
            "The robot drives the distance to the person minus the distance to keep: `gap` minus `stop`, 2.5 − 1.2 = 1.3 m in the check.",
            "`go = gap - ___`",
        ],
        why="`go = gap - stop` drives 1.3 of the 2.5 m. `dx / gap` and `dy / gap` are 0.8 and 0.6, so the robot moves 1.04 m to the right and 0.78 m up, to (2.04, 1.28), 1.2 m from the person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_design():
    mo.md(r"""
    ### Exercise 4. The looks of a robot
    """)
    return


@app.cell(hide_code=True)
def choice_design_cell():
    choice_design = L.choice(
        "design",
        question="A robot will drive through a hospital hallway all day, among patients and visitors. Which design fits the advice of Mori?",
        options={
            "right": "Clearly a machine, with a simple, friendly shape",
            "skin": "Almost human, with skin, hair and a face that moves",
            "any": "Any shape, since people stop looking after a day",
        },
        correct="right",
        why={
            "right": "Mori advised designers to aim for the first hill: a robot that people like, and that looks like what it is. A face that moves almost like a human face risks the valley, and movement makes the valley deeper. In the hallway, the robot also keeps its distance and turns to face the person it talks to.",
            "skin": "Where on the curve of Mori does a robot end up that looks almost, but not quite, human?",
            "any": "Did Mori write that looks stop mattering, or that some looks make people uneasy?",
        },
    )
    choice_design
    return (choice_design,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Hall named the study of distances between people proxemics in 1963, in papers such as one in the journal American Anthropologist on how to write down the distance and the angle between two people, and set out the four zones in the book The Hidden Dimension of 1966. Masahiro Mori wrote the essay on the uncanny valley in 1970, in the Japanese magazine Energy; an English translation appeared in 2012. The first conference on human-robot interaction, HRI, took place in Salt Lake City in March 2006, with about 150 people. In that year, the lab of Hiroshi Ishiguro built Geminoid HI-1, an android made to look like Ishiguro. On 5 June 2014, SoftBank announced Pepper, a robot with a round head and a screen on its chest, clearly a machine; its production stopped in 2020.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robot of [Steering with two wheels: the kinematics of a mobile robot](/course/open/rob-differential-drive?lang=en) drives and turns with two wheels; among people, it also keeps a distance and faces the person it means, with the heading of `np.arctan2`. The robots of [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en) have a human shape on purpose, and the uncanny valley is a reason to be careful with a face. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Working next to a robot safely: speed, distance and force*, you work out how far a robot needs to stop in time when a person comes close.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_design, result_approach, result_facing, result_zone):
    L.wrap_up(result_zone, result_facing, result_approach, choice_design)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
