# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-predictive-policing. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-predictive-policing", "en")
    C = L.checks   # pai, recorded and patrol, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_false():
    quick_false = L.choice(
        "quick-false",
        question="At a match, a camera scans 200,000 faces, and 100 of them belong to people on the watchlist. With a false match rate of 1 in 1,000, what does `false_matches(200000, 100, 0.001)` give?",
        options={
            "true": "`200`",
            "right": "`199.9`: one in a thousand of the other faces",
            "rest": "`100`",
            "large": "`200`, as `false_matches` takes one in a thousand of all 200,000 faces the camera scans, the faces of the people on the watchlist among them",
        },
        correct="right",
        why={
            "right": "Right: the 199,900 faces of people who are not on the watchlist give one false match in a thousand, about 200 false alerts, twice as many as the faces the camera looks for. Who checks each alert before the police act?",
            "true": "`200` is one in a thousand of all faces. Can the face of a person on the watchlist give a false match? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
            "rest": "`100` is the number of faces on the watchlist. How many of the other faces does the system match by mistake? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
            "large": "Only the faces of people who are not on the watchlist can give a false match. How many of those faces does the camera scan? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
        },
    )
    quick_false
    return (quick_false,)


@app.cell(hide_code=True)
def quick_check_creep():
    quick_creep = L.choice(
        "quick-creep",
        question="Data collected to trace contacts is used four times: three times to trace contacts, and once in a murder case. What does `creep(\"tracing\", [\"tracing\", \"tracing\", \"murder\", \"tracing\"])` give?",
        options={
            "true": "`0.75`",
            "right": "`0.25`: one of the four uses is not the purpose",
            "none": "`1`",
            "large": "`0.75`, as `creep` gives the share of the uses that trace contacts, three of the four, the purpose for which the data was collected",
        },
        correct="right",
        why={
            "right": "Right: one of the four uses is not tracing contacts, a quarter. What did Singapore do in February 2021 to limit such use?",
            "true": "`0.75` is the share of the uses that trace contacts, the purpose. Which uses does `creep` count? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
            "none": "`1` would mean that no use traces contacts. How many of the four uses differ from the purpose? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
            "large": "`creep` counts the uses that differ from the purpose, and not the uses that are the purpose. How many of the four differ? See [Surveillance and face recognition](/course/open/soc-surveillance?lang=en).",
        },
    )
    quick_creep
    return (quick_creep,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Surveillance and face recognition](/course/open/soc-surveillance?lang=en), you saw that cameras that scan a whole crowd give many false alerts, and that systems drift from the purpose they were set up for. This lesson looks at software that does not watch people, but forecasts where crime will happen, or who will commit it, so that the police can send their patrols there. Such a forecast sounds neutral: it only follows the data. But which data, collected by whom, and how do you check whether a forecast was any good? Then you work it out yourself: the index that compares what a forecast finds with the size of the area it marks, how many crimes end up in the records with and without a patrol, and how a small lead in the records grows when the police follow them.

    **An everyday example.** A supermarket puts its one security guard each day in the aisle where the most thefts were recorded the day before. The guard catches thieves in that aisle, so it keeps the most recorded thefts, and the guard stays there. In the other aisles, thefts go on unseen. Does the aisle with the most recorded thefts have the most thefts?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_plainfield = L.guess(
        "plainfield",
        question="In 2018, the software of Geolitica, then still called PredPol, made 23,631 forecasts for the police of Plainfield, a town in New Jersey: each forecast a small box on the map where a crime was likely during a shift. Journalists of The Markup checked them against the crimes reported to the police. About what share of the forecasts lined up with a crime of the predicted kind? Answer before you read on.",
        options={
            "few": "About half",
            "tenth": "About one in ten",
            "right": "Less than one in a hundred",
            "none": "About a third, as the boxes went where most crimes had been reported before, so most shifts would see a crime in at least one of the boxes",
        },
        reveal="**Less than one in a hundred.** The Markup wrote: \"Fewer than 100 of the predictions lined up with a crime in the predicted category, that was also later reported to police.\" Each box covered only a small part of the town, so a low share alone does not show that the forecasts were useless. Below, you see an index that takes the size of the area into account, and why the records themselves are part of the problem.",
    )
    guess_plainfield
    return (guess_plainfield,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Forecasting crime.** **Predictive policing** is using data and algorithms to predict where crime will happen or who will commit it, so that police can deploy their people accordingly. Some systems forecast places and times; others forecast persons. PredPol was created in 2010; in the words of The Markup, it "ingests data from crime incident reports", and each forecast was a box of about 500 by 500 feet, about 150 meters, for one of the four shifts of a day. In 2011, the Los Angeles Police Department "became one of the program's early adopters", and in 2021 the company took the name Geolitica. In the Netherlands, the police used the Crime Anticipation System (CAS) from October 2015: it split the area of a police team into squares of 125 by 125 meters, to forecast the amount of crime in a neighborhood, from police records based on reports by citizens.

        **Checking a forecast.** How do you know whether a forecast was any good? The Markup, a news site, checked "23,631 predictions generated by Geolitica" for the police of Plainfield, from 25 February to 18 December 2018. A forecast counted as a success when a crime of its kind was reported in its box during its shift. "Fewer than 100 of the predictions lined up with a crime in the predicted category, that was also later reported to police.", so "the success rate was less than half a percent." For robberies and aggravated assaults, it was 0.6 percent, and for burglaries 0.1 percent. A captain of the Plainfield police, David Guarino, said: "I don't believe we really used it that often, if at all." Yet a low success rate alone says little: a box covers a small part of the town, and a forecast that marked the whole town would always succeed.

        **The prediction accuracy index.** In a paper of 2008, Chainey, Tompson and Uhlig tested maps of crime hot spots on data of Camden and Islington, in London, and introduced the **prediction accuracy index** (PAI): the share of the crimes that fell in the areas a forecast marked, divided by the share of the study area that those areas cover. "Finding 100% of future events in 100% of the area would give a PAI value of 1.", and "Finding 25% of future crime events in 50% of the study area would return a PAI value of 0.5"; 80% of the crimes in 40% of the area gives 2. An index above 1 means that the forecast finds more crime than the size of its area would give on average; below 1, it does worse than squares picked at random.

        **What the records show.** A forecast learns from recorded crime, and is checked against recorded crime. Many crimes only end up in the records when someone reports them, or when the police see them; drug use, for example, is rarely reported. Lum and Isaac compared the drug crimes in the records of the police of Oakland, California, of 2010 with estimates of drug use from the National Survey on Drug Use and Health of 2011. In the words of Science News: "In this public health-based map, drug use is widely distributed across the city." An algorithm for forecasts, fed with the records, would have sent the police to Black residents at about twice the rate of white residents, while the estimates of drug use were about even across races.

        **A loop that runs away.** When a forecast sends the police to the same places, the police record more crime there, and the next forecast learns from those records. Ensign and others described it in 2018: "Discovered crime data (e.g., arrest counts) are used to help update the model, and the process is repeated." Such a feedback loop can run away, "where police are repeatedly sent back to the same neighborhoods regardless of the true crime rate".

        **Systems that stopped.** In March 2019, an internal audit of the police of Los Angeles found "insufficient data to determine if PredPol software helped reduce crime." In April 2020, the department let "its nine-year agreement with PredPol expire.", and named the costs during the coronavirus pandemic as the reason. Santa Cruz, in California, had stopped in 2017, and on 23 June 2020 its city council banned predictive policing unanimously; its police chief, Andy Mills, said that it "has been shown over time to put officers in conflict with communities rather than working with communities." Geolitica ceased operations at the end of 2023. The Dutch police stopped with the CAS on 1 December 2025: its operational added value was unclear, and clear goals and measurable criteria for success were missing. In its report of 18 May 2022, the Netherlands Court of Audit had found that the CAS did not meet basic requirements; among other things, a check for possible bias was missing.

        **What the AI Act says.** Since 2 February 2025, point (d) of Article 5(1) of the AI Act forbids AI systems "for making risk assessments of natural persons in order to assess or predict the risk of a natural person" "committing a criminal offence, based solely on the profiling of a natural person" "or on assessing their personality traits and characteristics". The ban does not cover systems that "support the human assessment of the involvement of a person" "in a criminal activity, which is already based on objective and verifiable facts". By the guidelines of the European Commission, "Location-based crime prediction without individual profiling" falls outside the ban; as the Future of Privacy Forum writes, "it does not entirely prohibit crime prediction or forecasting AI technologies". A forecast of places, as PredPol and the CAS made, is not forbidden by this point.

        **What it means.** When a police force plans software that forecasts crime, five questions help: does it forecast places or persons, and from what data; which crimes reach those records, and which stay out; how was it checked, with an index that takes the size of the area into account, and against crimes that the patrols did not find themselves; what do the police do with a forecast, and does that change the next records; and were there clear goals, measured before and after?

        **From data to code.** `pai(hits, crimes, area, total)` gives the prediction accuracy index of a forecast: `hits` of the `crimes` fell in the marked squares, which are `area` of all `total` squares. `recorded(crimes, patrolled, reported, seen)` gives how many of the crimes in a district end up in the records. `patrol(a, b, days, found)` gives the recorded crime of two districts after the police patrol, each day, the district with the most recorded crime.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the forecasts for Plainfield as one bar: fewer than 100 of the 23,631 lined up with a crime. In the middle, the prediction accuracy index of three examples of Chainey, Tompson and Uhlig. At the bottom, three systems of forecasts from start to stop.

        **The data in code.** `C.FORECASTS` holds five made-up forecasts, each as a list of `hits`, `crimes`, `area` and `total`, such as `[25, 100, 100, 200]`: the first example of Chainey and others, in squares. `C.DISTRICTS` holds five made-up districts, each as a list of the crimes, whether police patrol, and the two shares, such as `[40, True, 0.5, 0.3]`. `C.START` holds the recorded crimes of two made-up districts A and B at the start, `(10, 12)`, and `C.PLAINFIELD` holds the number of forecasts for Plainfield and the bound on the ones that lined up, `(23631, 100)`. `C.pai`, `C.recorded` and `C.patrol` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **predictive policing** | pri-DIK-tiv puh-LEES-ing | using data and algorithms to predict where crime will happen or who will commit it, so that police can deploy their people accordingly | `C.PLAINFIELD` |
        | **prediction accuracy index** | pri-DIK-shun AK-yuh-ruh-see IN-deks | the share of the crimes in the areas a forecast marks, divided by the share of the area that those areas cover; 1 means as much crime as area | `C.pai` |
        """),
        L.watch_out("This lesson is not legal advice. It gives the rules in short, as they stood on 4 December 2026, and leaves out much of what lawyers weigh."),
        L.watch_out("A forecast checked against recorded crime is checked against records it helped to make: where the police look, they find more."),
        L.watch_out("A low success rate says little by itself: a forecast that marks a tiny area misses most crimes, and one that marks the whole city finds them all. The index compares both shares."),
        L.watch_out("The AI Act forbids forecasts about persons from a profile alone; a forecast of places falls outside that ban, which does not make it accurate or fair."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge software that forecasts crime:

        1. Find out what it forecasts: places and times, or persons, and what the police do with each forecast.
        2. Ask which data it learns from, and which crimes reach those records: reported by people, or found by patrols.
        3. Ask how it was checked: with an index that takes the size of the marked area into account, such as the PAI.
        4. Ask whether the checks used crimes that the patrols did not find themselves.
        5. Ask whether the forecasts send the police back to the same places, and what breaks that loop.
        6. Ask which goals were set and measured, before and after, and who decides to stop.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is the index of a forecast that finds 30 of 120 crimes in 10 of the 400 squares of a city? How many crimes end up in the records of a district with 40 crimes and a patrol, where people report a share of 0.5 and the patrols find an extra share of 0.3? And where do the recorded crimes of the two made-up districts stand after 30 days, with 1 crime a day? The cell shows `C.pai(30, 120, 10, 400)`, `C.recorded(40, True, 0.5, 0.3)` and `C.patrol(10, 12, 30, 1)`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.pai(30, 120, 10, 400))
    print(C.recorded(40, True, 0.5, 0.3))
    print(C.patrol(10, 12, 30, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `10.0`: the forecast finds a quarter of the crimes in a fortieth of the city, ten times what the size of its area would give. `32.0`: with a patrol, 32 of the 40 crimes end up in the records; without a patrol, it would be 20. `[10, 42]`: after 30 days, district B has 42 recorded crimes and A still 10, while the true crime is the same in both. In Exercise 1, you write `pai`; in Exercise 2, `recorded`; and in Exercise 3, `patrol`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_pai():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How good is a forecast?

        `pai(hits, crimes, area, total)` gives the prediction accuracy index of a forecast. `hits` is the number of crimes that fell in the squares the forecast marked, `crimes` the number of all crimes in the city, `area` the number of marked squares and `total` the number of all squares. `found` is the share of the crimes in the marked squares, and `covered` the share of the city that those squares cover. Replace the `...` with the index: `/` divides one number by another.

        The check calls `pai(25, 100, 100, 200)`, which should give `0.5`. Then `pai(80, 100, 80, 200)`, which should give `2`. Then more forecasts, with a forecast that finds no crime at all such as `pai(0, 50, 5, 100)` among them.
        """),
        L.task("Make the function divide the share of the crimes by the share of the area."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pai():
    box_pai = L.code_box("pai", lines=5)
    box_pai
    return (box_pai,)


@app.cell(hide_code=True)
def check_pai(box_pai):
    result_pai = L.check("pai", box_pai.value)
    result_pai
    return (result_pai,)


@app.cell(hide_code=True)
def hints_pai():
    L.hints(
        "pai",
        [
            "The index compares two shares: `found`, the share of the crimes in the marked squares, and `covered`, the share of the city that those squares cover. Which of the two goes on top, so that many crimes in a small area give a high number?",
            "Check by hand: in `pai(25, 100, 100, 200)`, the forecast finds 25 of 100 crimes, a share of 0.25, in 100 of 200 squares, a share of 0.5; 0.25 divided by 0.5 gives `0.5`. A hidden case is `pai(7, 21, 25, 100)`: a third of the crimes in a quarter of the squares, so about `1.3333`.",
            "`    return found / ___`",
        ],
        why="`found / covered` divides the share of the crimes by the share of the area: 1 when both are the same, and above 1 when the forecast finds more crime than its area would give.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recorded():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What ends up in the records?

        `recorded(crimes, patrolled, reported, seen)` gives how many of the crimes in a district end up in the records of the police. `crimes` is the number of crimes that happen, `patrolled` is `True` when police patrol the district, `reported` is the share of the crimes that people report, and `seen` the extra share of all crimes that patrols find and nobody reports. `share` starts as `reported`; inside `if patrolled:`, it should become the share with a patrol. Replace the `...` with that share: `+` adds two numbers.

        The check calls `recorded(100, False, 0.5, 0.3)`, which should give `50`. Then `recorded(100, True, 0.5, 0.3)`, which should give `80`. Then more districts, with drug crime that nobody reports such as `recorded(40, True, 0.0, 0.6)` among them.
        """),
        L.task("Make `share` hold the reported share and the share that the patrols find, where police patrol."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recorded():
    box_recorded = L.code_box("recorded", lines=6)
    box_recorded
    return (box_recorded,)


@app.cell(hide_code=True)
def check_recorded(box_recorded):
    result_recorded = L.check("recorded", box_recorded.value)
    result_recorded
    return (result_recorded,)


@app.cell(hide_code=True)
def hints_recorded():
    L.hints(
        "recorded",
        [
            "Where police patrol, `share` should hold the crimes that people report, a share `reported`, and on top of those the crimes that patrols find, a share `seen`. How do you put two shares together?",
            "Check by hand: in `recorded(100, True, 0.5, 0.3)`, people report half of the 100 crimes, and the patrols find another 30, so it should give `80`. A hidden case is `recorded(40, True, 0.0, 0.6)`: nobody reports, and the patrols find 60 percent of 40 crimes, `24`.",
            "`        share = reported + ___`",
        ],
        why="`reported + seen` is the share with a patrol: the crimes that people report, and the crimes that the patrols find on top.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_patrol():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Where do the patrols go?

        `patrol(a, b, days, found)` follows two districts with the same true crime. `a` and `b` are the numbers of recorded crimes in district A and district B at the start. Each day, the police patrol the district with the most recorded crime, and record `found` more crimes there; in the other district, those crimes stay out of the records. The loop runs once for each of the `days` days: `for day in range(days):`. When the two districts have the same recorded crime, the patrol goes to A. Replace the `...` with the test that holds when A has at least as much recorded crime as B: `>=` holds when the left number is at least the right one.

        The check calls `patrol(12, 10, 5, 2)`, which should give `[22, 10]`. Then `patrol(10, 12, 5, 2)`, which should give `[10, 22]`. Then more districts, with a tie such as `patrol(10, 10, 4, 1)` among them.
        """),
        L.task("Make the test after `if` hold when `a` is at least `b`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_patrol():
    box_patrol = L.code_box("patrol", lines=8)
    box_patrol
    return (box_patrol,)


@app.cell(hide_code=True)
def check_patrol(box_patrol):
    result_patrol = L.check("patrol", box_patrol.value)
    result_patrol
    return (result_patrol,)


@app.cell(hide_code=True)
def hints_patrol():
    L.hints(
        "patrol",
        [
            "Each day, the patrol goes to A when `a` is at least as large as `b`, a tie included. Which comparison holds for at least as large?",
            "Check by hand: in `patrol(12, 10, 5, 2)`, A leads, so every patrol goes to A: 12 plus 5 times 2 gives `[22, 10]`. A hidden case is `patrol(10, 10, 4, 1)`: the tie sends the first patrol to A, and from then on A leads, so `[14, 10]`.",
            "`        if a >= ___:`",
        ],
        why="`a >= b` sends the patrol to A when A has at least as much recorded crime; the district that leads in the records gets every patrol, and its lead only grows.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. A score for every person

    A police force in the EU wants software that gives every person in its files a score for the risk of committing a crime, computed from age, neighborhood, family and friends, so that officers can visit the people with the highest scores. The seller says the scores are accurate in tests, and that an officer looks at each score before a visit.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What does the AI Act say about this software?",
        options={
            "tests": "It is allowed, as long as the scores are accurate in tests",
            "right": "It is forbidden: it predicts from a profile alone whether a person will commit a crime, and an officer who looks at the score does not change that",
            "approve": "It is allowed, as an officer looks at each score before a visit",
            "tool": "It is allowed, as the AI Act only deals with forecasts of places, such as the boxes of PredPol and the squares of the CAS, and leaves every forecast about a person to the police and the national law of each country of the EU",
        },
        correct="right",
        why={
            "right": "Right: point (d) of Article 5(1) forbids risk assessments of persons based solely on profiling or on personality traits, and the exception covers only support for a human assessment that is already based on objective and verifiable facts about a crime. What facts would the police need before such software could help?",
            "tests": "Accuracy does not lift the ban: point (d) forbids predicting crime from a profile alone, however well the scores do in tests. What are these scores computed from?",
            "approve": "The exception is for a human assessment that is already based on objective and verifiable facts directly linked to a crime. Is a look at a score such an assessment?",
            "tool": "It is the other way around: the ban is about forecasts of persons, and forecasts of places fall outside it. Which kind does this software make?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Surveillance and face recognition](/course/open/soc-surveillance?lang=en), you saw cameras that watch a whole crowd. Here, you saw software that forecasts where crime will happen: the forecasts for Plainfield rarely lined up with a crime, the records a forecast learns from depend on where the police already look, and several police forces stopped. Your `pai` showed that a forecast can score 0.5, worse than squares picked at random, or almost 17. Your `recorded` showed that a district with 40 crimes and a patrol records 32, more than a district with 60 crimes and none. And your `patrol` showed how a lead of 2 recorded crimes grew to 32 in 30 days, while the true crime stayed the same. Next on the route of this domain comes *The digital welfare state*: what happens when decisions on benefits, taxes and permits move from people at desks to systems.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_pai, result_patrol, result_recorded):
    L.wrap_up(result_pai, result_recorded, result_patrol, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
