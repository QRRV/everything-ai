# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-humanoids. Route: course/route/lessen/robotica.yaml. Checks, the battery, the shift, the needs, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-humanoids", "en")
    C = L.checks   # the battery, HOUR, the shift, NEEDS and SHOWN, the counts of 2025, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="A robot vacuum drives 25 steps in a room of 20 cells and lands on 15 different cells. What share of the floor has it covered?",
        options={
            "right": "0.75",
            "steps": "1.25: 25 steps for 20 cells",
            "ratio": "0.6: 15 cells in 25 steps",
        },
        correct="right",
        why={
            "right": "15 different cells of the 20: 15 / 20 = 0.75. In this lesson, you divide in the same way: the watt-hours of a battery by the watts a robot uses, to find how many hours the battery lasts.",
            "steps": "Does a cell the robot drives over twice count twice? See [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en).",
            "ratio": "Is the share covered a share of the steps, or of the cells of the room? See [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def quick_check_scale():
    quick_scale = L.choice(
        "quick-scale",
        question="A surgical robot works at a scale of 3:1, and the surgeon's hand moves 6 cm. How far does the instrument move?",
        options={
            "right": "2 cm",
            "bigger": "18 cm: 3 times the hand",
            "same": "6 cm, since the robot copies the hand exactly",
        },
        correct="right",
        why={
            "right": "At 3:1, 3 cm of hand moves the instrument 1 cm, so 6 cm of hand moves it 2 cm. A surgical robot does what a surgeon's hands do; in this lesson, you look at robots that are meant to do the work on their own.",
            "bigger": "Does the robot make the movements of the hand bigger or smaller? See [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en).",
            "same": "What does a scale of 3:1 change about the movement? See [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en).",
        },
    )
    quick_scale
    return (quick_scale,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Robots with the shape of a person are the robots in the news. Makers promise robots that work full shifts in factories and do the housework, and they state battery hours, prices and orders. The counts disagree: for 2025, the analysts of Counterpoint counted about 16,000 such robots installed in the world, and the International Federation of Robotics about 7,000 sold, many of them not doing productive work. Nobody counts how many do paid work. In this lesson, you work out how long a battery lasts at a given power, how many hours of an 8-hour shift a robot then works, and what such a robot must still show before it works a full shift.

    **An everyday example.** A phone box says "up to 20 hours of video". That number holds for one thing, video at a low brightness, measured by the maker; with the screen bright and the camera on, the battery is empty much sooner. The runtime of a robot works the same way: it holds at one power, and a robot uses more when it walks with a box than when it stands still.
    """)
    return


@app.cell(hide_code=True)
def predict_battery():
    guess_battery = L.guess(
        "battery",
        question="Tesla's robot of 2022 had a battery of 2,300 Wh and used about 500 W while walking briskly. How long does that battery last at 500 W?",
        options={
            "right": "About 4.6 hours",
            "ten": "About 46 hours",
            "day": "A full day of work, as Tesla said in 2022",
        },
        reveal="**About 4.6 hours.** 2,300 Wh / 500 W = 4.6 h. At about 100 W, sitting, the same battery lasts 23 hours. Tesla spoke of \"about a full day's worth of work\": how many hours that is depends on how much of the day the robot walks.",
    )
    guess_battery
    return (guess_battery,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A robot with the shape of a person.** A **humanoid robot** is a robot with roughly the shape of a person: a body, two arms, a head, and mostly two legs. The reason for the shape is the world it is meant to work in: factories, warehouses and homes are built for people, with stairs, shelves at arm's height, door handles and tools made for hands. A robot with a human shape could work there without the building changing. The price is that two legs are hard to balance and use energy all the time, and that hands with many joints are hard to make strong and reliable.

        **Watt-hours and watts.** A battery holds energy, in **watt-hours** (Wh): a battery of 2,300 Wh can give 2,300 watts for one hour, or 230 watts for ten hours. A robot uses power, in **watts** (W): the energy it needs each hour. Hours = Wh / W, so the same battery of 2,300 Wh lasts 4.6 hours at 500 W and 23 hours at 100 W. A robot changes its power all the time, since walking with a box costs more than standing still. The power that counts is the average over the work, with each task weighted by how long it lasts: 40 minutes of walking at 500 W weigh four times as much as 10 minutes of waiting.
        """),
        mo.Html(C.hours_html(L.lang)),
        mo.md(r"""
        **Charging or swapping.** When its battery is empty, the robot stops working. Some robots go to a charger: Figure 03 of the company Figure charges at 2 kW through coils in its feet, when it steps onto a stand. Others swap the battery: the new Atlas of Boston Dynamics swaps its own battery in under three minutes, as Boston Dynamics stated in January 2026. Every hour on the charger is an hour without work.

        **Claims and measurements.** Most numbers about humanoid robots come from their makers, and a maker states the best case: Figure states 5 hours for Figure 03 "at peak performance", and 2,300 Wh in 5 hours is 460 W on average. A video shows that a robot can do a task once, not how often it gets it right in a day, and some videos show robots steered by a person: at Tesla's event of October 2024, Optimus robots served drinks partly under remote control. The rarer numbers come from customers. BMW wrote in February 2026 that a Figure 02 worked in its plant in Spartanburg for ten months of 2025: about 1,250 hours of operation, more than 90,000 parts moved for more than 30,000 cars. At ten-hour shifts, 1,250 hours is about 125 shifts, fewer than the weekdays of ten months. Tesla had planned about 10,000 Optimus robots for 2025; in January 2026, Elon Musk said that Optimus was "still in the R&D phase".

        **Counting humanoid robots.** The counts for 2025 run from about 7,000 to 18,000, depending on who counts what: robots shipped, installed or sold. Many went to research labs, or to collecting data to train robots. More than 80% went to China, Counterpoint says.
        """),
        mo.Html(C.counts_html(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **humanoid robot** | a robot with roughly the shape of a person: a body, two arms, a head and mostly two legs, to work in places and with tools built for people | — |
        | **watt-hour** (Wh) | the energy a battery holds: 2,300 Wh gives 2,300 watts for one hour | `battery_wh` |
        | **watt** (W) | the power a robot uses: the energy it needs each hour | `watts` |
        """),
        L.watch_out("A runtime holds at one power. Ask at what power it was measured, by whom, and when: in a demo or in a shift at a customer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check whether a robot can work a full shift:

    1. Find the battery in watt-hours, and the power of each task the robot does in watts, with its minutes.
    2. Weigh each power by its minutes: the average power is the energy of all the tasks divided by all their minutes.
    3. Divide the watt-hours by the average power: that is how many hours one battery lasts.
    4. Go through the shift: a battery of work, then the hours on the charger, until the shift is over.
    5. Put what the job needs next to what the robot has shown at a customer, and list what is still missing.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 3 of the recipe, for one battery at four powers. `_battery` is 2,300 Wh, the battery Figure states for Figure 03, and the `for` line goes through four average powers `_watts`, from 100 W, about what a robot uses sitting, to 800 W. `_hours` is the battery divided by the power, and `_hours >= 5` says whether the battery lasts the 5 hours Figure states. It prints the power, the hours rounded to one decimal, and `True` or `False`. Run the cell.
    """)
    return


@app.cell
def example_battery():
    _battery = 2300                     # watt-hours: Figure 03 as Figure states
    for _watts in [100, 300, 500, 800]:
        _hours = _battery / _watts      # hours = Wh / W
        print(_watts, round(_hours, 1), _hours >= 5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At 100 and 300 W, the battery lasts longer than 5 hours; at 500 W, 4.6 hours, and at 800 W less than 3. The 5 hours of Figure hold up to 460 W on average.

    Below, the slider sets the average power of a robot with this battery in a shift of 8 hours: one robot charges for 2 hours when its battery is empty, and the other swaps its battery in 3 minutes.
    """)
    return


@app.cell(hide_code=True)
def explore_watts_cell():
    explore_watts = L.explore("watts", "Average power", lambda _v: C.watts_frame(_v, L.lang),
                              start=C.START_WATTS, values=list(C.STOPS), role="",
                              task="Find the highest average power at which the robot that charges still works all 8 hours.")
    explore_watts
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to 250 W, one battery lasts the whole shift: 2,300 / 250 = 9.2 hours. From 300 W on, the robot that charges loses hours, and from 400 to 750 W it works 6 hours whatever the power: one battery of work, 2 hours on the charger, and a second battery that outlasts the rest of the shift. Swapping in 3 minutes, the robot works 7.9 hours or more at every power. Every hour on the charger is an hour of the shift without work, and that is the reason Atlas and Walker S2 swap their own batteries. Fast charging helps too: Agility states that its Digit 5, announced in September 2026, runs 90 minutes on a battery and charges it in 9 minutes, more than 20 hours of work in a day of 24.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_average_watts():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The average power

        `average_watts(tasks)` gets the tasks of a robot as a list of pairs, such as `(500, 40)` for 40 minutes of walking with a box at 500 W, and should give the average power over all those minutes. `energy` and `minutes` start at 0, and the `for` line takes each pair apart into `watts` and `length`. A task uses `watts` watts in each of its `length` minutes. Replace the two `...`: what a task adds to `energy`, in watt-minutes, and what it adds to `minutes`. `return energy / minutes` then gives the average in watts. The check calls `average_watts(HOUR)`: an hour of 40 minutes walking with a box at 500 W, 10 minutes picking at 300 W and 10 minutes waiting at 100 W. It tries six other lists. The picture draws the hour, with your average next to the right one.
        """),
        L.task("Fill in the two `...`, so `average_watts` gives the average power of the tasks, each weighted by its minutes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average_watts():
    box_average_watts = L.code_box("average_watts", lines=8)
    box_average_watts
    return (box_average_watts,)


@app.cell(hide_code=True)
def check_average_watts(box_average_watts):
    result_average_watts = L.check("average_watts", box_average_watts.value)
    result_average_watts
    return (result_average_watts,)


@app.cell(hide_code=True)
def hints_average_watts():
    L.hints(
        "average_watts",
        [
            "Step 2 of the recipe. How much energy do 40 minutes at 500 W take, in watt-minutes, and how many minutes does that task add?",
            "Energy is power times time: a task adds `watts * length` watt-minutes. Each task adds its own `length` to the minutes, not 1.",
            "`energy = energy + watts * length`, and `minutes = minutes + ___`",
        ],
        why="`watts * length` weighs each power by its minutes, and `length` adds up the minutes: 24,000 watt-minutes in 60 minutes is 400 W on average, where the plain average of the three powers gives 300.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_worked():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Hours of work in a shift

        `worked(battery_wh, watts, charge, shift)` gets a battery in watt-hours, an average power in watts, the hours on the charger and the hours of a shift, and should give how many hours of the shift the robot works. `run` is the hours one battery lasts, `hours` counts the hours of work, and `left` the hours of the shift still to come. The `for` line repeats at most 100 times, once for each battery, with `cycle` counting them: `range(100)` is enough for every shift of the check. Each time, the `if` line ends the function with `return hours` when the shift is over; else the robot works `min(run, left)` hours, the smaller of the two, since a battery can outlast the shift, and then `left` goes down. Replace the two `...`: the hours one battery lasts, and the hours of the shift left after one battery and one charge. The check calls `worked(2300, 400, 2, 8)`: the battery of Figure 03 at 400 W, with 2 hours on the charger. It tries six other robots and shifts. The picture draws the shift, with your hours of work.
        """),
        L.task("Fill in the two `...`, so `worked` gives the hours of work in a shift."),
    ])
    return


@app.cell(hide_code=True)
def exercise_worked():
    box_worked = L.code_box("worked", lines=11)
    box_worked
    return (box_worked,)


@app.cell(hide_code=True)
def check_worked(box_worked):
    result_worked = L.check("worked", box_worked.value)
    result_worked
    return (result_worked,)


@app.cell(hide_code=True)
def hints_worked():
    L.hints(
        "worked",
        [
            "Steps 3 and 4 of the recipe. How many hours does 2,300 Wh last at 400 W? And which two things come off the shift after each battery?",
            "Hours = Wh / W: `battery_wh / watts`. After a battery, the shift has lost the hours the robot worked, `run`, and the hours on the charger, `charge`.",
            "`run = battery_wh / watts`, and `left = left - ___`",
        ],
        why="`battery_wh / watts` is 5.75 hours on one battery, and `left - run - charge` takes off the battery and the charge: after 5.75 hours of work and 2 on the charger, 0.25 hours of the shift are left, 6 hours of work in all.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_still_to_show():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Still to show

        `still_to_show(needs, shown)` gets two dicts with the same names: `needs` says what a job asks of a robot for each thing, and `shown` what the robot has shown in real work at a customer, 0 when nobody measured it. It should give a list of the names the robot has not shown enough of yet, in the order of `needs`. `missing` starts empty, the `for` line goes through every `name` of `needs`, and `shown[name]` is what the robot has shown for that name. Replace the two `...`: what the job asks for `name`, and what `missing.append(...)` adds. The check calls `still_to_show(NEEDS, SHOWN)`: a job of 8 hours of work in a shift, 99% of tasks done right and 26 weeks at a customer, and a robot that works 6 hours of the 8, gets 99% of its tasks right, and has not yet worked a week at a customer. It tries six other jobs and robots. The picture puts each need next to what the robot has shown.
        """),
        L.task("Fill in the two `...`, so `still_to_show` lists what the robot still has to show."),
    ])
    return


@app.cell(hide_code=True)
def exercise_still_to_show():
    box_still_to_show = L.code_box("still_to_show", lines=7)
    box_still_to_show
    return (box_still_to_show,)


@app.cell(hide_code=True)
def check_still_to_show(box_still_to_show):
    result_still_to_show = L.check("still_to_show", box_still_to_show.value)
    result_still_to_show
    return (result_still_to_show,)


@app.cell(hide_code=True)
def hints_still_to_show():
    L.hints(
        "still_to_show",
        [
            "Step 5 of the recipe. When is something still missing: when the robot has shown less than the job asks, or as much? And what goes on the list, the number or the name?",
            "`needs[name]` is what the job asks for `name`. A need the robot meets exactly is met, so `<` and not `<=`; the list holds names.",
            "`if shown[name] < needs[name]:`, and `missing.append(___)`",
        ],
        why="`shown[name] < needs[name]` holds for the hours, 6 of 8, and for the weeks, 0 of 26, and not for 99% of 99%: the robot still has to show `[\"hours\", \"weeks\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_evidence():
    mo.md(r"""
    ### Exercise 4. What counts as proof
    """)
    return


@app.cell(hide_code=True)
def choice_evidence_cell():
    choice_evidence = L.choice(
        "evidence",
        question="A maker says its humanoid robot can work full shifts in a factory. Which of these shows best that it does?",
        options={
            "right": "Hours worked at a customer's plant, with a date",
            "video": "A video in which the robot folds a shirt without stopping",
            "spec": "The battery in Wh on the maker's website",
        },
        correct="right",
        why={
            "right": "Hours of work counted at a customer, with a date, say what the robot did in real shifts: BMW wrote that a Figure 02 worked about 1,250 hours in its plant in 2025. A video shows a task done once, and a battery in Wh says how much energy the robot carries, not how long it works at its real power.",
            "video": "A video shows that the robot can fold a shirt once: does it say how often it gets it right in an 8-hour shift, or whether a person steered it?",
            "spec": "A battery in Wh says how much energy the robot carries: how many hours does it last, as long as you do not know the power it uses at work?",
        },
    )
    choice_evidence
    return (choice_evidence,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Between 1970 and 1973, a group of four labs at Waseda University in Tokyo, among them the lab of Ichiro Kato, built WABOT-1: it walked on two legs, gripped and carried things with its hands, and spoke Japanese. Honda unveiled ASIMO in late 2000, after more than ten years of work on walking robots; Honda stopped developing it in 2018, and ASIMO gave its last shows in March 2022. In July 2013, DARPA showed the hydraulic Atlas of Boston Dynamics for its Robotics Challenge, in which robots had to drive a car, open doors and climb a ladder at a mock disaster site. Agility Robotics showed Digit in February 2019 and sold it from January 2020, with Ford as its first customer. At its AI Day of August 2021, Tesla announced a humanoid robot; on stage was a person in a white suit. Figure was founded in 2022. In April 2024, Boston Dynamics retired the hydraulic Atlas and showed an electric one, and in June 2024, GXO signed a contract to rent Digits as a service for a warehouse in Georgia. In 2025, the maker UBTech sold 1,079 humanoid robots, as it reported to the Hong Kong stock exchange, and the International Federation of Robotics counted about 7,000 humanoid robots sold in the world.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robots of [Robots in hospitals, fields and homes](/course/open/rob-robots-everywhere?lang=en) each do one job in one kind of place; a humanoid robot is meant to do many jobs in places built for people. The battery counts there too: a robot vacuum that bounces at random needs more time, and more of its battery, to cover a room. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Races and cups: how challenges drive robotics*, you see how races and tournaments with a clear task and a score push robots forward.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_evidence, result_average_watts, result_still_to_show, result_worked):
    L.wrap_up(result_average_watts, result_worked, result_still_to_show, choice_evidence)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
