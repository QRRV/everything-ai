# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-challenges. Route: course/route/lessen/robotica.yaml. Checks, the race logs, the results, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-challenges", "en")
    C = L.checks   # RACE_2004, RACE_2005, LIMIT, DRC_2015, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="A robot has a battery of 1,500 Wh and uses 300 W on average. How many hours does one battery last?",
        options={
            "right": "5 hours",
            "times": "450,000 hours: 1,500 times 300",
            "inverted": "0.2 hours: 300 / 1,500",
        },
        correct="right",
        why={
            "right": "Hours = Wh / W: 1,500 / 300 = 5 hours. In this lesson, you turn times into hours too: the hours, minutes and seconds a robot car needed for a race.",
            "times": "Does a battery last longer when the robot uses more watts? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
            "inverted": "Which goes on top: the energy in the battery, or the power the robot uses each hour? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="Figure states 5 hours on one battery for Figure 03, at peak performance. What kind of number is that?",
        options={
            "right": "A claim by the maker",
            "measured": "Hours measured in real shifts at a customer",
            "average": "The average of all Figure robots at work",
        },
        correct="right",
        why={
            "right": "The maker states it, for the best case. In this lesson, you see numbers that come from somewhere else: a competition, in which every team does the same task under the same rules, and the organizer measures them all.",
            "measured": "Who stated the 5 hours, and was it measured in a shift at a customer? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
            "average": "Did the maker count the hours of many robots at work, or state one number for the best case? See [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most numbers about robots come from their makers. A competition gives another kind of number: every team gets the same task under the same rules, and the organizer measures them all in the same way. In March 2004, 15 robot cars qualified for a race of 142 miles through the desert, from Barstow in California to Primm in Nevada, with a prize of 1 million dollars. None reached the finish: the farthest, Sandstorm of the Red Team of Carnegie Mellon University, drove 7.4 miles. In October 2005, five cars drove the whole course of 132 miles. In this lesson, you find the car that got farthest in a race log, keep the runs that count under the rules, and work out the place of a team when points count first and time second.

    **An everyday example.** In a running race, all runners run the same distance on the same track, and one clock times them all. That makes the times comparable: you can say who was fastest, and next year you can see whether the times got better. A runner who leaves the track does not count, however fast. A robot competition works the same way: one task, the same rules for every team, and one score.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="In 2004, the farthest car drove 7.4 of the 142 miles of the course. What share of the course is that?",
        options={
            "right": "About 5%",
            "half": "About half of it",
            "nineteen": "About 19%",
        },
        reveal="**About 5%.** 7.4 / 142 = 0.052. Sandstorm got stuck on a berm, and the car of Team ENSCO flipped over after 0.2 miles. Eighteen months later, in 2005, five cars drove the whole course.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A task, rules and a score.** A **robot competition** is a contest in which robots of different teams try the same task under the same rules, scored the same way. The task is concrete: drive 132 miles through the desert, score goals, find objects in a cave. The rules say what counts: a **time limit**, what a team may do by hand, how a tie is broken. The **score** says who wins. Since every team faces the same task, the results compare: between teams, and over the years.

        **The desert and the city.** DARPA, the research agency of the US Department of Defense, held its Grand Challenge on 13 March 2004: 142 miles within 10 hours. Of the 15 cars that qualified, none reached the finish, and the prize of 1 million dollars went to nobody. On 8 October 2005, over a course of 132 miles, five of the 23 cars that started reached the finish. Stanley of the Stanford Racing Team won 2 million dollars in 6 hours and 54 minutes; TerraMax of Oshkosh drove the whole course too, in about 12 hours and 51 minutes, over the limit. On 3 November 2007, the Urban Challenge put robot cars on the streets of a former air base in Victorville, California, among other cars, for about 60 miles within 6 hours: of the 11 finalists, 6 finished. Boss of Tartan Racing, from Carnegie Mellon, won 2 million dollars, and DARPA decided the winner by the time and by how the cars drove, judged from data and video.
        """),
        mo.Html(C.finished_html(L.lang)),
        mo.md(r"""
        **Points first, then time.** In the finals of the DARPA Robotics Challenge, on 5 and 6 June 2015, robots had 60 minutes for eight tasks at a mock disaster site: drive a car, get out, open a door, turn a valve, cut a hole in a wall, a surprise task, cross rubble, and climb stairs. Each task gave one point, and the ranking went by the points first and the time second. Three teams scored all eight points: DRC-HUBO of Team KAIST in 44 minutes and 28 seconds, the robot of Team IHMC Robotics in 50:26 and CHIMP of Tartan Rescue in 55:15. KAIST won 2 million dollars. In the final of the Subterranean Challenge, in September 2021 in the Louisville Mega Cavern in Kentucky, robots had an hour to find as many as they could of 40 objects. CERBERUS and CSIRO Data61 both scored 23 points; the tie went to the team that reached its last object sooner, and CERBERUS was 46 seconds earlier.

        **RoboCup.** The first RoboCup took place in August 1997 in Nagoya, Japan, with over 40 teams. Its goal is that by the middle of this century, a team of humanoid robots wins a soccer game under the rules of FIFA against the latest World Cup winners. Every year, teams play in leagues: small robots that see the field through a camera above it, robots of their own make in the Middle Size League, humanoid robots, and teams in simulation; there are leagues for rescue robots and robots at home too. RoboCup 2026 in Incheon, South Korea, had about 3,000 competitors from 45 countries. The gap is still wide: at RoboCup 2024 in Eindhoven, the winners of the Middle Size League, Tech United Eindhoven, played five RoboCup trustees, and the people won 5–2.
        """),
        mo.Html(C.robocup_html(L.lang)),
        mo.md(r"""
        **What a result shows.** A result shows where robots stand at the task of its competition, under its rules. Five cars that finish 132 miles of desert road have shown that they can drive that road on their own, without traffic; driving among other cars needed a new competition. The rules decide what counts: TerraMax drove the whole course, and its run did not count, since its time was over the limit.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robot competition** | a contest in which robots of different teams try the same task under the same rules, scored the same way | — |
        | **score** | the number a competition ranks by, such as tasks done or miles driven; on a tie, a second number decides, such as the time | `points` |
        | **time limit** | the time within which a run has to end to count | `limit` |
        """),
        L.watch_out("A result holds for the task and the rules of its competition. Five cars that finish a desert race have not yet shown that they can drive in a city."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read the results of a robot competition:

    1. Find the task and the rules: what counts as done, the time limit, and how a tie is broken.
    2. Write each time in one unit, such as hours: hours + minutes / 60 + seconds / 3600.
    3. Find who got farthest: go through the log and keep the best so far.
    4. Keep the runs the rules count: a run over the time limit does not count.
    5. Rank by the score: more points first, and among the same points, the shorter time.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, for the five cars that reached the finish in 2005. `_times` holds their times as hours, minutes and seconds, in the order they finished, and the `for` line takes each time apart into `_h`, `_m` and `_s`. A minute is 1/60 of an hour and a second 1/3600, so `_hours` is the time in hours. `_hours <= 10` says whether the car finished within the limit of 10 hours. It prints the time, the hours rounded to two decimals, and `True` or `False`. Run the cell.
    """)
    return


@app.cell
def example_times():
    _times = [(6, 53, 58), (7, 4, 50), (7, 14, 0), (7, 30, 16), (12, 51, 0)]
    for _h, _m, _s in _times:
        _hours = _h + _m / 60 + _s / 3600     # minutes and seconds as hours
        print(_h, _m, _s, round(_hours, 2), _hours <= 10)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Stanley needed 6.9 hours, and the next three cars between 7.08 and 7.5 hours. The 12.85 hours of TerraMax are over the limit of 10.

    Below, the slider sets the time limit of the race of 2005, from 6 to 13 hours: the cars within the limit count, and the fastest of them wins.
    """)
    return


@app.cell(hide_code=True)
def explore_limit_cell():
    explore_limit = L.explore("limit", "Time limit", lambda _v: C.limit_frame(_v, L.lang),
                              start=C.START_LIMIT, values=list(C.STOPS), role="",
                              task="Find the shortest time limit at which four of the five cars count.")
    explore_limit
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With a limit of 6 hours, no car counts, and nobody wins the prize, as in 2004; at 7 hours, only Stanley counts. From 8 hours on, four cars count, and TerraMax counts only with a limit of 13 hours. From 7 hours on, the winner stays the same: Stanley, the fastest. The time limit decides who counts, and a competition states it before the race, the same for every team.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_farthest():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The farthest car

        `farthest(log)` gets a race log as a list of pairs, such as `("Red Team", 7.4)` for a team whose car drove 7.4 miles, and should give the team that got farthest and its miles, as a pair. `best_team` starts as `None`, no team yet, and `best_miles` at -1, less than any car can drive, so the first car always beats it. The `for` line takes each pair apart into `team` and `miles`. Replace the two `...`: what the `miles` of a car have to beat, and what `best_miles` remembers when a car beats it. `return best_team, best_miles` then gives the pair. The check calls `farthest(RACE_2004)`: the nine cars of 2004 that drove some distance, from DARPA's report, in the order of the alphabet. It tries six other logs. The picture draws the miles of each car, with the car your function picks.
        """),
        L.task("Fill in the two `...`, so `farthest` gives the team that got farthest and its miles."),
    ])
    return


