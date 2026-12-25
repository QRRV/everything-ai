# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-driving-levels. Route: course/route/lessen/robotica.yaml. Checks, the features and domains of the lesson, the trip, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-driving-levels", "en")
    C = L.checks   # the features and the operational design domains of the lesson, the trip, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_race():
    quick_race = L.choice(
        "quick-race",
        question="In the Grand Challenge of DARPA, in March 2004, how far did the best car get on the course of 142 miles?",
        options={
            "right": "7.4 miles",
            "all": "All 142 miles, within the time limit",
            "half": "About 71 miles, halfway",
        },
        correct="right",
        why={
            "right": "Sandstorm of the Red Team drove 7.4 miles, about 5% of the course, and no car finished; in 2005, five cars drove the whole course. In this lesson, such cars drive on public roads, and the question becomes who is driving.",
            "all": "Did any car finish the race of 2004? See [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en).",
            "half": "Did the best car get anywhere near halfway? See [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en).",
        },
    )
    quick_race
    return (quick_race,)


@app.cell(hide_code=True)
def quick_check_rules():
    quick_rules = L.choice(
        "quick-rules",
        question="Why does a robot competition give every team the same task and the same rules?",
        options={
            "right": "So results compare between teams",
            "fast": "So the teams can build their robots faster",
            "cheap": "So every team spends the same money",
        },
        correct="right",
        why={
            "right": "With the same task, rules and score, a result shows how far robots have come. In this lesson, the levels of SAE J3016 do something like that for cars: one scale that every maker uses.",
            "fast": "Does a fixed task make the building faster, or the results comparable? See [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en).",
            "cheap": "Do the rules of a competition fix what teams spend, or what they have to do? See [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en).",
        },
    )
    quick_rules
    return (quick_rules,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Car adverts speak of autopilot, self-driving and hands-free. Yet in almost every car on the road, the person behind the wheel still has to drive: watch the road and step in at once when something goes wrong. The six levels of the standard SAE J3016 are how makers, lawmakers and insurers say what a car does on its own and what the person must still do. They decide whether you may read a book in a traffic jam, who is responsible when something goes wrong, and whether a taxi may drive with nobody behind the wheel. In this lesson, you work out the level of a feature from three questions, and whether a feature may drive at a given moment.

    **An everyday example.** In a driving lesson, the student steers, brakes and gives gas, but the instructor watches the road and has a brake pedal too. Who is driving? The student moves the car, while the instructor watches and takes over when something goes wrong. The levels ask the same questions about a car and the person in it.
    """)
    return


@app.cell(hide_code=True)
def predict_level():
    guess_level = L.guess(
        "guess-level",
        question="A car keeps its distance to the car ahead and stays in the middle of its lane by itself. The manual says: keep watching the road. Which level is that?",
        options={
            "right": "Level 2: you still drive",
            "three": "Level 3: the car drives itself",
            "four": "Level 4: it needs no driver",
        },
        reveal="**Level 2: you still drive.** The feature steers and keeps the speed at the same time, but you watch the road, and you take over at once when something goes wrong. Autopilot of Tesla and Super Cruise of General Motors, which lets you take your hands off the wheel on some highways, are level 2 as well.",
    )
    guess_level
    return (guess_level,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Six levels.** In January 2014, the engineering society SAE International published J3016, a standard that sorts driving automation into six levels, from 0 to 5; its newest edition, of September 2026, keeps the same six. A level does not say how clever a car is, but who does what. Driving takes three jobs: steering and keeping the speed, watching the road and responding to what happens on it, and taking over when something goes wrong, such as a sensor that fails or a road that ends. A fourth question says where a feature works.

        **Driver support: levels 0 to 2.** At level 0, the person drives. Warnings and emergency braking that act for a moment do not count as driving automation: a car with only those is level 0. A feature that steers for a stretch, such as lane centering, or one that keeps the speed and the distance to the car ahead, such as adaptive cruise control, is level 1; both at the same time is level 2. Such features are **advanced driver-assistance systems**, or ADAS. At levels 1 and 2, the person still drives, even with hands off the wheel and feet off the pedals. The chart of SAE says: "You must constantly supervise these support features".

        **Automated driving: levels 3 to 5.** From level 3 on, the system does all of the driving and watches the road itself. At level 3, the person in the driver's seat may look away, but has to take over when the system asks. At level 4, the system takes over itself too: when something goes wrong, it brings the vehicle to a safe stop, and nobody needs to drive. At level 5, it does that on every road and in every condition a person could drive in; no car can do this yet. The **SAE level** of a feature follows from three questions, read from the top.
        """),
        mo.Html(C.levels_html(L.lang)),
        mo.md(r"""
        **Where it works.** Levels 1 to 4 work only under set conditions. The **operational design domain**, or ODD, of a feature says on which roads, at which speeds, in which weather and at which times of day it is made to work. Outside it, a level 3 feature asks the person to take over, and a level 4 feature stops safely or does not start. Drive Pilot of Mercedes-Benz, a level 3 feature, was allowed in California from June 2023 on certain highways, up to 40 miles per hour, about 64 km/h, and only by day. The robotaxis of Waymo drive at level 4 within the areas of the cities they serve. Makers of delivery robots on sidewalks call their robots level 4 too, although J3016 is about vehicles on the road.
        """),
        mo.Html(C.odd_html(L.lang)),
        mo.md(r"""
        **What it means.** A level belongs to a feature, not to a car: one car can have a level 2 feature for country roads and a level 3 feature for traffic jams. The name on the button does not tell the level either: Full Self-Driving (Supervised) of Tesla is level 2. And people mix the levels up. In a survey of the American Insurance Institute for Highway Safety (IIHS) from 2022, 53% of the drivers who used Super Cruise and 42% of those who used Autopilot said they treated their car as self-driving.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **SAE level** | one of the six levels of the standard SAE J3016, from 0 to 5: who steers and keeps the speed, who watches the road, who takes over, and where | `sae_level` |
        | **advanced driver-assistance system** (ADAS) | a feature that helps the person drive, such as adaptive cruise control or lane centering, while the person still drives: levels 1 and 2 | `support_level` |
        | **operational design domain** (ODD) | the conditions a feature is made to work in: which roads, speeds, weather and times of day | `inside_odd` |
        | fallback | taking over when something goes wrong: by the person up to level 3, by the system at levels 4 and 5 | `"fallback"` |
        """),
        L.watch_out("The domains and trips in this lesson are made up. A real feature has a domain set by its maker and checked by the authorities, and its manual says what the person in the driver's seat has to do."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the level of a feature:

    1. Ask whether the system itself takes over when something goes wrong. If it does, it is level 5 when it works everywhere, and level 4 when it works in a set area, its ODD.
    2. If not, ask whether the system watches the road. If it does, it is level 3: the person may look away, but takes over when the system asks.
    3. If not, count how many of steering and speed it does at the same time: none is level 0, one is level 1, both is level 2. The person still drives.
    4. Check the ODD: the feature works only on the roads, at the speeds and in the conditions it was made for.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, for a traffic jam chauffeur at level 3. When it asks the person to take over, it keeps driving: the UN rules for such systems, R157, let it start a stop of its own at the earliest 10 seconds after it asks. How far does the car get in those 10 seconds? `_kmh` runs over three speeds, `_ms` is the speed in meters per second, and the cell prints the speed and the meters in 10 seconds, rounded. Run the cell.
    """)
    return


@app.cell
def example_takeover():
    for _kmh in [30, 60, 130]:     # speeds in km/h
        _ms = _kmh / 3.6               # meters per second
        print(_kmh, round(_ms * 10))   # meters in 10 seconds
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At 60 km/h, the car drives 167 m before the person has to be back in charge; at 130 km/h, the top speed R157 allows since January 2023, 361 m. People need that time: in a review of 129 studies from 2019, drivers took 2.7 seconds on average to take over, and some took almost 20 seconds. So level 3 asks for a person who stays ready, and level 2 for a person who never looks away.

    Below, the slider sets the level; the picture shows who does each job.
    """)
    return


