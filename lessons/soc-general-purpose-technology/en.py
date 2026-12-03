# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-general-purpose-technology. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-general-purpose-technology", "en")
    C = L.checks   # first_year, era_growth and j_curve, the made-up shares, index and plans, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en) and [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tasks():
    quick_tasks = L.choice(
        "quick-tasks",
        question="AI helps a made-up translator translate first drafts twice as fast, and the translator still checks and finishes every draft. In the words of the task-based view, what is this?",
        options={
            "automation": "Automation, since AI does part of the work",
            "right": "Augmentation: the translator keeps the task, and AI makes it faster",
            "neither": "Neither, since no task disappears",
            "job": "Automation of the whole job, since a translator who drafts twice as fast is soon not needed for any task at all",
        },
        correct="right",
        why={
            "right": "Right: with augmentation, people keep a task and a technology helps them do it faster or better; with automation, a machine takes the task over. Where could the freed hours of the translator go?",
            "automation": "AI does part of the work, but the translator keeps the task and finishes every draft. Which word fits a task that people keep? See [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en).",
            "neither": "No task disappears, but one gets twice as fast, and that has a name of its own. Which one? See [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en).",
            "job": "One task gets faster; the other tasks of the job, such as talking with clients, stay. What does the task-based view look at? See [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en).",
        },
    )
    quick_tasks
    return (quick_tasks,)