@app.cell(hide_code=True)
def exercise_farthest():
    box_farthest = L.code_box("farthest", lines=9)
    box_farthest
    return (box_farthest,)


@app.cell(hide_code=True)
def check_farthest(box_farthest):
    result_farthest = L.check("farthest", box_farthest.value)
    result_farthest
    return (result_farthest,)


@app.cell(hide_code=True)
def hints_farthest():
    L.hints(
        "farthest",
        [
            "Step 3 of the recipe. A car is the farthest so far when its miles are bigger than the miles of the farthest so far. Which name holds those?",
            "`best_miles` holds the miles of the farthest car so far: compare with it, and when a car beats it, `best_miles` takes the miles of that car.",
            "`if miles > best_miles:`, and `best_miles = ___`",
        ],
        why="`miles > best_miles` keeps the farthest so far, and `best_miles = miles` remembers its miles: the 7.4 of the Red Team beats every other car, and on a tie the first car stays ahead, since `>` needs more and not as much.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_counted():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Within the time limit

        `counted(log, limit)` gets a log of the cars that reached the finish, as pairs such as `("Gray Team", 7.5)` for a car that needed 7.5 hours, and a time limit in hours. It should give the list of the teams whose time is within the limit, in the order of the log. `teams` starts empty, and the `for` line takes each pair apart into `team` and `hours`. Replace the two `...`: what has to be at most `limit`, and what `teams.append(...)` adds. A time exactly at the limit counts, with `<=`. The check calls `counted(RACE_2005, 10)`: the five cars that reached the finish in 2005, with the times of the worked example, and the limit of 10 hours. It tries six other logs and limits. The picture draws the hours of each car, with the limit and your list.
        """),
        L.task("Fill in the two `...`, so `counted` lists the teams within the time limit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counted():
    box_counted = L.code_box("counted", lines=7)
    box_counted
    return (box_counted,)


@app.cell(hide_code=True)
def check_counted(box_counted):
    result_counted = L.check("counted", box_counted.value)
    result_counted
    return (result_counted,)


@app.cell(hide_code=True)
def hints_counted():
    L.hints(
        "counted",
        [
            "Step 4 of the recipe. Which number of a car has to be within the limit: its hours, or its name? And what goes on the list?",
            "`hours <= limit` holds for a car within the limit, exactly at the limit included. The list holds the names of the teams.",
            "`if hours <= limit:`, and `teams.append(___)`",
        ],
        why="`hours <= limit` keeps the cars within the 10 hours, and `teams.append(team)` puts their names on the list: four teams count, and Team TerraMax, with 12.85 hours, does not.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Points first, then time

        `place(points, minutes, results)` gets the points and the minutes of a run, and the results of a competition as a list of triples, such as `("Team KAIST", 8, 44.47)` for a team with 8 points in 44.47 minutes. It should give the place of the run: 1 plus the number of teams ahead of it. A team is ahead with more points, or with the same points and fewer minutes. `ahead` starts at 0, and the `for` line takes each triple apart into `team`, `p` and `m`. The first `if` line counts a team with more points, and the second a team with the same points and a shorter time: `and` holds only when both comparisons hold. Replace the two `...`: what `p` has to be bigger than, and what `m` has to be smaller than. `return ahead + 1` then gives the place. The check calls `place(8, 55.25, DRC_2015)`: the run of Tartan Rescue, 8 points in 55 minutes and 15 seconds, among the three teams of 2015 with all 8 points. It tries six other runs and results. The picture draws the three teams by their minutes, with the place your function gives.
        """),
        L.task("Fill in the two `...`, so `place` gives the place of a run, with points first and time second."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=9)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "Step 5 of the recipe. A team goes ahead with more points than the run. With the same points, when is a team ahead: with fewer minutes, or with more?",
            "`p > points` counts the teams with more points. With the same points, the shorter time wins: `m < minutes`, and a team with the same time is not ahead.",
            "`if p > points:`, and `if p == points and m < ___:`",
        ],
        why="`p > points` counts no team, since all three have 8 points, and `m < minutes` counts KAIST and IHMC, which were faster than 55.25 minutes: 2 teams ahead, place 3.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shows():
    mo.md(r"""
    ### Exercise 4. What a result shows
    """)
    return


