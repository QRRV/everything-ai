# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-car-sensors-maps. Route: course/route/lessen/robotica.yaml. Checks, the made-up street with its poles and the scan, the stops of the plane and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-car-sensors-maps", "en")
    C = L.checks   # the made-up street, its poles, the scan of the lidar, the stops of the plane


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Cars without a driver: robotaxis today](/course/open/rob-robotaxis?lang=en) and [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_roads():
    quick_roads = L.choice(
        "quick-roads",
        question="A robotaxi fleet has 2.5 crashes per million miles, and people have 2.1 on all their roads. What do you need to know before you call the robotaxis less safe?",
        options={
            "right": "Which roads each of them drove",
            "speed": "How fast the robotaxis can go",
            "maker": "Which company built the robotaxis, and where",
        },
        correct="right",
        why={
            "right": "City streets have more crashes per mile than highways, and robotaxis drive mostly in cities. A sound comparison puts people on the robotaxis' own roads.",
            "speed": "Does the top speed of a car say on which roads its miles were driven? See [Cars without a driver: robotaxis today](/course/open/rob-robotaxis?lang=en).",
            "maker": "Does the maker change how many crashes people would have on the same roads? See [Cars without a driver: robotaxis today](/course/open/rob-robotaxis?lang=en).",
        },
    )
    quick_roads
    return (quick_roads,)


@app.cell(hide_code=True)
def quick_check_fusion():
    quick_fusion = L.choice(
        "quick-fusion",
        question="A position from GPS has a variance of 4 m², and one from the wheel encoders a variance of 1 m². With inverse-variance weighting, which counts most in the fused position?",
        options={
            "right": "The wheel encoders",
            "gps": "GPS, because its variance is larger",
            "same": "Both the same: you take the plain average",
        },
        correct="right",
        why={
            "right": "Each reading gets the weight 1 / its variance: 1 for the wheel encoders and 0.25 for GPS, so the encoders count four times as much at this moment.",
            "gps": "Does a large variance mean a reading you can trust, or one that spreads a lot? See [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).",
            "same": "Should a sensor that spreads four times as much pull as hard as the other? See [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en).",
        },
    )
    quick_fusion
    return (quick_fusion,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    GPS in a phone is typically accurate to within about 4.9 m under open sky, and worse near buildings, bridges and trees (GPS.gov). A lane on an American interstate is 12 feet wide, about 3.7 m. GPS alone therefore cannot tell in which lane a car drives, and a self-driving car needs its place to within centimeters: to keep to its lane, to stop at the line and to know which traffic light is its own. Robotaxis such as those of Waymo carry cameras, radars and lidars, and drive with a detailed map of the city that the company drove and measured first. They find where they are by comparing what the lidar sees with that map. In this lesson, you turn and shift a lidar scan until it fits a map, and find the place of a car far more closely than GPS could.

    **An everyday example.** You come up the stairs of a subway station in a town you know from a map, and you do not know which way you face. You look around: a church tower on one side, a bridge on the other. You turn the map in your head until the church and the bridge on paper lie where you see them, and you know where you stand and which way you look. A self-driving car does the same with poles, curbs and walls.
    """)
    return


@app.cell(hide_code=True)
def predict_close():
    guess_close = L.guess(
        "guess-close",
        question="A car compares what its lidar sees with an HD map, a map accurate to a few centimeters. How closely can it find where it is?",
        options={
            "right": "To about 10 cm",
            "meter": "To about a meter, like a good GPS receiver",
            "five": "To about 5 m, like the GPS in a phone",
        },
        reveal="**To about 10 cm.** In 2007, Jesse Levinson, Michael Montemerlo and Sebastian Thrun of Stanford matched the lasers of their car with a map of the road surface, and found its place to within about 10 cm, more than ten times closer than GPS with the wheels and an IMU. In 2016, Waymo wrote that its cars know their place on the road to within 10 cm. In the made-up street of this lesson, the scan fits to within 0.03 m on average at the right place.",
    )
    guess_close
    return (guess_close,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three kinds of eyes.** A self-driving car carries three kinds of sensors that look outward. Cameras see color: lane lines, signs, and whether a light is red. Radars send out radio waves and measure the distance and the speed of what reflects them, even in fog and rain. Lidars measure the distance to points all around with laser light, to centimeters: a point cloud, many times a second. The sixth generation of the Waymo Driver, open to all riders since August 2026, has 13 cameras, 4 lidars and 6 radars; the robotaxis of Tesla in Austin drive with cameras only. Sensor fusion combines them, since each sees what the others miss.
        """),
        mo.Html(C.sensors_html(L.lang)),
        mo.md(r"""
        **A map that knows every curb.** An **HD map**, a high-definition map, is a map for self-driving cars that is accurate to a few centimeters: where each lane runs, where the curbs, crosswalks, signs and traffic lights are, and the poles and walls a lidar sees. Waymo drives every street of a new city first and builds its own map, with the height of each curb and the exact place of every traffic light and stop sign; matching what the car sees with that map gives its place on the road to within 10 cm, Waymo wrote in 2016. Mobileye builds maps from the cameras of ordinary cars with its chips: 34.5 billion miles of road data from more than 8 million cars in 2025. Not every company uses them: Wayve and XPeng say their cars drive without HD maps. Wayve began rides with Uber in London on 2 September 2026, with a driver on board, and XPeng builds robotaxis in China. With the map, the car knows what lies beyond what it sees, such as the lane that bends behind a truck, and for which lane each traffic light is.

        **Map matching.** The lidar sees points around the car, in the car's own frame: x forward and y to the left. If you knew the pose of the car, its x, y and heading on the map, you could turn the points by the heading and shift them by x and y, and they would land on the poles and walls of the map. **Map matching** turns that around: it tries poses and keeps the one at which the scan fits the map best. As a score, take for each point the distance to the nearest landmark of the map, and the mean of those distances: the fit error. At the right pose, it is close to 0.
        """),
        mo.Html(C.match_html(L.lang)),
        mo.md(r"""
        GPS gives the first guess, and the map turns meters into centimeters. Every scan starts from the pose of the scan before, so the car only has to search close by, ten times a second or more; sensor fusion then combines the result with the wheels and the IMU. In a tunnel without GPS, or on a street with fresh snow over the lines, the poles and walls are still there.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **HD map** | a map for self-driving cars, accurate to a few centimeters, with lanes, curbs, signs, traffic lights and the poles a lidar sees | `MAP` |
        | **map matching** | finding where a car is by turning and shifting what its sensors see until it fits a map best | `best_pose` |
        | pose | where a car is and which way it points: x, y and the heading in radians | `(x, y, heading)` |
        | fit error | for each point of a scan, the distance to the nearest landmark of the map; the mean of those distances | `fit_error` |
        """),
        L.watch_out("The street, the poles and the scan of this lesson are made up and flat, with seven poles. A real lidar gives a hundred thousand points or more per turn, in 3D, and a real car matches them with walls, curbs and the road itself. In navigation apps, map matching also means putting a GPS track on the nearest road of a map."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find where a car is with a lidar and an HD map:

    1. Start from a first guess: x and y from GPS, the heading from the compass or from the pose of a moment ago.
    2. Turn the points of the lidar by the guessed heading, then shift them by the guessed x and y: now they are on the map.
    3. For each point, find the distance to the nearest landmark of the map; the mean of those distances is the fit error.
    4. Try many guesses around the first one, and keep the one with the smallest fit error.
    5. Do it again for every new scan, starting from the last pose, and fuse the result with the other sensors.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 of the recipe, for a car that drives straight along the street, with heading 0, so that the points only have to be shifted. Its lidar sees two poles of the map. `_poles` holds where they stand on the map, `_scan` where the lidar sees them from the car, and `_guess` where GPS puts the car. `_seen` shifts the scan by the guess, and the cell prints how far each point lands from its pole, in x and y and as a distance. Run the cell.
    """)
    return


@app.cell
def example_shift():
    import numpy as np

    # two poles on the HD map in meters
    _poles = np.array([[10.0, 5.0], [14.0, -5.0]])
    # the same two poles as the lidar sees them
    _scan = np.array([[-8.0, 6.5], [-4.0, -3.5]])
    # GPS: the car is at x 18.5 and y -0.5 with heading 0
    _guess = np.array([18.5, -0.5])
    # the scan on the map if GPS is right
    _seen = _scan + _guess
    print(_seen - _poles)
    print(np.round(np.linalg.norm(_seen - _poles, axis=1), 2))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Both points land 0.5 m too far forward and 1 m too far to the left of their pole: the same for both, so the guess is off by just that much. The car stands at x 18.0 and y −1.5, in the right lane, while GPS put it on the line between the two lanes, 1.12 m away. Here the car drove straight, and you knew which pole each point belongs to. In the scan of the exercises, the car is turned a little, and nothing says which pole a point belongs to: exercise 1 adds the turn, exercise 2 takes the nearest pole, and exercise 3 tries many guesses.

    Below, you drag a guessed position over the street. The heading is already right, 0.1 radians, and the seven open circles are the scan of the exercises.
    """)
    return


@app.cell(hide_code=True)
def explore_place_cell():
    explore_place = L.plane("place", "x (m)", "y (m)", lambda _x, _y: C.place_frame(_x, _y, L.lang),
                            list(C.XS), list(C.YS), start=C.START_PLACE, role="",
                            task="Drag the guess until every open circle lies on a pole. Where is the car?")
    explore_place
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At x 18.0 and y −1.5, the points lie on average 0.03 m from the poles: the few centimeters left are the noise of the lidar. Half a meter away in any direction, the error is already about 0.5 m: the fit is sharp, far sharper than the 3.5 m by which the GPS guess was off. The heading matters as much: a turn of 0.1 radians moves a pole 20 m ahead by 2 m, so the far poles pin the heading down. Exercise 3 therefore tries turns as well.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_to_map():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The scan on the map

        `to_map(scan, pose)` gets the points of a scan as rows (x, y), seen from the car, and a pose `(x, y, heading)`, and should give the points on the map. The first line takes `x`, `y` and `heading` out of `pose`, and `R` is the rotation matrix of the heading, made of `np.cos` and `np.sin`. `turned` should turn every row, and the `return` line should shift the turned points to the place of the car. Replace the two `...`, with `np` where you need it. The check calls `to_map(SCAN, (20.5, 1.0, 0.2))`, the scan at the first guess `GUESS`, and tries five more. The picture shows where your function puts the scan.
        """),
        L.task("Fill in the two `...`, so `to_map` turns the scan by the heading and shifts it to the car."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_map():
    box_to_map = L.code_box("to_map", lines=7)
    box_to_map
    return (box_to_map,)


@app.cell(hide_code=True)
def check_to_map(box_to_map):
    result_to_map = L.check("to_map", box_to_map.value)
    result_to_map
    return (result_to_map,)


@app.cell(hide_code=True)
def hints_to_map():
    L.hints(
        "to_map",
        [
            "Step 2 of the recipe: first turn, then shift. With the points as rows, how did the coordinates lesson turn them all at once?",
            "`scan @ R.T` turns every row by the heading, and adding `np.array([x, y])` moves every row by the same x and y, with broadcasting.",
            "`turned = scan @ R.T`, and `return turned + ___`",
        ],
        why="`scan @ R.T` turns each point by the heading, as `R @ p` turns one point `p`, and `+ np.array([x, y])` then shifts every row to the place of the car on the map.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit_error():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far from the map

        `fit_error(points, landmarks)` gets points on the map and the landmarks of the map, both as rows (x, y), and should give the fit error: for each point the distance to the nearest landmark, and the mean of those distances. The loop takes one point `p` at a time; `gaps` should hold the distance from `p` to every landmark, with `np.linalg.norm` and `axis=1`, and `nearest` collects the smallest of them, which `.min()` gives. Replace the two `...`. The check calls `fit_error(AT_GUESS, MAP)`: `AT_GUESS` is the scan on the map at the first guess, what exercise 1 gives, and `MAP` the ten poles of the street. It tries five more. The picture draws around each point a circle as wide as the distance your function gives for it.
        """),
        L.task("Fill in the two `...`, so `fit_error` gives the mean distance to the nearest landmark."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit_error():
    box_fit_error = L.code_box("fit_error", lines=7)
    box_fit_error
    return (box_fit_error,)


@app.cell(hide_code=True)
def check_fit_error(box_fit_error):
    result_fit_error = L.check("fit_error", box_fit_error.value)
    result_fit_error
    return (result_fit_error,)


@app.cell(hide_code=True)
def hints_fit_error():
    L.hints(
        "fit_error",
        [
            "Step 3 of the recipe. `landmarks - p` subtracts the point from every landmark at once. How do you get the length of each row?",
            "`np.linalg.norm(landmarks - p, axis=1)` gives one distance per landmark. The nearest landmark is the one with the smallest distance, and `.min()` gives the smallest number of an array.",
            "`gaps = np.linalg.norm(landmarks - p, axis=1)`, and `nearest.append(___)`",
        ],
        why="For each point, `np.linalg.norm(landmarks - p, axis=1)` gives its distance to all ten poles, and `gaps.min()` the distance to the nearest; at the first guess, the mean of the seven is `3.62`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_best_pose():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The best guess

        `best_pose(scan, landmarks, guesses)` gets a scan, the landmarks of the map and a list of poses to try, and should give the pose at which the scan fits best. The loop takes one `pose` at a time, and `errors` should get the fit error of the scan put on the map at that pose; `to_map` and `fit_error` are the course's own versions of exercises 1 and 2. The `return` line should take the guess at the place of the smallest error, which `np.argmin` gives. Replace the two `...`. The check calls `best_pose(SCAN, MAP, GUESSES)`: `GUESSES` holds 845 poses, every half meter up to 3 m around the first guess, each way, with five headings. It tries four more. The picture shows the scan at the pose your function picks.
        """),
        L.task("Fill in the two `...`, so `best_pose` gives the guess with the smallest fit error."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best_pose():
    box_best_pose = L.code_box("best_pose", lines=6)
    box_best_pose
    return (box_best_pose,)


@app.cell(hide_code=True)
def check_best_pose(box_best_pose):
    result_best_pose = L.check("best_pose", box_best_pose.value)
    result_best_pose
    return (result_best_pose,)


@app.cell(hide_code=True)
def hints_best_pose():
    L.hints(
        "best_pose",
        [
            "Step 4 of the recipe. For one pose, how do you get the fit error? First put the scan on the map at that pose, then measure.",
            "`to_map(scan, pose)` puts the scan on the map, and `fit_error(..., landmarks)` measures how far it lies from the landmarks. `np.argmin(errors)` gives the place of the smallest error in the list.",
            "`errors.append(fit_error(to_map(scan, pose), landmarks))`, and `return guesses[___]`",
        ],
        why="Of the 845 guesses, `(18.0, -1.5, 0.1)` has the smallest fit error, 0.03 m; the next best are half a meter away, with about 0.5 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_light():
    mo.md(r"""
    ### Exercise 4. Which sensor
    """)
    return


@app.cell(hide_code=True)
def choice_light_cell():
    choice_light = L.choice(
        "light",
        question="The traffic light ahead of a self-driving car turns red. Which of its sensors sees that the light is red?",
        options={
            "right": "The camera",
            "lidar": "The lidar, since it measures to centimeters where the light hangs",
            "radar": "The radar, as it also works in fog",
        },
        correct="right",
        why={
            "right": "Only the camera sees color. The HD map tells the car where each traffic light hangs and for which lane it is, so the camera knows where to look.",
            "lidar": "Does a lidar see which color something has?",
            "radar": "Can a radar tell red from green?",
        },
    )
    choice_light
    return (choice_light,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In April 1991, Yang Chen and Gérard Medioni, and in February 1992, Paul Besl and Neil McKay, published ways to fit one set of measured points to another: take for each point the nearest point of the other set, as exercise 2 does, turn and shift to bring them closer, and repeat until the fit stops improving. Besl and McKay named their method iterative closest point. In 1999, Frank Dellaert, Dieter Fox, Wolfram Burgard and Sebastian Thrun described Monte Carlo localization, which follows many guesses of a robot's pose at once and keeps those that fit what the sensors see. In 2005, Stanley of Stanford won the DARPA Grand Challenge across the desert with five lidars on its roof, and in the Urban Challenge of 2007, five of the six cars that finished carried a spinning Velodyne lidar with 64 lasers. That year, Levinson, Montemerlo and Thrun pointed three lasers at the road, matched what they measured with a map of how brightly the road surface reflects infrared light, and found the place of their car to within about 10 cm.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Two noisy sensors know more than one: sensor fusion](/course/open/rob-sensor-fusion?lang=en) combined sensors that each err in their own way; here a lidar and an HD map together give the place of a car to within centimeters, where GPS alone is off by meters. [Cars without a driver: robotaxis today](/course/open/rob-robotaxis?lang=en) counted the crashes of robotaxis; finding their place on the map is one of the things those cars do ten times a second. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Drones: flying robots at work*, you compute how long a drone can fly on its battery and plan the lanes of a survey flight.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_light, result_best_pose, result_fit_error, result_to_map):
    L.wrap_up(result_to_map, result_fit_error, result_best_pose, choice_light)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
