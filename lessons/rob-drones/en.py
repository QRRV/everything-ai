# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-drones. Route: course/route/lessen/robotica.yaml. Checks, the made-up drone and field, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-drones", "en")
    C = L.checks   # the made-up drone, its battery and camera, the field, the stops of the slider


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
        question="On the highway, a car steers, keeps its speed and watches the road by itself. When it asks, the person in the seat takes over within 10 seconds. Which level is that?",
        options={
            "right": "Level 3",
            "two": "Level 2, since a person still has to take over",
            "four": "Level 4",
        },
        correct="right",
        why={
            "right": "The system drives and watches the road, and the person takes over when it asks: level 3. At level 4, the system brings the car to a safe stop itself.",
            "two": "At level 2, who watches the road all the time? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
            "four": "At level 4, does the system wait for a person to take over? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_odd():
    quick_odd = L.choice(
        "quick-odd",
        question="A level 3 feature may drive on some highways, up to 40 miles per hour and only in daylight. What do you call those limits?",
        options={
            "right": "Its operational design domain",
            "level": "Its SAE level",
            "rules": "The traffic rules that hold for every car on that road",
        },
        correct="right",
        why={
            "right": "The operational design domain, or ODD, holds the roads, speeds, weather and times of day a feature is made for. Outside it, the feature may not drive.",
            "level": "Does the level say where a feature works, or who does which job? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
            "rules": "Do the rules for every car say at which speed this one feature may drive? See [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en).",
        },
    )
    quick_odd
    return (quick_odd,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    On 14 October 2016, Rwanda began to fly blood to hospitals by drone, with the company Zipline; by January 2026, Zipline had made more than 2 million deliveries, on four continents. In the United States, the drone deliveries of Walmart with Wing and Zipline passed 2 million in November 2026. Farmers spray and map their fields with drones: at the end of 2025, more than 600,000 farm drones of the maker DJI were in use, by its own count. Georgia Power, an American power company, inspects its lines with drones in 40% less time (2024), and in July 2023, DJI counted more than 1,000 people that drones had helped to save, from news reports. Every one of those flights runs on a battery that lasts tens of minutes. In this lesson, you work out how long a drone flies with a parcel, how far apart the lanes of a flight that maps a field lie, and how long that flight takes.

    **An everyday example.** You mow a lawn in lanes, up and down. Each lane overlaps the one before a little, or a strip of grass stays standing. A wider mower needs fewer lanes, and more overlap needs more. A drone that maps a field flies the same pattern, with a camera in place of the blades, and its battery decides how many lanes it gets.
    """)
    return


@app.cell(hide_code=True)
def predict_parcel():
    guess_parcel = L.guess(
        "guess-parcel",
        question="A drone of 1.5 kg can hover for 32 minutes on its battery. It picks up a parcel of 0.5 kg, a third of its own mass. How long can it fly now?",
        options={
            "right": "About 21 minutes",
            "proportional": "About 24 minutes, a quarter less",
            "same": "About 30 minutes",
        },
        reveal="**About 21 minutes.** To hover, the rotors push air down, and to carry a third more, they push it down faster too: the power grows with the mass to the power 1.5. `(2.0 / 1.5) ** 1.5` is 1.54, so the drone needs 54% more power, 231 W in place of 150 W, and flies 20.8 minutes. Delivery drones therefore carry small parcels: the drone Zipline uses for home deliveries carries 6 to 8 pounds, about 3 kg.",
    )
    guess_parcel
    return (guess_parcel,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A robot that flies.** A **drone** is an aircraft without a pilot on board, flown by remote control or flying by itself: an aerial robot. Most drones are **multirotors**: they have four, six or eight rotors on fixed arms, and they steer only by changing how fast each rotor turns. Half of the rotors turn clockwise and half counterclockwise, so their twisting forces cancel out. To hover, all four turn equally fast. To fly forward, the rear rotors speed up: the drone tips its nose down, and part of the thrust pushes it forward. To turn, the rotors that spin one way speed up, and the body turns the other way. A computer on board sets the four speeds hundreds of times a second, from what its IMU measures. A drone with wings, a fixed-wing drone, flies like a small plane: much further on a battery, since the wing carries it while it moves, but it cannot stand still in the air.
        """),
        mo.Html(C.rotors_html(L.lang)),
        mo.md(r"""
        **How long it flies.** To hover, the rotors push air down, and the air pushes the drone up. To carry more, they push the air down faster, and that costs more than in proportion: the power to hover grows with the mass to the power 1.5. The drone of this lesson weighs 1.5 kg and needs 150 W to hover. Its battery holds 100 Wh, watt-hours, and it keeps a fifth of that as a reserve to land: 80 Wh over 150 W is 0.53 hours, 32 minutes. A bigger battery holds more, and weighs more too, so it adds less than you would expect.

        **Lanes over a field.** To map a field, a drone flies up and down in lanes, with its camera pointing straight down, and takes a photo every few seconds. Software then joins the photos into one map, or into a 3D model of the ground, and it can only do that where photos overlap. How wide one photo is on the ground follows from two triangles with the same shape: the sensor of the camera is 13.2 mm wide and sits 8.8 mm behind the lens, so from 80 m up, a photo is 80 × 13.2 / 8.8 = 120 m wide. With 70% overlap between lanes, each lane moves on by the other 30%: 36 m.
        """),
        mo.Html(C.survey_html(L.lang)),
        mo.md(r"""
        Real mapping drones work the same way. The camera of the DJI Phantom 4 RTK has a sensor of 13.2 by 8.8 mm and a lens of 8.8 mm, the numbers of this lesson, and from 100 m up, each of its 5472 pixels across covers 2.74 cm of ground. Mapping software asks for a lot of overlap: Pix4D at least 60% between lanes, and at least 80% over flat farmland, where one patch of crop looks much like the next.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **drone** | an aircraft without a pilot on board, flown by remote control or flying by itself | |
        | **multirotor** | a drone with several rotors on fixed arms, which steers by changing how fast each rotor turns | |
        | hover | to stay in one place in the air | `HOVER_W` |
        | Wh | a watt-hour: the energy of one watt for one hour, the unit of a battery | `battery_wh` |
        | reserve | the part of the battery a drone keeps to land safely | `RESERVE` |
        | overlap | the part of a photo that the next lane photographs again | `overlap` |
        """),
        L.watch_out("The drone, its battery, its camera and the field are made up. The power to hover follows the ideal of momentum theory: real rotors need more, and the camera and the computer use power too. Real flight planners also count the turns at the end of each lane, climbing, wind and how cold the battery is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To plan a flight that maps a field:

    1. Find the power to hover with everything on board: the power of the bare drone times the mass ratio to the power 1.5.
    2. Find the minutes: the battery minus the reserve, over the power, times 60.
    3. Find the width of one photo on the ground, the height times the sensor over the focal length; the lanes lie the part `1 - overlap` of it apart.
    4. Count the lanes across the field, and add up the path: every lane along the field, and a hop between each two lanes.
    5. Divide the path by the speed, and compare the minutes with the battery: one battery, or more?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 2 of the recipe, for the drone of the lesson and for the same drone with a battery twice as big. The bigger battery holds 200 Wh and weighs 0.6 kg more, so the drone weighs 2.1 kg. `_power` is the power to hover at 2.1 kg, and the cell prints the minutes with each battery. Run the cell.
    """)
    return


@app.cell
def example_battery():
    # the drone of the lesson: 100 Wh at 150 W with 20% reserve
    print(round(100 * 0.8 / 150 * 60, 1))
    # twice the battery makes the drone 2.1 kg
    _power = 150 * (2.1 / 1.5) ** 1.5
    print(round(_power))
    print(round(200 * 0.8 / _power * 60, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Twice the battery gives 38.6 minutes, not 64: the extra 0.6 kg makes hovering cost 248 W in place of 150 W. Each extra watt-hour adds weight, and each extra kilogram costs more power than the one before, so past some size a bigger battery adds almost nothing. Real drones show the same limit. The DJI Mavic 3 Enterprise, a mapping drone of at most 1,050 g, flies up to 45 minutes on 77 Wh. The Matrice 350 RTK weighs 6.47 kg with its two batteries of 263.2 Wh and flies up to 55 minutes, without a load: almost seven times the energy, for a fifth more time.

    Below, you add wind to the flight over the field of this lesson: 1000 by 600 m, 60 hectares, in 28 lanes 36 m apart, at 10 m/s. The wind blows along the lanes. The drone keeps flying at 10 m/s through the air, and in this lesson its battery lasts 32 minutes whatever the wind. Into a wind of 3 m/s, it moves over the ground at 7 m/s; with the wind, at 13 m/s.
    """)
    return


@app.cell(hide_code=True)
def explore_wind_cell():
    explore_wind = L.explore("wind", "wind (m/s)", lambda _v: C.wind_frame(_v, L.lang),
                             start=C.START_WIND, values=list(C.WINDS), role="",
                             task="Raise the wind until one battery runs out before the field is done. At which wind does that happen?")
    explore_wind
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 3 m/s, the flight takes 32.5 minutes, and one battery of 32 minutes runs out just before the end. The lanes with the wind give back less than the lanes into it cost: at 7 m/s a lane takes 10/7 as long as without wind, and at 13 m/s it takes 10/13 as long, together 10% more than two lanes without wind. At 8 m/s, the drone crawls into the wind at 2 m/s, and the flight takes 80 minutes and three batteries. Lanes across the wind cost less: the drone points a little into the wind and moves over the ground at 9.5 m/s both ways. A wind of 3 m/s is only Beaufort 2, a wind you feel on your face, the KNMI says; DJI gives 12 m/s as the most wind the Mavic 3 Enterprise can take.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flight_minutes():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How long it flies

        `flight_minutes(battery_wh, mass)` gets the energy of a battery in watt-hours and the mass of everything the rotors lift, in kilograms, and should give the minutes of flight. `power` should be the watts to hover: `HOVER_W` for a drone of `DRONE_KG`, growing with the mass to the power 1.5. The `return` line should give the minutes on the part of the battery that may be used, all but `RESERVE`. Replace the two `...`. The check calls `flight_minutes(100, 2.0)`, the drone of the lesson with the parcel of 0.5 kg, and tries five more. The picture shows your flight times for the drone alone and with three parcels.
        """),
        L.task("Fill in the two `...`, so `flight_minutes` gives the minutes a drone can hover."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flight_minutes():
    box_flight_minutes = L.code_box("flight_minutes", lines=4)
    box_flight_minutes
    return (box_flight_minutes,)


@app.cell(hide_code=True)
def check_flight_minutes(box_flight_minutes):
    result_flight_minutes = L.check("flight_minutes", box_flight_minutes.value)
    result_flight_minutes
    return (result_flight_minutes,)


@app.cell(hide_code=True)
def hints_flight_minutes():
    L.hints(
        "flight_minutes",
        [
            "Steps 1 and 2 of the recipe. `mass / DRONE_KG` says how many times heavier than the bare drone it is. How do you raise a number to the power 1.5 in Python?",
            "`HOVER_W * (mass / DRONE_KG) ** 1.5` gives the watts. The energy you may use is `battery_wh * (1 - RESERVE)`, and watt-hours over watts gives hours: times 60 gives minutes.",
            "`power = HOVER_W * (mass / DRONE_KG) ** 1.5`, and `return battery_wh * (1 - RESERVE) / power * ___`",
        ],
        why="With the parcel, `power` is `150 * (2.0 / 1.5) ** 1.5` = 230.9 W, and the 80 Wh you may use last 80 / 230.9 hours: 20.78 minutes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lane_spacing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far apart the lanes lie

        `lane_spacing(altitude, overlap)` gets the height of the drone in meters and the overlap between lanes as a fraction, and should give the distance between two lanes in meters. `footprint` should be the width of one photo on the ground: the height times `SENSOR_MM / FOCAL_MM`, the width of the sensor over the focal length of the camera. The `return` line should give the part of the footprint that is new in the next lane. Replace the two `...`. The check calls `lane_spacing(80, 0.7)`, the flight of the lesson at 80 m with 70% overlap, and tries five more. The picture draws your lanes over the first 300 m of the field.
        """),
        L.task("Fill in the two `...`, so `lane_spacing` gives the meters between two lanes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lane_spacing():
    box_lane_spacing = L.code_box("lane_spacing", lines=4)
    box_lane_spacing
    return (box_lane_spacing,)


@app.cell(hide_code=True)
def check_lane_spacing(box_lane_spacing):
    result_lane_spacing = L.check("lane_spacing", box_lane_spacing.value)
    result_lane_spacing
    return (result_lane_spacing,)


@app.cell(hide_code=True)
def hints_lane_spacing():
    L.hints(
        "lane_spacing",
        [
            "Step 3 of the recipe. The light from the ground comes through the lens onto the sensor: two triangles with the same shape. The sensor of 13.2 mm sits 8.8 mm behind the lens. How wide is the strip of ground 80 m below?",
            "`altitude * SENSOR_MM / FOCAL_MM` gives the footprint, 120 m from 80 m up. With an `overlap` of 0.7, the next lane shares 70% with this one, and moves on by the rest: `1 - overlap`.",
            "`footprint = altitude * SENSOR_MM / FOCAL_MM`, and `return footprint * ___`",
        ],
        why="From 80 m up, a photo covers 80 × 13.2 / 8.8 = 120 m, and with 70% overlap each lane adds 30% of it: 36 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_survey_minutes():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long the flight takes

        `survey_minutes(field_w, field_l, spacing, speed)` gets the width and the length of a field in meters, the distance between two lanes and the speed of the drone in m/s, and should give the minutes of the flight over the field. The first line counts the `lanes` with `math.ceil`, which rounds up: 1000 / 36 is 27.8, so 28 lanes. `path` should be the meters of the whole flight: every lane along `field_l`, and a hop of `spacing` between each two lanes. The `return` line should turn the meters at `speed` into minutes. Replace the two `...`. The check calls `survey_minutes(1000, 600, 36.0, 10)`, the field of the lesson at 10 m/s, and tries five more. The picture puts your minutes next to batteries of 32 minutes.
        """),
        L.task("Fill in the two `...`, so `survey_minutes` gives the minutes over the field."),
    ])
    return


@app.cell(hide_code=True)
def exercise_survey_minutes():
    box_survey_minutes = L.code_box("survey_minutes", lines=5)
    box_survey_minutes
    return (box_survey_minutes,)


@app.cell(hide_code=True)
def check_survey_minutes(box_survey_minutes):
    result_survey_minutes = L.check("survey_minutes", box_survey_minutes.value)
    result_survey_minutes
    return (result_survey_minutes,)


@app.cell(hide_code=True)
def hints_survey_minutes():
    L.hints(
        "survey_minutes",
        [
            "Step 4 of the recipe. Draw three lanes up and down a field. How many times do you fly the length, and how many hops lie between the lanes?",
            "With `lanes` lanes, the drone flies `lanes * field_l` along the field and `(lanes - 1) * spacing` across it. Meters over meters per second gives seconds, and a minute has 60.",
            "`path = lanes * field_l + (lanes - 1) * spacing`, and `return path / speed / ___`",
        ],
        why="28 lanes of 600 m and 27 hops of 36 m make 17,772 m, and at 10 m/s that is 1,777 seconds: 29.62 minutes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_multirotor():
    mo.md(r"""
    ### Exercise 4. Rotors or wings
    """)
    return


@app.cell(hide_code=True)
def choice_multirotor_cell():
    choice_multirotor = L.choice(
        "multirotor",
        question="Which job suits a multirotor better than a fixed-wing drone, which flies like a small plane?",
        options={
            "right": "Filming a wind turbine blade up close",
            "field": "Mapping 500 hectares of farmland in one flight",
            "long": "Carrying a parcel 80 km to a hospital, as fast as it can",
        },
        correct="right",
        why={
            "right": "A multirotor can stand still in the air and move a meter sideways, so it can stay beside the blade. A fixed-wing drone has to keep moving forward to stay up.",
            "field": "Does a large area call for standing still in the air, or for flying far on one battery?",
            "long": "Does a long flight call for standing still in the air, or for a wing that carries the drone while it flies?",
        },
    )
    choice_multirotor
    return (choice_multirotor,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    On 24 August 1907, the Gyroplane No. 1 of Bréguet and Richet rose about 0.6 m with a person on board, on four rotors of 8 m across, held steady by four people on the ground; some sources give 29 September. On 4 May 1924, Étienne Oehmichen flew a machine with four main rotors around a closed course of 1 km in France. The rule that the power to hover grows with the thrust to the power 1.5 comes from momentum theory, which William Rankine began in 1865 for the propellers of ships and R. E. Froude took further in 1889. Small multirotors became toys and tools: in January 2010, Parrot showed the AR.Drone, flown with an iPhone over Wi-Fi, and on 7 January 2013, DJI launched the Phantom, which held its place with GPS. On 19 April 2021, Ingenuity, a helicopter of 1.8 kg with two rotors on one axis that turn opposite ways, flew on Mars: the first powered, controlled flight on another planet, NASA wrote. It flew 72 times, the last time on 18 January 2024.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Who is driving? Levels of driving automation](/course/open/rob-driving-levels?lang=en) gave every self-driving feature an operational design domain; a drone has its limits too. In the open category of the EU rules, in full force since 1 January 2024, it flies below 120 m and within sight of its pilot, and in the Netherlands, its owner registers with the RDW once it has a camera or weighs 250 g or more. [What a robot feels and sees: sensors and their data](/course/open/rob-sensors?lang=en) brought in the IMU, which a multirotor reads hundreds of times a second to keep itself level.

    This is the last lesson of the basis of Robotics and embodied AI. You saw what robots are made of, turned encoder ticks into a pose and drove your own simulated robot to a goal with feedback, planned paths around obstacles, programmed reflexes, states and a pick-and-place cycle, wrote a tiny physics simulator, turned the actions of a robot into tokens, and worked out how safely robots, robotaxis and drones share the world with people. Beyond the basis, this domain moves an arm to a point with inverse kinematics, follows a pose with the Kalman filter, builds a map while it drives, and practices with the simulator MuJoCo and with ROS 2.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_multirotor, result_flight_minutes, result_lane_spacing, result_survey_minutes):
    L.wrap_up(result_flight_minutes, result_lane_spacing, result_survey_minutes, choice_multirotor)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