@app.cell(hide_code=True)
def quick_check_plot():
    quick_plot = L.choice(
        "quick-plot",
        question="What does `plt.plot([1899, 1923], [4, 53])` draw?",
        options={
            "flip": "A line from (4, 1899) to (53, 1923)",
            "bars": "Two bars, 1899 and 1923 high",
            "right": "A line from the point (1899, 4) to the point (1923, 53)",
            "four": "Four separate points, one for each of the four numbers in the two lists, without a line between them",
        },
        correct="right",
        why={
            "right": "Right: `plt.plot` takes the x values first, here the years along the bottom, then the y values, and joins the points with a line. In the worked example, it draws the made-up share of electric motors. Which list would you make longer to add the year 1927?",
            "flip": "`plt.plot` takes the x values first, then the y values. Which list goes along the bottom? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
            "bars": "Bars come from `plt.bar`; `plt.plot` draws something else. Which kind of chart joins points with a line? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
            "four": "`plt.plot` pairs the first list with the second, one point for each pair, and joins the points with a line. How many pairs are there? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
        },
    )
    quick_plot
    return (quick_plot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en), you looked at what AI does to the tasks of one job. But when does a new technology show in the numbers of a whole economy? The steam engine, electricity and the computer changed almost every kind of work, yet each took decades before it raised the productivity that economists measure. With [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en) and the functions you know, you find the year a technology reached a level of use, work out how fast productivity grew in each era, and model why it can first dip and then rise.

    **An everyday example.** A café switches to a new ordering system. In the first weeks, it serves fewer customers per hour than before: the staff learn the system, and the café changes how orders go from the counter to the kitchen. Months later, it serves more customers per hour than ever. The new system needed new ways of working before it paid off.
    """)
    return


@app.cell(hide_code=True)
def predict_half():
    guess_half = L.guess(
        "half",
        question="In 1899, electric motors drove under 5 percent of the machinery in factories in the United States. When did they drive just over half? Answer before you read on.",
        options={
            "soon": "Around 1905, within a few years",
            "right": "In the early 1920s",
            "late": "Around 1950, after the Second World War",
            "never": "Never, since steam engines stayed cheaper for factories, all the way up to today",
        },
        reveal="**In the early 1920s.** The economic historian Paul David found that electric motors drove under 5 percent of factory machinery in 1899, and only slightly more than half in the early 1920s, four decades after the first central power station. In Exercise 1, `first_year` finds the year in which a share first reaches a level.",
    )
    guess_half
    return (guess_half,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **General-purpose technologies.** Some technologies change almost every industry. In 1992, the economists Timothy Bresnahan and Manuel Trajtenberg wrote that whole eras of growth are driven by "a few key technologies, which we call General Purpose Technologies (GPT's)". Such a technology is "characterized by pervasiveness (they are used as inputs by many downstream sectors)": it is used almost everywhere. It has an "inherent potential for technical improvements": it keeps getting better. And it has "innovational complementarities": its improvements make inventions in the industries that use it pay off more. Their examples: "Thus the steam engine and the electric motor may have played such a role in the past". The computer is often added, and in 2017, Erik Brynjolfsson, Daniel Rock and Chad Syverson counted AI among them as well.

        **Everywhere but in the statistics.** Productivity is output per hour worked: how much an economy makes with one hour of work. In the 1980s, computers spread through offices, but they hardly showed in the numbers. On 12 July 1987, the economist Robert Solow wrote in the New York Times Book Review: "You can see the computer age everywhere but in the productivity statistics." That puzzle, a technology everywhere and yet slow growth of productivity, is called the Solow paradox, or the **productivity paradox**.

        **The dynamo.** In 1990, the economic historian Paul David looked back at electricity. In 1899 in the United States, electric motors "represented less than 5 percent of factory mechanical drive", the power that turned the machines. Electricity did little for the growth of productivity in factories before the early 1920s: "At that time only slightly more than half of factory mechanical drive capacity had been electrified." And "This was four decades after the first central power station opened for business." David argues that the gain came once factories were rebuilt around electricity, with a motor at each machine, new layouts and new ways of working. Steam was slow too: Nicholas Crafts found in 2004 that in Britain "steam contributed little to growth before 1830" and "had its peak impact about a hundred years after Watt's famous invention."

        **Lags and the J-curve.** In 2017, Brynjolfsson, Rock and Syverson noted that "measured productivity growth has declined by half over the past decade", while AI kept getting better. Of the explanations they weighed, they wrote: "we argue that lags have likely been the biggest contributor to the paradox." Like the dynamo, AI needs other changes first: "their full effects won't be realized until waves of complementary innovations are developed and implemented." Firms have to reorganize, train people and invent new ways of working: "The required adjustment costs, organizational changes, and new skills can be modeled as a kind of intangible capital." Intangible capital is what a firm builds without a physical form, such as new processes and know-how. In 2021, they added: "These investments are often intangible and poorly measured in national accounts." While firms put work into such investments, measured output falls behind what they really make; once the investments pay off, measured productivity rises faster. First a dip, then a rise: "We call this phenomenon the Productivity J-curve." For computer hardware and software in the United States, correcting for these investments "yields a TFP level that is 15.9 percent higher than official measures by the end of 2017." TFP, total factor productivity, measures how much an economy makes with all its work and machines together.

        **From history to code.** The course turns these ideas into three functions on made-up data. `first_year` finds the first year in which a share of use reaches a level, such as half: how long a technology took to spread. `era_growth` works out how fast a productivity index grew per year in an era, so that you can compare eras, as Solow and David did. And `j_curve` models a firm that puts part of its work into reorganizing: that work makes nothing the statistics count, but each year of it raises output in all the years after.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** On top, the made-up share of factory drive by electric motors, drawn through the two numbers of Paul David: under 5 percent in 1899, and just over half in the early 1920s. The line passes half in 1923, 24 years after 1899. Below, the measured productivity of the made-up firm with the plan `"steady"`, year by year: it dips to 85 in year 3 while the firm reorganizes, is back above 100 in year 5, and ends at 130. That shape is the J-curve.

        **The data in code.** `C.YEARS` holds the years from 1899 to 1927, four years apart, and `C.ELECTRIC` the made-up share of factory drive by electric motors in each of those years, in percent. `C.COMPUTER_YEARS` and `C.COMPUTERS` do the same for a made-up share of workers who use a computer at work, from 1975 to 2005. `C.INDEX` is a dict with a made-up productivity index, output per hour worked with 1950 set to 100, such as `C.INDEX[1973]`, which is `160`. `C.PLANS` holds the plans of three made-up firms, `"steady"`, `"big"` and `"none"`: for each of 8 years, the share of the work that goes into reorganizing, such as `C.PLANS["big"]`, which is `[0.0, 0.3, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0]`. `C.PAYOFF` is `50`, the payoff in the pictures.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **general-purpose technology** | JEN-ruhl PUR-pus tek-NOL-uh-jee | a technology used in almost every industry, that keeps getting better and makes new inventions pay off, such as the steam engine, electricity and the computer | |
        | **productivity** | proh-duk-TIV-ih-tee | output per hour worked: how much is made with one hour of work | `C.INDEX` |
        | **index** | IN-deks | a number that shows a change against a starting year, here set to 100 | `C.INDEX[1950]` |
        | **Solow paradox** | SOH-loh PAIR-uh-doks | a technology is everywhere, but productivity grows slowly: the gain comes years later | |
        | **lag** | LAG | the time between a technology spreading and its gain showing in the numbers | |
        | **complementary innovation** | kom-pluh-MEN-tuh-ree in-uh-VAY-shun | a change a technology needs before it pays off, such as a new layout, new skills or a new way of working | |
        | **intangible capital** | in-TAN-juh-bul KAP-ih-tl | what a firm builds without a physical form, such as new processes, training and know-how, which statistics count poorly | `C.PLANS` |
        | **productivity J-curve** | proh-duk-TIV-ih-tee JAY-kurv | measured productivity first dips while firms invest in intangible capital, then rises above where it was | `j_curve` |
        """),
        L.watch_out("The shares of electric motors and computers, the index and the firms are made up by the course: the line of electric motors goes through David's two numbers, and the rest shows the ideas of the sources, not their measurements. The growth per year of `era_growth` is a simple average, the growth of the era divided by its years; economists usually let growth build on itself year after year, which gives a slightly smaller number."),
        L.watch_out("Economists shorten general-purpose technology to GPT, the same three letters as in ChatGPT, where they mean something else. This course writes the term out in full to keep the two apart."),
        L.watch_out("A J-curve is not a promise. The model shows why a dip can come before a gain; whether the gain comes depends on whether the technology and the reorganizing work. A dip alone proves nothing either way, and the history of steam and electricity does not prove what AI will do."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To ask when a general-purpose technology shows in the numbers:

        1. Find when it spread: the first year its share of use reached a level, such as half.
        2. Measure productivity as growth per year, in eras before, during and after the spread.
        3. Look for the lag: growth can stay slow for years while the technology spreads.
        4. Look for the hidden investments: reorganizing, training and new ways of working, which the statistics do not count as output.
        5. Expect a dip before a rise when those investments are large, and check later whether the rise came.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the first and the seventh year of the electric motors with their shares, divides two levels of the index, and shows the plan of the firm `"big"`. Then it draws the share of electric motors as a line chart. Run the cell.
    """)
    return


@app.cell
def example_shares():
    import matplotlib.pyplot as plt

    print(C.YEARS[0], C.ELECTRIC[0])
    print(C.YEARS[6], C.ELECTRIC[6])
    print(C.INDEX[1995] / C.INDEX[1973])
    print(C.PLANS["big"])

    plt.plot(C.YEARS, C.ELECTRIC)
    plt.title("electric motors in factories")
    plt.xlabel("year")
    plt.ylabel("share of factory drive, in %")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        In 1899, the made-up share is `4` percent, and in 1923, `53`: the two numbers of Paul David, under 5 percent and just over half. `C.INDEX[1995] / C.INDEX[1973]` gives `1.25`: from 1973 to 1995, the index grew to 1.25 times its level, a growth of 25 percent. The firm with the plan `"big"` puts 30 percent of its work into reorganizing in years 2 and 3, and nothing after. The chart shows a slow start and a steeper climb: it took 24 years to go from 4 percent to over half. In Exercise 1, `first_year` finds such years; in Exercise 2, `era_growth` turns a ratio like `1.25` into growth per year; in Exercise 3, `j_curve` works out what a plan does to measured productivity.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. When did it reach a level?

        `first_year(years, shares, level)` gives the first year in which a share reaches `level`, or `None` when it never does. `years` is a list of years like `C.YEARS`, `shares` a list like `C.ELECTRIC` with a share in percent for each year, and `level` a share like `50`. With `range(len(years))`, the loop goes through the positions `i` of the lists, from the first year to the last; as soon as the condition holds, `return years[i]` gives that year. After the loop, `return None`. Replace the `...` with a condition: the share of year `i` reaches `level`, at or above it.

        The check calls `first_year(C.YEARS, C.ELECTRIC, 50)`, which should give `1923`. Then `first_year(C.YEARS, C.ELECTRIC, 25)`, which should give `1915`. Then more cases, with the computers, a share exactly at the level and a level that is never reached among them.
        """),
        L.task("Make the condition hold once the share of year i reaches the level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_first_year():
    box_first_year = L.code_box("first_year", lines=6)
    box_first_year
    return (box_first_year,)


@app.cell(hide_code=True)
def check_first_year(box_first_year):
    result_first_year = L.check("first_year", box_first_year.value)
    result_first_year
    return (result_first_year,)


@app.cell(hide_code=True)
def hints_first_year():
    L.hints(
        "first_year",
        [
            "`shares[i]` is the share in the year at position `i`, `level` the level to reach, and `years[i]` that year itself. Which sign says that a number is at least as large as another?",
            "Check by hand with `first_year(C.YEARS, C.ELECTRIC, 14)`: the shares start with 4, 8 and then 14, in 1907. A share of exactly 14 reaches a level of 14, so the check expects `1907`.",
            "`        if shares[i] ___ level:`",
        ],
        why="`shares[i] >= level` holds from the first year whose share is at or above the level. The check first shows levels that no share hits exactly, so `>` gives the same there; but `first_year(C.YEARS, C.ELECTRIC, 14)` should give `1907`, not `1911`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_era_growth():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How fast did productivity grow?

        `era_growth(index, start, end)` gives the average growth per year of a productivity index from the year `start` to the year `end`, in percent, rounded to 2 decimals. `index` is a dict like `C.INDEX`, with a year as key and the level of the index as value, and `start` and `end` are years like `1950` and `1973`. `years` is the length of the era. `growth` is the growth over the whole era, in percent: the level at the end divided by the level at the start, minus 1, times 100. From 100 to 160 is `1.6` times as much, a growth of 60 percent. `round(growth / years, 2)` spreads it over the years. Replace the `...` with the level of `end` divided by the level of `start`.

        The check calls `era_growth(C.INDEX, 1950, 1973)`, which should give `2.61`. Then `era_growth(C.INDEX, 1950, 1995)`, which should give `2.22`. Then more cases, with eras that start later among them.
        """),
        L.task("Divide the level of the index at end by its level at start."),
    ])
    return


@app.cell(hide_code=True)
def exercise_era_growth():
    box_era_growth = L.code_box("era_growth", lines=5)
    box_era_growth
    return (box_era_growth,)


@app.cell(hide_code=True)
def check_era_growth(box_era_growth):
    result_era_growth = L.check("era_growth", box_era_growth.value)
    result_era_growth
    return (result_era_growth,)


@app.cell(hide_code=True)
def hints_era_growth():
    L.hints(
        "era_growth",
        [
            "`index[end]` is the level of the index in the year `end`, `index[start]` the level in the year `start`, and `growth` the growth over the whole era. Which sign gives how many times as large one number is as another?",
            "Check by hand with `era_growth(C.INDEX, 1995, 2005)`: the index goes from 200 to 260, and 260 divided by 200 is 1.3, a growth of 30 percent. Spread over 10 years, that makes `3.0` percent a year.",
            "`    growth = 100 * (index[end] ___ index[start] - 1)`",
        ],
        why="`index[end] / index[start]` says how many times as large the index is at the end as at the start. The check first shows eras that start in 1950, when the index is 100, so dividing by 100 gives the same there; but `era_growth(C.INDEX, 1973, 1995)` should give `1.14`, not `4.55`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_j_curve():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Why productivity first dips

        `j_curve(invest, payoff)` gives the measured productivity of a made-up firm in each year, as a list. `invest` is a plan like `C.PLANS["steady"]`: for each year, the share of the work that goes into reorganizing, work that makes nothing the statistics count. `payoff` is a number like `50`: the points of measured productivity that one whole year of reorganizing adds in every year after it. `stock` adds up the shares of the years before, and starts at `0`; `measured` starts as an empty list. In each year, `now` is the productivity of that year: `100 * (1 - share)` for the work that still makes output, plus the payoff of the earlier years. `measured.append` adds it to the list, rounded to 1 decimal with `round`. Replace the `...` with that payoff: `payoff` points for each whole year in `stock`.

        The check calls `j_curve(C.PLANS["steady"], 50)`, which should give `[100.0, 90.0, 85.0, 95.0, 115.0, 130.0, 130.0, 130.0]`. Then `j_curve(C.PLANS["big"], 50)`, which should give `[100.0, 70.0, 85.0, 130.0, 130.0, 130.0, 130.0, 130.0]`. Then more cases, with other payoffs and an empty plan among them.
        """),
        L.task("Add payoff points for each whole year of reorganizing in stock."),
    ])
    return