@app.cell(hide_code=True)
def choice_shows_cell():
    choice_shows = L.choice(
        "shows",
        question="Five cars reached the finish of the desert race of 2005. What did that show?",
        options={
            "right": "Robot cars could drive one desert course on their own",
            "city": "Robot cars were ready for city traffic, with other cars on the road",
            "most": "Most of the 23 cars that started could drive the course",
        },
        correct="right",
        why={
            "right": "The race showed one task under one set of rules: 132 miles of desert road, without other traffic. To test driving among other cars, DARPA held a new race in 2007, the Urban Challenge, and 6 of its 11 finalists finished. A competition shows where robots stand at its own task, and the next competition raises the bar.",
            "city": "Were there other cars on the road in the desert race, with crossings and traffic rules?",
            "most": "How many of the 23 cars that started reached the finish?",
        },
    )
    choice_shows
    return (choice_shows,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    Prizes for a clear task are older than robots. In 1714, the British Parliament offered 20,000 pounds for a way to find the longitude of a ship at sea, and in 1919, a prize of 25,000 dollars was offered for a nonstop flight between New York and Paris. In 1999, a report of the US National Academy of Engineering advised limited experiments with such prizes. DARPA held its Grand Challenge in 2004, and a report for the US Congress of 2009 lists the DARPA challenges among the prizes of the government. The idea of robot soccer took shape in 1992 and 1993, and the first RoboCup took place in Nagoya in August 1997, together with the AI conference IJCAI-97. Amazon held a Picking Challenge at the robotics conference ICRA in Seattle in May 2015: 26 teams had 20 minutes to pick 12 items from a shelf, and Team RBO of the Technical University of Berlin won with 10 right items and one wrong. In 2022, the team NimbRo of the University of Bonn won the ANA Avatar XPRIZE of 5 million dollars, with a robot that a person steers from a distance.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** Most numbers about the robots of [Humanoid robots: the machines and the reality](/course/open/rob-humanoids?lang=en) come from their makers; a competition measures every team on the same task, under the same rules. The robots of the DARPA Robotics Challenge of 2015 drove a car and climbed stairs at a mock disaster site, the kind of work a humanoid robot is built for. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Distance, gaze and looks: robots among people*, you see what distance people expect a robot to keep, and where they expect it to look.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_shows, result_counted, result_farthest, result_place):
    L.wrap_up(result_farthest, result_counted, result_place, choice_shows)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
