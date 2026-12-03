# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-tasks-not-jobs. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-tasks-not-jobs", "en")
    C = L.checks   # hours_of, hours_after and polarized, the made-up jobs and countries, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en), [Dictionaries](/course/open/py-dicts?lang=en) and [Functions](/course/open/py-functions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="An AI assistant tells you, sounding very sure, that AI will replace 40% of all jobs by 2030, and names a study. What do you do before you use that number?",
        options={
            "trust": "Use it, since an assistant that sounds this sure is right",
            "right": "Look up the study at a source you trust and check what it says",
            "again": "Ask the assistant again, and use the number if it comes back the same",
            "never": "Never use anything an assistant says about jobs, the economy or any other subject, since it is always wrong",
        },
        correct="right",
        why={
            "right": "Right: a number you will use is a fact to check at a source you trust, since an assistant sounds just as sure when it is wrong. And what does the study count: jobs, or tasks?",
            "trust": "An assistant sounds just as sure when it is wrong. What do you do with a number you will use? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
            "again": "The same answer twice can be the same mistake twice. Where do you check a number you will use? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
            "never": "An assistant is good at explaining and drafting; what you check are the facts your use depends on. Which facts are those here? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def quick_check_code():
    quick_code = L.choice(
        "quick-code",
        question="A function `triple(task)` has one line, `return task[\"hours\"] * 3`, and `task` is `{\"task\": \"send invoices\", \"hours\": 2}`. What does `triple(task)` give?",
        options={
            "two": "`2`, the hours",
            "none": "Nothing, since the function has no `print` to give the value back",
            "right": "`6`, the value under the key `\"hours\"` times 3",
            "error": "An error, since `task` holds two keys and Python cannot know which of the two values of the dict to multiply by 3",
        },
        correct="right",
        why={
            "right": "Right: `task[\"hours\"]` looks up the value under the key `\"hours\"`, which is 2, and `return` hands back 2 times 3. In this lesson, each task of a job is such a dict. What would `task[\"task\"]` give?",
            "two": "`task[\"hours\"]` is 2, but the line multiplies it by 3 before `return` hands it back. What does `return` give back? See [Functions](/course/open/py-functions?lang=en).",
            "none": "`return` hands the value back, also without `print`; `print` only shows a value. What does `return` give back here? See [Functions](/course/open/py-functions?lang=en).",
            "error": "`task[\"hours\"]` picks one value by its key, whatever the other keys are. Which value is under `\"hours\"`? See [Dictionaries](/course/open/py-dicts?lang=en).",
        },
    )
    quick_code
    return (quick_code,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Headlines often say that AI will take a share of all jobs. But a job is not one thing: a translator translates, checks terms, sends invoices and talks with clients, and AI does not do all of those equally well. In [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en), you learned to check a claim before you use it; here, you check claims about work task by task. With [Dictionaries](/course/open/py-dicts?lang=en) and [Functions](/course/open/py-functions?lang=en), you describe a job as a list of tasks, add up the hours by what AI does with each task, work out how many hours a job still needs, and test a change in jobs for the pattern economists call job polarization.

    **An everyday example.** A restaurant kitchen with a dishwasher still has someone at the sink. The machine took over washing the plates, but someone still loads it, scrubs the pans and keeps the kitchen running. The job changed; it did not disappear.
    """)
    return


@app.cell(hide_code=True)
def predict_week():
    guess_week = L.guess(
        "week",
        question="A made-up translator works 40 hours a week: 6 hours of tasks AI could take over, 24 hours of tasks AI could help with, and 10 hours of tasks AI leaves to people. If AI takes over the first and makes the second twice as fast, how many hours of work are left? Answer before you read on.",
        options={
            "ten": "10, only the tasks AI leaves to people",
            "right": "22",
            "most": "34, since only the 6 hours taken over go",
            "zero": "0, since AI can then do the whole job of a translator, from the first draft to the last talk with a client",
        },
        reveal="**22.** The 6 hours AI takes over are gone, the 24 hours it helps with become 12, and the 10 hours of people stay: 12 plus 10. In Exercise 1, `hours_of` adds up the hours of one label; in Exercise 2, `hours_after` works out the hours a job still needs.",
    )
    guess_week
    return (guess_week,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The task-based view.** A job is a bundle of tasks, and a technology deals with each task in its own way. The economists David Autor, Frank Levy and Richard Murnane looked at tasks instead of jobs, with data from 1960 to 1998, published in 2003. In their words, computer capital "substitutes for a limited and well-defined set of human activities": "those involving routine (repetitive) cognitive and manual tasks", such as following fixed rules to sort forms. And it "complements activities involving non-routine problem solving and interactive tasks", such as solving a new problem or dealing with people.

        **Automation and augmentation.** With automation, a machine takes a task over. With augmentation, people keep the task and a technology helps them do it faster or better. David Autor put it this way in 2024: "You can think of automation as a machine that takes a job's inputs and does it for the worker", and "We think of augmentation as a technology that increases the variety of things that people can do". In 2015, Autor wrote that "automation also complements labor, raises output in ways that leads to higher demand for labor": one task goes to the machine, and the work around it can grow.

        **Displacement and new tasks.** Daron Acemoglu and Pascual Restrepo describe both sides in 2019. Automation "shifts the task content of production against labor because of a displacement effect": people lose tasks to machines. New tasks change it "in favor of labor because of a reinstatement effect", and "The effects of automation are counterbalanced by the creation of new tasks in which labor has a comparative advantage." For the last three decades, they found "an acceleration in the displacement effect, especially in manufacturing". New tasks matter a great deal: in a study published in 2024, Autor, Caroline Chin, Anna Salomons and Bryan Seegmiller found that "the majority of current employment is in new job specialties introduced after 1940", about 60 percent of jobs in the United States, by MIT News. They also found that inventions that augment a job raise the demand for it, and inventions that automate lower it: "the former boosts occupational labor demand while the latter depresses it".

        **Job polarization.** Many routine tasks sat in middle-paying jobs, such as office clerks and machine operators. As computers took over routine tasks, the share of middle-paying jobs fell, while the shares of low-paying jobs, such as cleaning and care, and of high-paying jobs, such as managers and professionals, grew. That pattern is job polarization. Maarten Goos, Alan Manning and Anna Salomons wrote in 2014: "This paper documents the pervasiveness of job polarization in 16 Western European countries over the period 1993-2010." In an earlier version, with data up to 2006, the share of low-paying jobs grew against the middle in all 16 countries, and the share of high-paying jobs in all of them but Portugal. Autor argued in 2015 that this polarization may not continue far into the future.

        **Generative AI.** On 21 August 2023, the International Labour Organization found that generative AI is "more likely to augment than destroy jobs", by "automating some tasks rather than taking over a role entirely". It adds: "Clerical work was found to be the category with the greatest technological exposure". For automation, it found 5.5 percent of all jobs in high-income countries potentially exposed, against about 0.4 percent in low-income countries.

        **From tasks to code.** The course describes a job as a list of tasks, each a dict with a name, the hours it takes in a week, and a label: `"automate"` when AI could take the task over, `"augment"` when AI could help with it, and `"human"` when AI leaves it to people. You add up the hours of a label, and work out how many hours a job still needs once AI takes over some tasks and makes others a number of times faster: the speedup. For polarization, a change in jobs is a dict with the change in the share of low-, middle- and high-paying jobs, in percentage points. The jobs, tasks, hours, labels and countries are made up by the course: they show the ideas of the sources, not their measurements.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The week of the course's made-up translator, a bar for each task: the length is the hours the task takes now, and the filled part the hours still worked with AI twice as fast where it helps. AI takes over sending invoices and formatting files, so nothing of those bars is filled; it helps with translating drafts and checking terms, so half of those bars is filled; and talking with clients and finding new ones stay with people. Of the 40 hours, 22 are still worked.

        **The data in code.** `C.KINDS` is the list of the three labels: `["automate", "augment", "human"]`. `C.JOBS` holds five made-up jobs, each a list of tasks, such as `C.JOBS["translator"]`; each task is a dict, such as `C.JOBS["translator"][0]`, which is `{"task": "translate first drafts", "hours": 16, "ai": "augment"}`. `C.SPEEDUP` is `2`, the speedup in the pictures. `C.GROUPS` is `["low", "middle", "high"]`, and `C.CHANGES` holds six made-up countries, `"A"` to `"F"`, each a dict with the change in the share of each group, such as `C.CHANGES["A"]`, which is `{"low": 3.0, "middle": -7.5, "high": 4.5}`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **task-based view** | TASK-bayst VYOO | looking at a job as a bundle of tasks, each of which a technology can take over, help with or leave alone | `C.JOBS["translator"]` |
        | **automation** | aw-tuh-MAY-shun | a machine takes a task over from people | `"automate"` |
        | **augmentation** | awg-men-TAY-shun | people keep a task, and a technology helps them do it faster or better | `"augment"` |
        | **displacement effect** | dis-PLAYS-ment ih-FEKT | people lose tasks to machines, so the work left for people shrinks | |
        | **reinstatement effect** | ree-in-STAYT-ment ih-FEKT | new tasks for people, so the work for people grows again | |
        | **job polarization** | JOB poh-luh-ruh-ZAY-shun | the share of middle-paying jobs falls, while the shares of low- and high-paying jobs grow | `C.CHANGES["A"]` |
        | **percentage point** | per-SEN-tij POYNT | the difference between two percentages: from 20% to 23% is 3 percentage points | `3.0` |
        | `a / b` | | `a` divided by `b`, always a number with a decimal point | `16 / 2` gives `8.0` |
        """),
        L.watch_out("The five jobs, their tasks and hours, the labels and the six countries are made up by the course. Whether AI could take over or help with a task is a guess here, not a measurement; a later lesson shows how researchers estimate it."),
        L.watch_out("A task taken over is not a job gone. When AI takes over some tasks, a job can shrink, change, or grow with new tasks; whether jobs go depends on how much of the work people want, and on the new tasks that come."),
        L.watch_out("A pattern of the past is not a law. Job polarization describes what computers did to routine work in recent decades; Autor wrote in 2015 that it may not continue far into the future, and the ILO points at clerical work as the most exposed to generative AI."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To look at what AI does to a job, task by task:

        1. Split the job into its tasks, with the hours each task takes in a week.
        2. Label each task: AI takes it over, AI helps with it, or AI leaves it to people.
        3. Add up the hours by label, to see how much of the week each label covers.
        4. Work out the hours the job still needs: tasks taken over go, tasks AI helps with get faster, and the rest stays.
        5. Ask where the freed hours go, to new tasks, more work or fewer jobs, and look at the change across jobs, such as job polarization.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the first task of the translator, the number of tasks and the three labels, and the hours and the label of the first task of the bookkeeper. Then it divides 16 by 2, and shows the changes of country A. Run the cell.
    """)
    return


@app.cell
def example_tasks():
    print(C.JOBS["translator"][0])
    print(len(C.JOBS["translator"]), C.KINDS)
    print(C.JOBS["bookkeeper"][0]["hours"], C.JOBS["bookkeeper"][0]["ai"])
    print(16 / 2)
    print(C.CHANGES["A"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The first task of the translator is translating first drafts: `16` hours a week, with the label `augment`. The translator has `6` tasks, and every task carries one of the labels `automate`, `augment` and `human`. The first task of the bookkeeper takes `10` hours, with the label `automate`: entering receipts. `16 / 2` gives `8.0`: a task of 16 hours that goes twice as fast takes 8 hours, and `/` always gives a number with a decimal point. In country A, the share of low-paying jobs grew by `3.0` points and that of high-paying jobs by `4.5`, while that of the middle changed by `-7.5`. In Exercise 1, `hours_of` adds up the hours of the tasks with one label; in Exercise 2, `hours_after` works out the hours a job still needs; in Exercise 3, `polarized` tests a change for job polarization.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hours_of():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How many hours carry one label?

        `hours_of(tasks, kind)` gives the weekly hours of the tasks with the label `kind`. `tasks` is a list of tasks like `C.JOBS["translator"]`, and `kind` a label like `"automate"`. `total` starts at 0, and the loop goes through the tasks, one `task` at a time; each time the condition holds, `total = total + task["hours"]` adds the hours of the task. Replace the `...` with a condition: the label of `task` is `kind`.

        The check calls `hours_of(C.JOBS["translator"], "automate")`, which should give `6`. Then `hours_of(C.JOBS["bookkeeper"], "automate")`, which should give `18`. Then more cases, with other labels and an empty list among them.
        """),
        L.task("Make the condition hold for the tasks with the label kind."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours_of():
    box_hours_of = L.code_box("hours_of", lines=7)
    box_hours_of
    return (box_hours_of,)


@app.cell(hide_code=True)
def check_hours_of(box_hours_of):
    result_hours_of = L.check("hours_of", box_hours_of.value)
    result_hours_of
    return (result_hours_of,)


@app.cell(hide_code=True)
def hints_hours_of():
    L.hints(
        "hours_of",
        [
            "`task[\"ai\"]` is the label of one `task`, and `kind` the label you count. Which sign checks that two values are the same?",
            "Check by hand with `hours_of(C.JOBS[\"translator\"], \"augment\")`: translating first drafts takes 16 hours and checking terms and style 8, both with the label augment. Together, that makes 24 hours.",
            "`        if task[\"ai\"] ___ kind:`",
        ],
        why="`task[\"ai\"] == kind` holds for the tasks whose label is `kind`, whatever that label is. The check first counts the automate tasks, so a condition with `\"automate\"` written in it gives the same there; but `hours_of(C.JOBS[\"translator\"], \"augment\")` should give `24`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hours_after():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many hours does a job still need?

        `hours_after(tasks, speedup)` gives the weekly hours a job still needs once AI takes over the tasks with the label `automate`, and makes the tasks with the label `augment` a number of times faster. `tasks` is a list of tasks like `C.JOBS["translator"]`, and `speedup` how many times faster, like `2`. `total` starts at 0, and the loop goes through the tasks, one `task` at a time: a `human` task counts for all its hours, and an `automate` task for none. Replace the `...` with what an `augment` task counts for: its hours, divided by `speedup`.

        The check calls `hours_after(C.JOBS["translator"], 2)`, which should give `22.0`. Then `hours_after(C.JOBS["bookkeeper"], 2)`, which should give `11.0`. Then more cases, with other speedups and an empty list among them.
        """),
        L.task("Count each augment task for its hours divided by speedup."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours_after():
    box_hours_after = L.code_box("hours_after", lines=9)
    box_hours_after
    return (box_hours_after,)


@app.cell(hide_code=True)
def check_hours_after(box_hours_after):
    result_hours_after = L.check("hours_after", box_hours_after.value)
    result_hours_after
    return (result_hours_after,)


@app.cell(hide_code=True)
def hints_hours_after():
    L.hints(
        "hours_after",
        [
            "`task[\"hours\"]` is the hours of one `task` now, `speedup` how many times faster the task goes with AI, and `total` the sum so far. Which sign makes a number a number of times smaller?",
            "Check by hand with `hours_after(C.JOBS[\"teacher\"], 4)`: teaching classes and meeting parents stay, 20 plus 4 hours; preparing lessons and grading tests, 8 plus 6 hours, go four times as fast and take 3.5; keeping attendance goes. Together, that makes 27.5 hours.",
            "`            total = total + task[\"hours\"] ___ speedup`",
        ],
        why="`task[\"hours\"] / speedup` makes each augment task as many times shorter as AI makes it faster. The check first makes the tasks twice as fast, so dividing by 2 gives the same there; but `hours_after(C.JOBS[\"teacher\"], 4)` should give `27.5`, not `31.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_polarized():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Is this job polarization?

        `polarized(change)` gives `True` when a change in jobs has the pattern of job polarization: the share of middle-paying jobs fell, and the shares of both low- and high-paying jobs grew. `change` is a dict with the change in the share of each group, in percentage points, like `C.CHANGES["A"]`. The first `if` gives `False` when the middle did not fall. Then the loop goes through the two other groups, one `group` at a time, and gives `False` as soon as the condition holds; after the loop, `True`. Replace the `...` with a condition: the share of `group` did not grow.

        The check calls `polarized(C.CHANGES["A"])`, which should give `True`. Then `polarized(C.CHANGES["B"])`, which should give `False`. Then more cases, with a share that stayed level among them.
        """),
        L.task("Make the condition hold for a group whose share did not grow."),
    ])
    return