@app.cell(hide_code=True)
def exercise_j_curve():
    box_j_curve = L.code_box("j_curve", lines=9)
    box_j_curve
    return (box_j_curve,)


@app.cell(hide_code=True)
def check_j_curve(box_j_curve):
    result_j_curve = L.check("j_curve", box_j_curve.value)
    result_j_curve
    return (result_j_curve,)


@app.cell(hide_code=True)
def hints_j_curve():
    L.hints(
        "j_curve",
        [
            "`stock` holds the shares of reorganizing of the years before, added up, `payoff` what one whole year of it adds, and `share` the share of this year. `now` is the productivity of this year. Which sign multiplies two numbers?",
            "Check by hand with `j_curve(C.PLANS[\"steady\"], 20)` in year 3: the share is 0.2, so the work that makes output gives 80, and the 0.1 of year 2 adds 20 times 0.1, 2 points. Together, that makes 82.0.",
            "`        now = 100 * (1 - share) + payoff ___ stock`",
        ],
        why="`payoff * stock` adds `payoff` points for each whole year of reorganizing in the years before. The check first shows a payoff of 50, so `50 * stock` gives the same there; but `j_curve(C.PLANS[\"steady\"], 20)` should give `[100.0, 90.0, 82.0, 86.0, 100.0, 112.0, 112.0, 112.0]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up firm brings in an AI system for its office work. A year later, its output per hour is lower than before: the staff spend hours on training, and the firm is changing how work goes from one team to the next. A manager wants to stop the project.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does the productivity J-curve say about this case?",
        options={
            "stop": "Stop: a system that lowers productivity does not work",
            "right": "The dip can be the cost of reorganizing, which the numbers do not count; check later whether the payoff comes",
            "ignore": "Productivity numbers do not matter for a new technology",
            "always": "Keep going whatever happens, since every general-purpose technology pays off in the end, for every firm that uses one",
        },
        correct="right",
        why={
            "right": "Right: while a firm puts work into training and reorganizing, measured output falls behind; the payoff, if it comes, comes later. A dip alone proves nothing either way, so it helps to say up front what the firm expects, and by when. Which of your functions shows such a dip?",
            "stop": "A dip can be the cost of investments that the numbers do not count, such as training and new ways of working. What does the J-curve say comes after the dip?",
            "ignore": "The numbers matter, but at the right moment: during the reorganizing, they miss the investments. When would you measure again?",
            "always": "A J-curve is not a promise: a technology can also fail to pay off in a firm. What would you check later?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Tasks, not jobs: automation and augmentation](/course/open/soc-tasks-not-jobs?lang=en), you looked at the tasks of one job; here, you looked at a whole economy over decades, with the charts of [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en). By your `first_year`, the made-up share of electric motors passed half in 1923, 24 years after 1899, and the share of computers in 2000. By your `era_growth`, the made-up index grew 2.61 percent a year from 1950 to 1973, only 1.14 from 1973 to 1995, and 3.0 from 1995 to 2005. By your `j_curve`, the firm with the plan `"big"` dips to 70 and the one with `"steady"` to 85, and both end at 130. Next on the route of this domain comes *Which jobs are exposed, and where it shows first*: which jobs AI touches most, and where the effects show up first.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_era_growth, result_first_year, result_j_curve):
    L.wrap_up(result_first_year, result_era_growth, result_j_curve, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