@app.cell(hide_code=True)
def explore_level_cell():
    explore_level = L.explore("level", "Level", lambda _v: C.level_frame(_v, L.lang),
                              start=C.START_LEVEL, values=list(C.STOPS), role="",
                              task="Find the lowest level at which you may take your eyes off the road while the feature drives.")
    explore_level
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to level 2, you watch the road yourself, even when the system steers and keeps the speed. From level 3 on, the system watches the road: level 3 is the lowest level at which you may look away, and you still take over when it asks. From level 4 on, nobody needs to take over, and a level 4 vehicle may even come without a steering wheel or pedals.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_support_level():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Steering, speed or both

        `support_level(feature)` gets a feature of a car as a dict, with `True` or `False` under `"steers"` and `"speed"`, and should give its level as a driver support feature: how many of the two jobs it does at the same time. `level` starts at 0, and each `if` line adds 1 when the feature does that job. Replace the two `...`. The check calls `support_level(HIGHWAY_ASSIST)`, a feature that steers and keeps the speed, and tries four other features. The picture shows the level your function gives for five features.
        """),
        L.task("Fill in the two `...`, so `support_level` counts how many of steering and speed a feature does."),
    ])
    return


@app.cell(hide_code=True)
def exercise_support_level():
    box_support_level = L.code_box("support_level", lines=8)
    box_support_level
    return (box_support_level,)


@app.cell(hide_code=True)
def check_support_level(box_support_level):
    result_support_level = L.check("support_level", box_support_level.value)
    result_support_level
    return (result_support_level,)


@app.cell(hide_code=True)
def hints_support_level():
    L.hints(
        "support_level",
        [
            "Step 3 of the recipe. `level` starts at 0. What should happen to it when the feature steers?",
            "Each of the two `if` lines adds 1 to what `level` already holds; `level = 1` would throw away what was there.",
            "`level = level + 1` on the line of `\"steers\"`, and `level = ___` on the line of `\"speed\"`",
        ],
        why="`HIGHWAY_ASSIST` steers, so `level` goes from 0 to 1, and it keeps the speed, so `level` goes from 1 to 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sae_level():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The level of a feature

        `sae_level(feature)` gets a feature with `True` or `False` under five keys: `"steers"` and `"speed"` as in exercise 1, `"watches"` when the system watches the road itself, `"fallback"` when it takes over itself when something goes wrong, and `"everywhere"` when it works on every road. It should give the SAE level, with the questions of the recipe in their order. The first `if` asks the question of step 1, the `if` inside it decides between 5 and 4, the next `if` decides on level 3, and the last line calls `support_level`, the course's own version of exercise 1, for levels 0 to 2. Replace the two `...` with a key of `feature` in square brackets, such as `feature["speed"]`. The check calls `sae_level(ROBOTAXI)`, a taxi that drives itself in a set area, and tries seven other vehicles. The picture shows the level your function gives for seven vehicles.
        """),
        L.task("Fill in the two `...`, so `sae_level` gives the SAE level of a feature."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sae_level():
    box_sae_level = L.code_box("sae_level", lines=9)
    box_sae_level
    return (box_sae_level,)


@app.cell(hide_code=True)
def check_sae_level(box_sae_level):
    result_sae_level = L.check("sae_level", box_sae_level.value)
    result_sae_level
    return (result_sae_level,)


@app.cell(hide_code=True)
def hints_sae_level():
    L.hints(
        "sae_level",
        [
            "Steps 1 and 2 of the recipe. What tells level 5 apart from level 4, and what tells level 3 apart from level 2?",
            "Level 5 works everywhere, level 4 in a set area. At level 3 the system watches the road, at level 2 the person does.",
            "`if feature[\"everywhere\"]:` inside, and `if ___:` for level 3",
        ],
        why="`ROBOTAXI` takes over itself, so the first `if` holds; it does not work everywhere, so the `if` inside it does not, and the function gives 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_inside_odd():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Inside the domain

        `inside_odd(odd, now)` gets the operational design domain of a feature and a moment of a trip, both as dicts, and should give `True` when the feature may drive at that moment. `odd` holds the kind of road under `"road"`, the top speed in km/h under `"max_speed"` and the least sight in meters under `"min_sight"`; `now` holds the road, the speed and the sight of this moment under `"road"`, `"speed"` and `"sight"`. Each `if` line gives `False` as soon as one condition fails: a different kind of road, too fast, or too little sight. Replace the two `...` with the road and the top speed of `odd`. The check calls `inside_odd(JAM_ODD, {"road": "highway", "speed": 80, "sight": 400})` and tries nine more moments and domains. The picture shows the minutes of a trip in which your function lets the traffic jam chauffeur drive.
        """),
        L.task("Fill in the two `...`, so `inside_odd` says whether a feature may drive at this moment."),
    ])
    return


@app.cell(hide_code=True)
def exercise_inside_odd():
    box_inside_odd = L.code_box("inside_odd", lines=9)
    box_inside_odd
    return (box_inside_odd,)


@app.cell(hide_code=True)
def check_inside_odd(box_inside_odd):
    result_inside_odd = L.check("inside_odd", box_inside_odd.value)
    result_inside_odd
    return (result_inside_odd,)


@app.cell(hide_code=True)
def hints_inside_odd():
    L.hints(
        "inside_odd",
        [
            "Step 4 of the recipe. The third `if` already compares the sight of `now` with the sight in `odd`. Which keys of `odd` hold the road and the top speed?",
            "`now` holds this moment and `odd` the limits of the feature: compare each value of `now` with its limit in `odd`.",
            "`if now[\"road\"] != odd[\"road\"]:`, and `if now[\"speed\"] > ___:`",
        ],
        why="At 80 km/h, `now[\"speed\"] > odd[\"max_speed\"]` is `80 > 60`, which is `True`, so the function gives `False`: the person has to drive.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_manual():
    mo.md(r"""
    ### Exercise 4. What the manual says
    """)
    return


@app.cell(hide_code=True)
def choice_manual_cell():
    choice_manual = L.choice(
        "manual",
        question="The manual of a car says: \"On highways, the system steers and keeps your distance. Keep your eyes on the road at all times.\" Which level is it?",
        options={
            "right": "Level 2: you still drive",
            "three": "Level 3: it steers and keeps the distance itself",
            "four": "Level 4: it drives on highways on its own",
        },
        correct="right",
        why={
            "right": "The system steers and keeps the speed at the same time, two of the jobs, but you watch the road: level 2, whatever the name on the button. At level 3, the system would watch the road, and you could look away.",
            "three": "Who watches the road here: the system, or you?",
            "four": "Who takes over when something goes wrong: the system, or you?",
        },
    )
    choice_manual
    return (choice_manual,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Cars took over the jobs of the driver one at a time. In 1958, Chrysler sold cruise control under the name Auto-Pilot, after a patent the engineer Ralph Teetor had filed in 1948. Mitsubishi offered a cruise control that kept a distance with a laser in 1995, and Mercedes-Benz one with radar, Distronic, from late 1998. After the robot cars of the DARPA races of 2004 to 2007, makers and governments needed words for how much a car does on its own. The German Federal Highway Research Institute, BASt, described five degrees in 2012, from driver only to fully automated, and the American road safety agency NHTSA described five levels, 0 to 4, in May 2013. SAE International published J3016 in January 2014, with six levels, and revised it in 2016, in 2018, in 2021 together with ISO, and in September 2026; in September 2016, the American government took over its levels. In March 2021, Honda leased 100 cars with a level 3 traffic jam pilot in Japan, and Mercedes-Benz sold Drive Pilot from May 2022 in Germany and from 2023 in Nevada and California. In 2026, Mercedes-Benz took Drive Pilot out of its new S-Class, for now, and BMW dropped its level 3 system, while the robotaxis of Waymo gave more than 925,000 rides in one week of December, in 15 American cities.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robot cars of [Races and cups: how challenges drive robotics](/course/open/rob-challenges?lang=en) drove through the desert and through a city with nobody inside, in a race with fixed rules. On public roads, the question is who is driving, and the levels give the answer: up to level 2 the person, from level 3 on the system, within its operational design domain. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Cars without a driver: robotaxis today*, you look at level 4 cars that carry paying passengers, and at how to compare their crashes with those of people.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_manual, result_inside_odd, result_sae_level, result_support_level):
    L.wrap_up(result_support_level, result_sae_level, result_inside_odd, choice_manual)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