@app.cell(hide_code=True)
def exercise_polarized():
    box_polarized = L.code_box("polarized", lines=8)
    box_polarized
    return (box_polarized,)


@app.cell(hide_code=True)
def check_polarized(box_polarized):
    result_polarized = L.check("polarized", box_polarized.value)
    result_polarized
    return (result_polarized,)


@app.cell(hide_code=True)
def hints_polarized():
    L.hints(
        "polarized",
        [
            "`change[group]` is the change in the share of one `group`, in points: above 0 means it grew. Which sign says that a number is 0 or less?",
            "Check by hand with `polarized(C.CHANGES[\"E\"])`: the middle fell by 2 points and the low-paying share grew by 2, but the high-paying share stayed at 0. A share that stayed level did not grow, so the check expects `False`.",
            "`        if change[group] ___ 0:`",
        ],
        why="`change[group] <= 0` stops at a group that fell or stayed level. The check first shows countries where no share stayed level, so `change[group] < 0` gives the same there; but in country E the high-paying share did not change, and `polarized(C.CHANGES[\"E\"])` should give `False`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up headline reads that AI can do 30% of the tasks of support agents, so 30% of support agents will lose their jobs.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does the task-based view say about this headline?",
        options={
            "headline": "The headline is right: 30% of the tasks means 30% of the agents",
            "nothing": "Nothing changes for the agents, since AI only ever helps people",
            "right": "It counts tasks, not jobs: some tasks go, others change, and jobs depend on demand and new tasks",
            "all": "Soon all support agents will lose their jobs, since AI keeps getting better at every task, including the hard and human ones",
        },
        correct="right",
        why={
            "right": "Right: a share of tasks is not a share of jobs. AI can take over simple questions and help with hard cases, while people calm upset callers; whether jobs go depends on how much support people want, and on new tasks. Which of your functions shows what is left of the week?",
            "headline": "30% of the tasks is not 30% of the agents: each agent does many tasks, and freed hours can go to other tasks. What does the task-based view count?",
            "nothing": "For the made-up support agent, AI takes over 18 of 32 hours: automation does take tasks away. What else can happen?",
            "all": "Some tasks stay with people, such as calming upset callers, and new tasks come; past automation did not end work. What does the task-based view count?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en), you checked what an assistant says; here, you checked claims about jobs task by task, with [Dictionaries](/course/open/py-dicts?lang=en) and [Functions](/course/open/py-functions?lang=en). By your `hours_of`, AI could take over 46 of the 184 hours of the five made-up jobs and help with 72, and 66 stay the work of people. By your `hours_after`, with AI twice as fast where it helps, the five jobs need 102 of their 184 hours: the translator 22 of 40, and the bookkeeper 11 of 36. By your `polarized`, only countries A and C of the six show job polarization. Next on the route of this domain comes *Like steam and electricity? AI as a general-purpose technology*: why a new technology can take decades to show in the numbers.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_hours_after, result_hours_of, result_polarized):
    L.wrap_up(result_hours_of, result_hours_after, result_polarized, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
