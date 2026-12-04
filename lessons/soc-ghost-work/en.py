# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ghost-work. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ghost-work", "en")
    C = L.checks   # hourly, with_unpaid and share_below, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_behind():
    quick_behind = L.choice(
        "quick-behind",
        question="`scores` holds `[[\"A\", 99.0], [\"B\", 93.5], [\"C\", 95.0], [\"D\", 90.0]]`: four languages, each with the score of a model as a percentage of its score in English. What does `behind(scores, 95)` give?",
        options={
            "count": "`2`",
            "right": "`[\"B\", \"D\"]`: the two below 95, not the one right at it",
            "edge": "`[\"B\", \"C\", \"D\"]`",
            "above": "`[\"A\", \"C\"]`, as `behind` keeps the languages that reach the limit, and leaves out the ones that fall behind it",
        },
        correct="right",
        why={
            "right": "Right: `93.5` and `90.0` are below 95, and `95.0` is right at the limit, so it is not below it. What would `behind(scores, 96)` give?",
            "count": "`2` is how many languages fall behind, and `behind` gives their names. Which names? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
            "edge": "Language C scores exactly `95.0`, right at the limit. Is that below 95? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
            "above": "`behind` keeps the languages whose score is below the limit, the ones a model serves less well. Which are they here? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
        },
    )
    quick_behind
    return (quick_behind,)


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question="With `C.CLASSES`, `speaker_share` gives about `0.33` from class 5 up, `0.55` from class 4, `0.69` from class 3, `0.73` from class 2, `0.87` from class 1 and `1.0` from class 0. What does `reach(C.CLASSES, 0.7)` give?",
        options={
            "three": "`3`",
            "right": "`2`: from class 2 up, the classes hold `0.73` of the speakers",
            "share": "`0.73`",
            "low": "`0`, as `reach` looks for the lowest class, and only from class 0 up do the classes hold every speaker of the world",
        },
        correct="right",
        why={
            "right": "Right: from class 3 up the share is `0.69`, just below `0.7`, and from class 2 up it is `0.73`. What would `reach(C.CLASSES, 0.9)` give?",
            "three": "From class 3 up, the share is `0.69`, and that is just below `0.7`. From which class up is the share at least `0.7`? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
            "share": "`0.73` is the share of the speakers, and `reach` gives a class. Which class? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
            "low": "`reach` gives the highest class, going down, from which the share is at least `0.7`. Which class is that? See [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en), you saw who gets the benefits of AI and who is left out: a quarter of the world is not online, and models serve a few languages far better than the thousands of others. This lesson looks at people who are left out in another way: the people who make AI work, and whom its users never see. Before a model can recognize a cat, people have labeled thousands of photos. Before a chatbot answers politely, people have rated its answers and marked texts full of violence and abuse. Much of this work goes in tiny tasks to people around the world, paid per task, often far below a minimum wage. Then you measure it yourself: what a list of tasks pays per hour, what is left once the unpaid time counts, and what share of the workers earns less than a minimum wage.

    **An everyday example.** A student earns some money online by labeling photos for a few cents each. A task pays 5 cents and takes a minute, but finding the next task takes time too, and now and then the requester rejects a task and pays nothing. What does that student really earn in an hour?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_median = L.guess(
        "median",
        question="In a study published in 2018, Kotaro Hara and others looked at 3.8 million tasks that 2,676 workers did on Amazon Mechanical Turk, a platform for tiny paid tasks, and worked out what the workers earned per hour, with their unpaid time counted. What was the median hourly wage? Answer before you read on.",
        options={
            "five": "About 5 dollars",
            "right": "About 2 dollars",
            "minimum": "About 7.25 dollars, the federal minimum wage of the United States",
            "high": "Over 11 dollars: the average requester pays more than that, so most workers earn about the same",
        },
        reveal="**About 2 dollars.** Hara and others found a median of 1.77 dollars an hour and a mean of 3.13, with the time spent looking for tasks and on rejected work counted. Only 4% of the workers earned more than 7.25 dollars an hour, the federal minimum wage of the United States. Below, you see where that gap comes from, and who does this work.",
    )
    guess_median
    return (guess_median,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Ghost work.** **Ghost work** is the human work behind AI and other automated services that their users do not see: people who label images and text, rate the answers of models, transcribe speech and check posts. Mary L. Gray and Siddharth Suri wrote about it in their book *Ghost Work* (2019). Gray says that such work is "often sold as the magic button of the Internet, just working for you". Much of it is **microwork**: a big job cut into tiny tasks, such as labeling one photo or checking one answer, offered on a platform to anyone online and paid per task, often a few cents. The requester decides whether the work is good enough, and a rejected task pays nothing.

        **What it pays.** In 2018, Kotaro Hara and others published a study of 3,808,020 tasks that 2,676 workers did on Amazon Mechanical Turk from 2014 to 2017. They counted the unpaid work as working time: "time spent searching for tasks, working on tasks that are rejected, and working on tasks that are ultimately not submitted". With that time counted, the median hourly wage was 1.77 dollars and the mean 3.13. Of all the workers, "there are 111 workers (4%) who earned more than" 7.25 dollars an hour, the federal minimum wage of the United States. "The average requester pays more than" 11 dollars an hour, "although lower-paying requesters post much more work". A survey of the ILO, the labor agency of the United Nations, asked about 3,500 workers in 75 countries on five microtask platforms, in 2015 and 2017. Their average earnings ranged from 2 to 6.5 dollars an hour. "Workers spent an average of 20 minutes every hour performing unpaid work", such as looking for tasks and doing unpaid tests. "Nearly nine out of ten had had work rejected, for which they were not paid." And "For one out of every three workers, crowdwork was their main source of income."

        **The people behind a chatbot.** In January 2023, Billy Perrigo of TIME reported that workers of the company Sama in Nairobi, Kenya, labeled passages of text for OpenAI, so that a detector could learn to filter "violence, hate speech, and sexual abuse" out of its chatbot. The work meant reading descriptions of such harms, all day. The workers took home between around 1.32 and 2 dollars an hour, depending on seniority and performance, while OpenAI paid Sama 12.50 dollars an hour, which Sama said covered all costs. Three workers said they read and labeled between 150 and 250 passages in a shift of nine hours; Sama said the workers "were asked to label 70 text passages per nine hour shift, not up to 250". OpenAI told TIME: "we take the mental health of our employees and those of our contractors very seriously". Sama ended the work in February 2022, "eight months earlier than agreed in the contracts."

        **What it means.** The data a model learns from, and the feedback that makes its answers better, come from people. When a company says its AI works by itself, three questions help: who does the hidden work, what does it pay per hour with the unpaid time counted, and how are the workers protected from disturbing content? A price per task says little until you know how long a task takes. What a company pays a contractor says little about what the workers take home.

        **From research to code.** `hourly(tasks)` gives the pay per hour of a list of tasks, over all the time they took, rejected tasks included. `with_unpaid(earned, hours, unpaid)` gives the pay per hour once `unpaid` minutes for every paid hour count as working time. `share_below(wages, minimum)` gives the share of the workers whose pay per hour is below `minimum`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the pay per hour on Amazon Mechanical Turk and at Sama in Nairobi, next to what requesters and OpenAI paid, with a line at the federal minimum wage of the United States. Under it, the 20 unpaid minutes for every paid hour that the workers of the ILO survey spent on average.

        **The data in code.** `C.TASKS` holds a made-up hour of microwork: 11 tasks, each as a pair of the pay in dollars and the time in seconds, such as `[0.10, 240]`; the task `[0.00, 300]` was rejected and paid nothing. `C.WAGES` holds the made-up pay per hour of 25 workers, from low to high, with the median and the mean of Hara and others: 1.77 and 3.13 dollars. `C.hourly`, `C.with_unpaid` and `C.share_below` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **ghost work** | GOHST wurk | the human work behind AI and other automated services that their users do not see, such as labeling data, rating answers and checking posts | |
        | **microwork** | MY-kroh-wurk | a big job cut into tiny tasks, offered on a platform to anyone online and paid per task | `C.TASKS` |
        """),
        L.watch_out("A price per task says little: count all the time, with rejected tasks and the search for work."),
        L.watch_out("A mean hides the spread: the mean of 3.13 dollars sits above the median of 1.77, as a few workers earn much more."),
        L.watch_out("What a company pays a contractor is not what the workers get: 12.50 dollars an hour went to Sama, and 1.32 to 2 dollars to the workers."),
        L.watch_out("The numbers come from studies of 2014 to 2017 and a news report from 2023; platforms and pay change."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To find out what ghost work pays:

        1. Find out which tasks people do behind the system: labeling, rating answers, checking content.
        2. Collect what each task pays and how long it takes, with the rejected tasks.
        3. Divide all the pay by all the hours: the pay per hour.
        4. Add the unpaid time, such as looking for tasks and unpaid tests, and divide again.
        5. Compare the pay per hour with the minimum wage where the workers live.
        6. Ask how the workers are protected from disturbing content, and whom they can turn to.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What does the made-up hour of microwork pay per hour, what is left with 20 unpaid minutes for every paid hour, and what share of the made-up workers earns less than 7.25 dollars an hour? The cell shows `C.hourly` of `C.TASKS` and `C.with_unpaid` with 1.80 dollars for one paid hour and 20 unpaid minutes, both rounded to two decimals, and `C.share_below` of `C.WAGES` at `7.25`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(round(C.hourly(C.TASKS), 2))
    print(round(C.with_unpaid(1.8, 1, 20), 2))
    print(C.share_below(C.WAGES, 7.25))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `1.8`: the made-up hour of 11 tasks pays 1.80 dollars an hour, with the 300 seconds of the rejected task counted. `1.35`: with 20 unpaid minutes for every paid hour, as in the ILO survey, the pay per working hour drops to 1.35 dollars. `0.96`: 24 of the 25 made-up workers earn less than 7.25 dollars an hour, as about 96% did in the data of Hara and others. In Exercise 1, you write `hourly`; in Exercise 2, `with_unpaid`; and in Exercise 3, `share_below`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hourly():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What does an hour pay?

        `hourly(tasks)` gives the pay per hour of a list of tasks. `tasks` is a list of pairs, such as `C.TASKS`, and each pair holds the `pay` of a task in dollars and the `seconds` it took; a rejected task has a `pay` of `0.0`. `earned = sum(pay for pay, seconds in tasks)` adds up the pay: `for pay, seconds in tasks` gives the two values of each pair a name, and `sum` adds up what comes before `for`. This is a generator expression: a list comprehension without its square brackets, whose values go straight into `sum`. `hours = ...` should hold all the time of the tasks, in hours, and `earned / hours` gives the pay per hour. Replace the `...` with a `sum` like the one of `earned`, divided by the seconds of an hour.

        The check calls `hourly([[0.5, 1800], [0.25, 900]])`, which should give `1`. Then `hourly([[0.1, 120], [0.2, 240], [0.3, 360]])`, which should give `3`. Then more cases, with rejected tasks, one task and a task of under a minute, such as `hourly(C.TASKS)`, among them.
        """),
        L.task("Make `hours` hold all the `seconds` of the tasks in `tasks`, turned into hours."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hourly():
    box_hourly = L.code_box("hourly", lines=5)
    box_hourly
    return (box_hourly,)


@app.cell(hide_code=True)
def check_hourly(box_hourly):
    result_hourly = L.check("hourly", box_hourly.value)
    result_hourly
    return (result_hourly,)


@app.cell(hide_code=True)
def hints_hourly():
    L.hints(
        "hourly",
        [
            "`hours` should hold all the time of the tasks, in hours. Write a `sum` like the one of `earned`: go through `tasks` with `for pay, seconds in tasks`, and keep `seconds` this time, not `pay`. A rejected task took time too. How many seconds does an hour have?",
            "Check by hand: in `hourly([[0.1, 120], [0.2, 240], [0.3, 360]])`, the tasks pay 0.60 dollars and take 720 seconds, which is 0.2 hours, so it should give `3`. A hidden case is `hourly([[0.0, 600], [0.5, 600]])`: the rejected task pays nothing and still takes 600 seconds, so 0.50 dollars in a third of an hour should give `1.5`.",
            "`    hours = ___ / 3600`",
        ],
        why="`sum(seconds for pay, seconds in tasks) / 3600` adds up the seconds of every task, the rejected ones too, and an hour has 3,600 seconds.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_with_unpaid():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. With the unpaid time

        `with_unpaid(earned, hours, unpaid)` gives the pay per hour once the unpaid time counts. `earned` is what a worker earned in dollars, `hours` the paid hours, and `unpaid` the unpaid minutes for every paid hour, such as the 20 minutes of the ILO survey. `total = ...` should hold all the working time in hours: every paid hour of 60 minutes, plus its `unpaid` minutes. `earned / total` then gives the pay per working hour. Replace the `...` with `hours` times the minutes of a paid hour with its unpaid minutes, divided by 60.

        The check calls `with_unpaid(1.8, 1, 20)`, which should give `1.35`. Then `with_unpaid(6.0, 1, 30)`, which should give `4`. Then more cases, with more paid hours, no unpaid time and a whole unpaid hour for every paid hour, such as `with_unpaid(3.6, 2, 20)`, among them.
        """),
        L.task("Make `total` hold the paid `hours` plus `unpaid` minutes for every paid hour, all in hours."),
    ])
    return


@app.cell(hide_code=True)
def exercise_with_unpaid():
    box_with_unpaid = L.code_box("with_unpaid", lines=4)
    box_with_unpaid
    return (box_with_unpaid,)


@app.cell(hide_code=True)
def check_with_unpaid(box_with_unpaid):
    result_with_unpaid = L.check("with_unpaid", box_with_unpaid.value)
    result_with_unpaid
    return (result_with_unpaid,)


@app.cell(hide_code=True)
def hints_with_unpaid():
    L.hints(
        "with_unpaid",
        [
            "`total` should hold all the working time, in hours. Each of the `hours` takes 60 paid minutes and `unpaid` minutes more. How many minutes is one paid hour with its unpaid minutes, how many minutes do all `hours` take, and how do you turn minutes into hours?",
            "Check by hand: in `with_unpaid(6.0, 1, 30)`, one paid hour with 30 unpaid minutes is 90 minutes, or 1.5 hours, so it should give `4`. A hidden case is `with_unpaid(3.6, 2, 20)`: two paid hours, each with 20 unpaid minutes, make 160 minutes, or about 2.67 hours, so it should give `1.35`.",
            "`    total = hours * ___ / 60`",
        ],
        why="`hours * (60 + unpaid) / 60` gives every paid hour its 60 minutes plus its unpaid minutes, and turns the minutes into hours.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_below():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Below the minimum wage

        `share_below(wages, minimum)` gives the share of the workers whose pay per hour is below `minimum`. `wages` is a list of the pay per hour of each worker, such as `C.WAGES`. `low = [...]` should hold each wage that is below `minimum`, and `len(low) / len(wages)` gives their share. Replace the `...` with a comprehension that keeps each `wage` in `wages` below `minimum`.

        The check calls `share_below(C.WAGES, 7.25)`, which should give `0.96`. Then `share_below([1.5, 3.0, 8.0, 2.5], 2.8)`, which should give `0.5`. Then more cases, with other minimum wages, a wage right at the minimum and a minimum above every wage, such as `share_below(C.WAGES, 6.9)`, among them.
        """),
        L.task("Make `low` hold each `wage` in `wages` that is below `minimum`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_below():
    box_share_below = L.code_box("share_below", lines=4)
    box_share_below
    return (box_share_below,)


@app.cell(hide_code=True)
def check_share_below(box_share_below):
    result_share_below = L.check("share_below", box_share_below.value)
    result_share_below
    return (result_share_below,)


@app.cell(hide_code=True)
def hints_share_below():
    L.hints(
        "share_below",
        [
            "`low` should hold each wage below the minimum. Go through `wages` with `for wage in wages`, keep `wage`, and add an `if` that compares `wage` with `minimum`. Is a wage right at the minimum below it?",
            "Check by hand: in `share_below([1.5, 3.0, 8.0, 2.5], 2.8)`, the wages 1.5 and 2.5 are below 2.8, two of the four, so it should give `0.5`. A hidden case is `share_below([5.0], 5.0)`: the only wage is right at the minimum, which is not below it, so it should give `0`.",
            "`    low = [wage for wage in wages if ___]`",
        ],
        why="`wage for wage in wages if wage < minimum` keeps each wage below the minimum; a wage right at the minimum is not below it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fair():
    mo.md(r"""
    ### Exercise 4. A price per task

    A company wants 100,000 photos labeled for a model, through a microtask platform, and pays per task.
    """)
    return


@app.cell(hide_code=True)
def choice_fair_cell():
    choice_fair = L.choice(
        "fair",
        question="What should the company check before it sets the pay per task?",
        options={
            "cents": "That the pay per task matches what other requesters pay",
            "choice": "Nothing: the workers choose the tasks themselves",
            "right": "How long a task really takes, so that the pay per hour, with the unpaid time, reaches at least the minimum wage where the workers live",
            "auto": "Nothing, as pay per task is fair by itself: fast workers earn more per hour, slow workers less, and on average every worker ends up with about what the requester meant to pay for an hour",
        },
        correct="right",
        why={
            "right": "Right: a price per task means little until you know how long a task takes, with the search, the rejections and the unpaid tests counted. How could the company find out how long a task takes?",
            "cents": "Other requesters may pay just as little: Hara and others found that lower-paying requesters post much more work. What does the pay per task come to per hour?",
            "choice": "Many workers have few other options: for one in three in the ILO survey, crowdwork was the main source of income. Does a choice between low prices make the pay enough?",
            "auto": "In the data of Hara and others, the median was 1.77 dollars an hour, and only 4% of the workers earned more than 7.25. Does a price per task make sure the pay per hour is enough?",
        },
    )
    choice_fair
    return (choice_fair,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who is left out? Accessibility and the digital divide](/course/open/soc-digital-divide?lang=en), you saw who is left out of the benefits of AI. Here, you saw the people who make AI work and stay out of sight: the workers who label data, rate answers and check content, often for a few cents a task. Your `hourly` showed that the made-up hour of 11 tasks pays 1.80 dollars, and that three made-up workers earn between 1.40 and 1.97 dollars an hour. Your `with_unpaid` showed that 20 unpaid minutes for every paid hour bring 1.80 dollars down to 1.35. And your `share_below` showed that 24 of the 25 made-up workers earn less than 7.25 dollars an hour, as in the data of Hara and others. Next on the route of this domain comes *Autonomous weapons and meaningful human control*: weapons that pick and attack targets by themselves, and what it takes to keep a person in charge.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_fair, result_hourly, result_share_below, result_with_unpaid):
    L.wrap_up(result_hourly, result_with_unpaid, result_share_below, choice_fair)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
