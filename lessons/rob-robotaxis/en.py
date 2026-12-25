# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robotaxis. Route: course/route/lessen/robotica.yaml. Checks, the made-up fleet and the rates of people, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robotaxis", "en")
    C = L.checks   # the made-up fleet, the rates of people per kind of road, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_level():
    quick_level = L.choice(
        "quick-level",
        question="A taxi drives in one part of a city with nobody behind the wheel. When something goes wrong, it stops safely by itself. Which level is that?",
        options={
            "right": "Level 4",
            "five": "Level 5, because nobody needs to drive it",
            "three": "Level 3, because it works in one area",
        },
        correct="right",
        why={
            "right": "The system takes over itself when something goes wrong, and only in a set area: level 4. The robotaxis of this lesson drive at that level.",
            "five": "Does a level 5 car work in one part of a city, or on every road? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
            "three": "At level 3, who takes over when something goes wrong? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_odd():
    quick_odd = L.choice(
        "quick-odd",
        question="What does the operational design domain (ODD) of a feature say?",
        options={
            "right": "Where and when it is made to work",
            "level": "Which of the six levels of SAE J3016 it has",
            "maker": "Which company built it, and when it was tested",
        },
        correct="right",
        why={
            "right": "The ODD names the roads, speeds, weather and times of day a feature is made for. A robotaxi's ODD is often a part of a city, and that matters for its crash numbers, as this lesson shows.",
            "level": "Does the ODD give the level, or the conditions? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
            "maker": "Is the ODD about who made a feature, or about where it works? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
        },
    )
    quick_odd
    return (quick_odd,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In one week of December 2026, Waymo gave more than 925,000 robotaxi rides in 15 American cities, with over 7,000 cars and nobody behind the wheel (Waymo, 22 December 2026). Apollo Go of Baidu drives in 30 cities, most of them in China (October 2026), and in Zagreb, in Croatia, rides without anybody at the wheel began for invited users on 10 September 2026. Two questions come back every time: are these cars safer than people, and who helps when one gets stuck? The answer to the first comes in crashes per million miles, and it holds only when the robotaxis and the people drove the same kind of roads. In this lesson, you compute the crash rates of a made-up fleet, compare them with people on the same roads, and see what remote assistance does.

    **An everyday example.** Two cyclists keep a diary of their falls. One rides through a busy city center, the other along quiet country lanes, and the one in the city falls twice as often per kilometer. Is that cyclist worse at cycling? You cannot tell until both ride the same roads. Robotaxis drive mostly in busy cities, and people drive everywhere: a sound comparison puts them on the same roads.
    """)
    return


@app.cell(hide_code=True)
def predict_roads():
    guess_roads = L.guess(
        "guess-roads",
        question="A made-up robotaxi fleet has 2.5 crashes per million miles. People in the same country have 2.1 on all their roads. Are the robotaxis less safe?",
        options={
            "right": "It depends on the roads",
            "yes": "Yes, 2.5 is more than 2.1",
            "no": "No, robots are always the safer drivers",
        },
        reveal="**It depends on the roads.** The robotaxis of this lesson drive 70% of their miles on busy city streets, where people have 4 crashes per million miles; people drive half of their miles on highways, where they have 1.2. On the robotaxis' own roads, people would have 3.32 crashes per million miles: the robotaxis have about a quarter fewer. You work that out in exercise 3.",
    )
    guess_roads
    return (guess_roads,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Robotaxis.** A **robotaxi** is a taxi that drives at level 4: nobody sits behind the wheel, and the car takes over itself when something goes wrong, inside its operational design domain, such as a part of a city. Passengers order a ride in an app, as with any taxi service. Waymo, a company of Alphabet, drives in 15 American cities (December 2026). Apollo Go and Pony.ai drive in Chinese cities, Pony.ai with 2,768 robotaxis at the end of September 2026, and WeRide drives in China, Abu Dhabi and Dubai. Tesla started in Austin in June 2025 with a safety monitor in the car, and gave rides without one from January 2026. Zoox, of Amazon, drives in Las Vegas in a vehicle without a steering wheel or pedals.

        **Help from a distance.** A level 4 car still meets situations it cannot sort out alone: a street closed by the police, a fallen tree, a worker waving it on. It then stops in a safe spot and asks a person at a distance for help. That is **remote assistance**: the person looks at the camera images and gives information, such as which way to go, and the car decides itself and drives on. SAE J3016 keeps it apart from remote driving, in which a person at a distance steers the car.
        """),
        mo.Html(C.assist_html(L.lang)),
        mo.md(r"""
        Waymo calls its remote assistance fleet response. In February 2026, it wrote that about 70 agents were on duty around the world, for about 3,000 cars, and at a hearing of the American Senate that month, it said some of them work in the Philippines. Cruise, the robotaxi company of General Motors, said in November 2023 that its cars got remote help 2 to 4% of the time, about every four to five miles. When a power cut on 20 December 2025 turned off the traffic lights in about a third of San Francisco, Waymo's cars asked for so many confirmation checks at dark crossings that the answers came late, cars stood still in traffic, and Waymo paused its service; afterwards, it updated its whole fleet.

        **Crashes per million miles.** To compare how safe cars are, you count crashes per distance: crashes divided by miles, times a million, the crash rate per million miles. The companies count in miles, because they drive in the United States; a mile is about 1.6 km. Waymo publishes its crashes next to a human benchmark: in 339.1 million miles with nobody in the driver's seat, up to September 2026, its cars had 95% fewer crashes with a serious injury or worse than people would have had on the same roads, and 84% fewer crashes with any injury (Waymo, December 2026). That benchmark comes from crashes reported to the police and the miles people drove in the same areas, on the kinds of road Waymo drives, without freeways. The insurer Swiss Re compared the claims of 25.3 million Waymo miles with those of people and found 88% fewer claims for damage to property and 92% fewer for injuries (December 2024).

        **The same roads.** A crash rate depends on where you drive. City streets, with crossings, cyclists and parked cars, have more crashes per mile than highways, and robotaxis drive mostly in cities. A sound comparison asks how many crashes people would have on the robotaxis' own roads: for each kind of road, the rate of people times the miles of the robotaxis.
        """),
        mo.Html(C.mix_html(L.lang)),
        mo.md(r"""
        In the made-up numbers above, the robotaxis have more crashes per million miles than people on all roads together, 2.5 against 2.1, and fewer on every kind of road. People drive half their miles on safe highways, and the robotaxis 70% on busy city streets: mixed together, that hides the difference. The other conditions should match as well: the weather, the hours of the day, and which crashes count, such as only those with an injury, or also a scratch in a parking lot.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robotaxi** | a taxi that drives at level 4: nobody behind the wheel, inside its operational design domain, such as a part of a city | `ROBOT_MILES` |
        | **remote assistance** | a person at a distance who gives a stuck robotaxi information, such as which way to go, while the car keeps driving itself | |
        | crash rate | crashes per million miles: crashes divided by miles, times a million | `crash_rate` |
        | human benchmark | the crash rate people would have on the same roads, in the same conditions | `expected_human` |
        """),
        L.watch_out("The fleet, the roads and the rates in this lesson are made up, with sizes like those of published numbers. Real comparisons also match the kind of crash, the weather and the hours of the day, and companies and researchers do not always agree on how."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare the crashes of a robotaxi fleet with those of people:

    1. Compute the crash rate: crashes divided by miles, times a million.
    2. For a whole fleet, add up all the crashes and all the miles first, then divide. A month with few miles says little on its own.
    3. Work out the human benchmark: for each kind of road, the rate of people times the miles of the fleet, divided by a million, gives crashes; all those crashes over all the miles give the rate.
    4. Check that the rest matches too: the same kind of crash, the same weather, the same hours of the day.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, for the made-up fleet of this lesson. In its first month, the fleet drove 0.2 million miles and had 2 crashes; by month 6, it drove 3.5 million miles in a month. `_crashes` and `_miles` hold the six months, `_rates` divides them month by month, and the cell prints each month's rate and the mean of the six rates, rounded. Run the cell.
    """)
    return


@app.cell
def example_months():
    import numpy as np

    _crashes = np.array([2, 0, 3, 5, 6, 9])               # crashes per month
    _miles = np.array([0.2, 0.5, 1.3, 2.0, 2.5, 3.5])     # millions of miles per month
    _rates = _crashes / _miles                            # crashes per million miles
    print(np.round(_rates, 1))
    print(round(np.mean(_rates), 1))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Month 1 on its own gives 10 crashes per million miles, and month 2 gives 0: with few miles, one crash more or less moves the rate a lot. The mean of the six rates, 3.3, counts those small months as heavily as the big ones. All the crashes over all the miles, 25 in 10 million, give 2.5: that is what exercise 2 computes. Rare crashes need many miles: in 2016, researchers of RAND worked out that a fleet would have to drive about 275 million miles without a death to show, with 95% confidence, that it has no more deaths than American drivers, who then had 1.09 deaths per 100 million miles. To show 20% fewer deaths, it would take about 5 billion miles.

    Below, the slider sets how many of the robotaxis' miles are on city streets; the rest is split between main roads and highways, two to one.
    """)
    return


@app.cell(hide_code=True)
def explore_share_cell():
    explore_share = L.explore("share", "City streets (%)", lambda _v: C.share_frame(_v, L.lang),
                              start=C.START_SHARE, values=list(C.SHARES), role="",
                              task="Find the lowest share of city streets at which the robotaxis look worse than people on all roads, while they stay better on their own roads.")
    explore_share
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    From 50% city streets on, the robotaxis have more crashes per million miles than the 2.1 of people on all their roads, and still about a quarter fewer than people on the same roads. A fleet that drives mostly in busy cities can look worse in a plain comparison and still be safer on its own roads. Companies therefore compare with a human benchmark on the same roads, and outside researchers check how they built it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_crash_rate():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Crashes per million miles

        `crash_rate(crashes, miles)` gets a number of crashes and the miles driven, and should give the crashes per million miles. `per_mile` is the crashes per single mile, and the `return` line turns that into a rate per million miles; `MILLION` is `1_000_000`. Replace the two `...`. The check calls `crash_rate(25, 10_000_000)`, the whole made-up fleet, and tries five more. The picture shows the rate your function gives for the fleet and for each kind of road.
        """),
        L.task("Fill in the two `...`, so `crash_rate` gives the crashes per million miles."),
    ])
    return


@app.cell(hide_code=True)
def exercise_crash_rate():
    box_crash_rate = L.code_box("crash_rate", lines=5)
    box_crash_rate
    return (box_crash_rate,)


@app.cell(hide_code=True)
def check_crash_rate(box_crash_rate):
    result_crash_rate = L.check("crash_rate", box_crash_rate.value)
    result_crash_rate
    return (result_crash_rate,)


@app.cell(hide_code=True)
def hints_crash_rate():
    L.hints(
        "crash_rate",
        [
            "Step 1 of the recipe. The crashes per single mile are the crashes divided by what?",
            "`crashes / miles` is a tiny number, such as 0.0000025 crashes per mile. Times a million, that is crashes per million miles, and the lesson calls a million `MILLION`.",
            "`per_mile = crashes / miles`, and `return per_mile * ___`",
        ],
        why="`25 / 10_000_000` is `0.0000025` crashes per mile, and times `MILLION` that is `2.5` crashes per million miles.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fleet_rate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The whole fleet

        `fleet_rate(crashes, miles)` gets two arrays with one number per month, the crashes and the miles of a fleet, and should give one rate for the whole fleet: all the crashes over all the miles, per million miles. `all_crashes` and `all_miles` add up the months, and the last line calls `crash_rate`, the course's own version of exercise 1. Replace the two `...`, each with `np.sum` of an array. The check calls `fleet_rate(CRASHES, MILES)`, the six months of the made-up fleet, and tries five more fleets. The picture shows each month and the rate your function gives.
        """),
        L.task("Fill in the two `...`, so `fleet_rate` gives the crash rate of the whole fleet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fleet_rate():
    box_fleet_rate = L.code_box("fleet_rate", lines=6)
    box_fleet_rate
    return (box_fleet_rate,)


@app.cell(hide_code=True)
def check_fleet_rate(box_fleet_rate):
    result_fleet_rate = L.check("fleet_rate", box_fleet_rate.value)
    result_fleet_rate
    return (result_fleet_rate,)


@app.cell(hide_code=True)
def hints_fleet_rate():
    L.hints(
        "fleet_rate",
        [
            "Step 2 of the recipe. The rate of a fleet is all its crashes over all its miles. How do you add up the numbers in an array?",
            "`np.sum(crashes)` adds up the crashes of all the months into one number. Do the same for the miles.",
            "`all_crashes = np.sum(crashes)`, and `all_miles = ___`",
        ],
        why="`np.sum(CRASHES)` is 25 and `np.sum(MILES)` is 10,000,000, and `crash_rate(25, 10_000_000)` gives `2.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_expected_human():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. People on the same roads

        `expected_human(human_rates, miles)` gets the crash rates of people on each kind of road and the miles the robotaxis drove on each, and should give the rate people would have on the robotaxis' miles: the human benchmark. `crashes` holds the crashes people would have on each kind of road, the rate times the miles divided by `MILLION`, and the `return` line calls `crash_rate` with all those crashes and all the miles, `np.sum(miles)`. Replace the two `...`. The check calls `expected_human(HUMAN_RATES, ROBOT_MILES)`: people's rates of 4, 2 and 1.2 on city streets, main roads and highways, and the robotaxis' 7, 2 and 1 million miles there. It tries five more. The picture shows the robotaxis next to what your function gives for people on the same roads and on their own roads.
        """),
        L.task("Fill in the two `...`, so `expected_human` gives the rate of people on the robotaxis' roads."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_human():
    box_expected_human = L.code_box("expected_human", lines=6)
    box_expected_human
    return (box_expected_human,)


@app.cell(hide_code=True)
def check_expected_human(box_expected_human):
    result_expected_human = L.check("expected_human", box_expected_human.value)
    result_expected_human
    return (result_expected_human,)


@app.cell(hide_code=True)
def hints_expected_human():
    L.hints(
        "expected_human",
        [
            "Step 3 of the recipe. People have 4 crashes per million miles on city streets, and the robotaxis drove 7 million miles there. How many crashes would people have had?",
            "The rate times the miles, divided by a million, gives crashes: 4 × 7,000,000 / 1,000,000 is 28. `crashes` does that for every kind of road at once; then all of them together go into `crash_rate`.",
            "`crashes = human_rates * miles / MILLION`, and `return crash_rate(___, np.sum(miles))`",
        ],
        why="`crashes` is `[28, 4, 1.2]`, 33.2 crashes together in 10 million miles, and `crash_rate(33.2, 10_000_000)` gives `3.32`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_remote():
    mo.md(r"""
    ### Exercise 4. Help from a distance
    """)
    return


@app.cell(hide_code=True)
def choice_remote_cell():
    choice_remote = L.choice(
        "remote",
        question="A robotaxi stops in front of a street closed with tape and asks for help. What does the person of remote assistance do?",
        options={
            "right": "Tell it which way to go",
            "drive": "Take over the wheel from a distance and steer the car around the tape",
            "tow": "End the ride and send a tow truck",
        },
        correct="right",
        why={
            "right": "Remote assistance gives the car information, such as a way around the tape, and the car checks it against what it sees and drives on by itself. Steering a car from a distance is remote driving, which SAE J3016 keeps apart.",
            "drive": "Who drives a level 4 robotaxi the whole time, even while it waits for help?",
            "tow": "Does a car that only needs to know which way to go need a tow truck?",
        },
    )
    choice_remote
    return (choice_remote,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Google started its self-driving car project in 2009, and on 20 October 2015, one of its cars gave a ride on a public road in Austin with nobody at the wheel; in December 2016, the project became Waymo, a company of Alphabet. In August 2016, nuTonomy began a robotaxi trial in the one-north district of Singapore for invited residents, with an engineer on board, and in September 2016, Uber gave rides in Pittsburgh in four self-driving cars, each with a safety driver and an engineer, who took over every few miles. Waymo One started in Phoenix in December 2018 with trained drivers at the wheel, and opened rides without a driver to the public on 8 October 2020. On 10 August 2023, the California Public Utilities Commission let Waymo and Cruise charge fares at any time of day in San Francisco. On 2 October 2023, a Cruise car hit a pedestrian whom a hit-and-run driver had thrown into its path, and then pulled forward about 20 feet, some 6 m, dragging the pedestrian along. On 24 October, the California DMV suspended the driverless permits of Cruise, and in December 2024, General Motors stopped funding its robotaxis. Waymo grew from 50,000 paid rides a week in May 2024 to 500,000 in March 2026.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en) sorted features by who drives; a robotaxi is level 4, with nobody behind the wheel and a person at a distance who helps when it gets stuck. Whether robotaxis are safer is a question of counting well: crashes per million miles, compared with people on the same roads. The domain *Robotics and embodied AI* builds on this: in the next lesson, *How a self-driving car knows where it is: sensors and HD maps*, you find where a car is by matching what its lidar sees with a detailed map.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_remote, result_crash_rate, result_expected_human, result_fleet_rate):
    L.wrap_up(result_crash_rate, result_fleet_rate, result_expected_human, choice_remote)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
