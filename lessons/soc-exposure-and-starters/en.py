# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-exposure-and-starters. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-exposure-and-starters", "en")
    C = L.checks   # exposure, rank_of and gap, the made-up tasks, risks and changes in jobs, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gpt():
    quick_gpt = L.choice(
        "quick-gpt",
        question="A made-up firm reorganizes around a new technology. Its measured productivity first drops, and a few years later rises above where it was. What is this shape called?",
        options={
            "paradox": "The Solow paradox, since productivity drops",
            "right": "The productivity J-curve: hidden investments first, the payoff later",
            "failure": "A sign that the technology failed",
            "gpt": "A general-purpose technology, since every technology that first lowers productivity and then raises it is one by definition",
        },
        correct="right",
        why={
            "right": "Right: while the firm puts work into reorganizing and training, measured output falls behind; once those investments pay off, it rises faster. Which firms or jobs would feel a new technology first?",
            "paradox": "The Solow paradox is about a whole economy: a technology everywhere, and yet slow growth of productivity. Which name fits a dip and then a rise in one firm? See [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en).",
            "failure": "Productivity rises above where it was, so the dip was not the end. What could the dip have been? See [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en).",
            "gpt": "A general-purpose technology is used in almost every industry and keeps getting better; a dip and a rise in one firm does not make one. Which name fits the shape? See [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en).",
        },
    )
    quick_gpt
    return (quick_gpt,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="A table `df` has the columns `sky` and `temp`. What does `df.groupby(\"sky\")[\"temp\"].mean()` give?",
        options={
            "one": "One number: the mean temperature of all days",
            "count": "The number of days with each kind of sky",
            "right": "The mean temperature for each kind of sky, one number per group",
            "rows": "All the rows of the table sorted by sky, each day with its own temperature, from the coldest kind of sky to the warmest",
        },
        correct="right",
        why={
            "right": "Right: `groupby(\"sky\")` puts the rows with the same sky together, `[\"temp\"]` picks the column, and `.mean()` gives one number for each group. In this lesson, the groups are jobs, and the numbers the scores of their tasks. What would `.count()` give instead?",
            "one": "`df[\"temp\"].mean()` would give one number; `groupby(\"sky\")` splits the rows first. How many numbers come out? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "count": "Counting comes from `.count()` or `.size()`; this code ends in another method. What does `.mean()` give for each group? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "rows": "`groupby` gives one row for each group, not all the rows. What does `.mean()` do with the temperatures of one group? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en), you saw that a general-purpose technology can take decades to show in the numbers of a whole economy. But it does not touch every job in the same way. Which jobs does AI touch most, and where do the first effects show? Economists answer with an exposure index: they score the tasks of each job, and combine the scores into one number per job. With [One number per group: groupby](/course/open/data-groupby?lang=en), you build such an index yourself, compare it with an older index of automation risk, and look in which age group the change in jobs shows first.

    **An everyday example.** A bakery buys a machine that kneads dough. The baker still shapes, bakes and sells; only one task changes. But this year, the bakery hires no new apprentice, since kneading was the task it gave to beginners. The first sign of the machine is not a baker who leaves, but a starter who is never hired.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_first = L.guess(
        "first",
        question="Since late 2022, AI tools that write and code have spread fast. A study of payroll data in the United States looked at the jobs most exposed to AI. Where did employment drop first? Answer before you read on.",
        options={
            "old": "Among older workers, who find new tools harder to learn",
            "right": "Among young workers aged 22 to 25 in the most exposed jobs",
            "all": "Evenly across all ages and all jobs",
            "manual": "In jobs with hands-on work, such as cooks and electricians, since AI took over the planning of their days",
        },
        reveal="**Among young workers in the most exposed jobs.** In payroll data of millions of workers in the United States, Erik Brynjolfsson, Bharat Chandar and Ruyu Chen found that employment of workers aged 22 to 25 in AI-exposed occupations \"now stands 19% below where it would be\", while the number of older workers in the same jobs grew. In Exercise 3, `gap` compares jobs with high and low exposure within one age group.",
    )
    guess_first
    return (guess_first,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Exposure.** Which jobs does AI touch? Economists do not guess job by job: they split each job into tasks, score each task, and combine the scores into one number per job. That number is the **AI exposure** of the job: how much of its work AI could do or speed up. An exposure index lists it for many jobs. A high exposure does not say that a job disappears; it says that much of its work could change.

        **From whole jobs to tasks.** In 2013, the economists Carl Benedikt Frey and Michael Osborne set out to "estimate the probability of computerisation for 702 detailed occupations". They gave each whole job one chance that machines take it over, its automation risk, and concluded that "about 47 percent of total US employment is at risk". Later studies looked at tasks instead: a job is a bundle of tasks, and AI rarely takes over all of them.

        **GPTs are GPTs.** In 2023, Tyna Eloundou, Sam Manning, Pamela Mishkin and Daniel Rock published *GPTs are GPTs*, a play on words: language models such as GPT-4 as a general-purpose technology. They used O*NET, the American database of occupations with their tasks and activities. People scored each activity with a rubric, a fixed list of rules for giving a score, and GPT-4 applied the same rubric. A task counts as exposed when a large language model "would reduce the time required for a human to perform a specific DWA or complete a task by at least 50 percent"; a DWA is a detailed work activity of O*NET. Their estimate: "around 80% of the U.S. workforce could have at least 10% of their work tasks affected by the introduction of LLMs", and "approximately 19% of workers may see at least 50% of their tasks impacted". Exposure here is a possibility: what a model could do, not what employers do with it.

        **Use, not only possibility.** The **Anthropic Economic Index** of 10 February 2025 looked at how people actually use AI, in millions of conversations with the chatbot Claude. Its first finding: "AI usage primarily concentrates in software development and writing tasks". There were "approximately 36% of occupations using AI for at least a quarter of their associated tasks", but "only approximately 4% of jobs used AI for at least 75% of tasks". And the use split into help and takeover, "with 57% of tasks being augmented and 43% of tasks being automated".

        **Where it shows first.** An exposure index says where change could come; payroll data show where it came. Erik Brynjolfsson, Bharat Chandar and Ruyu Chen of the Stanford Digital Economy Lab looked at payroll data of ADP, a large American payroll company, covering millions of workers in the United States. The title of their study, *Canaries in the Coal Mine?*, refers to the birds that miners once took into coal mines: a canary reacted to bad air first, and warned the miners. In the version of 12 August 2026, they write that "employment of young workers (ages 22–25) in AI-exposed occupations now stands 19% below where it would be", in jobs "such as software development and customer service". That is a relative drop, measured against how employment would have gone otherwise. In the same jobs, "every older age group had grown, by as much as 11% for workers aged 35–40". And "The declines are concentrated where AI is used to automate work", while "we do not find this same pattern in jobs where AI is used to complement workers".

        **Why the young?** A likely explanation, not a measurement: starters often do the tasks that are easiest to describe and hand over, the same tasks AI does well, while experienced workers bring know-how that is hard to write down. A firm that uses AI for such tasks can simply hire fewer starters. Nobody has to be fired for the drop to show.

        **From research to code.** The course turns these ideas into three functions on made-up data. `exposure` makes an exposure index: the mean score of the tasks of each job, with `groupby`. `rank_of` gives the place of a job in an index, so that you can compare the old automation risk with the new exposure: which jobs swap places? And `gap` compares, within one age group, the mean change in jobs with high exposure with the mean change in jobs with low exposure.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** On top, the five made-up tasks of the bookkeeper with their scores: 1 for entering invoices and matching bank statements, and 0.5 for preparing tax forms, answering client questions and checking receipts. The mean of the five scores, 0.7, is the exposure of the job. Below, the made-up mean change in the number of workers, in percent, for two age groups: at ages 22-25, jobs with high exposure shrank by 9 percent while jobs with low exposure grew by 5; at ages 35-40, jobs with high exposure grew by 7, and jobs with low exposure by 5.

        **The data in code.** `C.TASKS` is a table with the columns `job`, `task` and `score`: five made-up tasks for each of six made-up jobs, 30 rows. A score is 1 when a language model alone could halve the time of the task, 0.5 when it could with extra software around it, and 0 when it could not. `C.RISK` is a dict with a made-up automation risk for each job, in the spirit of Frey and Osborne, such as `C.RISK["cashier"]`, which is `0.95`. `C.EXPOSURE` is the exposure index of `C.TASKS`, also a dict, such as `C.EXPOSURE["writer"]`, which is `0.8`. `C.STARTERS` is a table with the columns `age`, `job`, `exposure` and `change`: for four age groups and six jobs, three with `"high"` exposure and three with `"low"`, the made-up change in the number of workers from late 2022 to mid 2025, in percent. `C.AGES` lists the four age groups.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI exposure** | AY-eye ik-SPOH-zhur | how much of the work in a job AI could do or speed up; it does not say yet whether the job shrinks | `C.EXPOSURE` |
        | **exposure index** | ik-SPOH-zhur IN-deks | one number per job, built from scores per task, such as the mean score of its tasks | `exposure` |
        | **task** | TASK | one piece of the work in a job, such as entering invoices | `C.TASKS` |
        | **automation risk** | aw-tuh-MAY-shun RISK | the chance that machines take over a whole job, as Frey and Osborne estimated in 2013 | `C.RISK` |
        | **O*NET** | OH-net | the American database of occupations with their tasks and activities, used by many exposure studies | |
        | **rubric** | ROO-brik | a fixed list of rules for giving a score, so that everyone scores in the same way | |
        | **early-career worker** | UR-lee kuh-REER WUR-ker | a worker at the start of a career, here aged 22 to 25 | `C.STARTERS` |
        | **percentage point** | per-SEN-tij POYNT | the difference between two percentages: from a drop of 9 percent to a rise of 5 is 14 percentage points | `gap` |
        """),
        L.watch_out("The tasks, scores, risks and changes in jobs are made up by the course: they show the ideas of the sources, not their measurements. The real studies score hundreds of occupations and thousands of tasks."),
        L.watch_out("Exposure is not job loss. A job with high exposure can shrink, grow or change: that depends on whether AI takes its tasks over or helps with them, and on what happens to prices and demand. The Canaries study found the drops where AI automates work, not where it complements workers."),
        L.watch_out("A study of a change that is still going on is a snapshot. The Canaries estimate went from 13 percent with data up to July 2025, to 16 with data up to September 2025, to 19 in the version of 12 August 2026. Look at the date, and at what a number is compared with."),
        L.watch_out("Payroll data show where employment changed, but not on their own why: other things changed in the same years as well. A pattern in data is a strong clue, not proof that AI caused it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To ask which jobs AI touches, and where it shows first:

        1. Split each job into tasks, such as the activities in O*NET.
        2. Score each task with a rubric: could AI do it, or make it much faster?
        3. Combine the scores per job into an exposure index, such as the mean.
        4. Compare the index with other indices, such as automation risk: which jobs swap places?
        5. Look in real data at who feels it first: compare jobs with high and low exposure within one age group, and follow them over time.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell counts the rows of the two tables, takes the mean score of all tasks, and shows the automation risk and the exposure of the cashier. Then it keeps the rows of the youngest age group, and counts its jobs per kind of exposure. Run the cell.
    """)
    return


@app.cell
def example_exposure():
    print(len(C.TASKS), len(C.STARTERS))
    print(C.TASKS["score"].mean())
    print(C.RISK["cashier"], C.EXPOSURE["cashier"])

    young = C.STARTERS[C.STARTERS["age"] == "22-25"]
    print(young.groupby("exposure").size())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.TASKS` has 30 rows, five tasks for each of the six jobs, and `C.STARTERS` has 24, six jobs in each of the four age groups. The mean score of all tasks is `0.5`. The cashier has an automation risk of `0.95`, the highest of the six, but an exposure of `0.3`: the old index and the new one disagree. `young` keeps the rows of the age group `"22-25"`, and `.size()` counts 3 jobs with `"high"` exposure and 3 with `"low"`. In Exercise 1, `exposure` makes the index; in Exercise 2, `rank_of` finds the place of a job in two indices; in Exercise 3, `gap` compares the two kinds of jobs within one age group.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_exposure():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. An exposure index

        `exposure(tasks)` gives the exposure of each job: the mean score of its tasks, rounded to 2 decimals, as a dict with the job as key. `tasks` is a table like `C.TASKS`, with the columns `job`, `task` and `score`. `per_job` should hold one number for each job; then `per_job.round(2)` rounds each number to 2 decimals, and `dict` turns the result into a dict. Replace the `...` with the mean of the column `score` for each value of `job`.

        The check calls `exposure(C.TASKS)`, which should give `{"bookkeeper": 0.7, "cashier": 0.3, "nurse": 0.2, "programmer": 0.6, "truck driver": 0.4, "writer": 0.8}`. Then more cases, with tables in which jobs have fewer tasks among them.
        """),
        L.task("Make `per_job` the mean score of the tasks of each job."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exposure():
    box_exposure = L.code_box("exposure", lines=4)
    box_exposure
    return (box_exposure,)


@app.cell(hide_code=True)
def check_exposure(box_exposure):
    result_exposure = L.check("exposure", box_exposure.value)
    result_exposure
    return (result_exposure,)


@app.cell(hide_code=True)
def hints_exposure():
    L.hints(
        "exposure",
        [
            "`per_job` holds one number for each job. `groupby` groups the rows of `tasks` by a column, here `job`; then you pick the column `score`, and take its `mean` in each group. Which column goes between the round brackets, and which between the square ones?",
            "Check by hand for the writer: the scores of its tasks are 1, 1, 1, 0 and 1, together 4, and 4 divided by 5 tasks is 0.8. A hidden case has a chef with only three tasks, scored 0, 0.5 and 0: 0.5 divided by 3 tasks is 0.17.",
            "`    per_job = tasks.groupby(___)[___].mean()`",
        ],
        why="`tasks.groupby(\"job\")[\"score\"].mean()` divides the sum of the scores of each job by its own number of tasks. The check first shows `C.TASKS`, where every job has five tasks, so dividing the sum by 5 gives the same there; but for the chef with three tasks, `exposure` should give `0.17`, not `0.1`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rank_of():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Two indices, two rankings

        `rank_of(index, job)` gives the place of `job` when you list the jobs of `index` from the highest value to the lowest: place 1 for the highest. `index` is a dict like `C.EXPOSURE` or `C.RISK`, with a job as key and a number as value, and `job` is a job like `"programmer"`. `place` starts at 1. The loop goes through every job `other` in the index, and each job with a higher value pushes `job` one place down. Jobs with the same value share a place. Replace the `...` with a condition: the value of `other` in `index` is higher than the value of `job`.

        The check calls `rank_of(C.EXPOSURE, "programmer")`, which should give `3`. Then `rank_of(C.RISK, "programmer")`, which should give `4`. Then more cases, with jobs that have the same value among them.
        """),
        L.task("Make the condition hold when `other` has a higher value in `index` than `job`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rank_of():
    box_rank_of = L.code_box("rank_of", lines=7)
    box_rank_of
    return (box_rank_of,)


@app.cell(hide_code=True)
def check_rank_of(box_rank_of):
    result_rank_of = L.check("rank_of", box_rank_of.value)
    result_rank_of
    return (result_rank_of,)


@app.cell(hide_code=True)
def hints_rank_of():
    L.hints(
        "rank_of",
        [
            "`index[other]` is the value of the job `other`, `index[job]` the value of `job`, and `place` the place so far. Which sign says that one number is higher than another?",
            "Check by hand with `rank_of({\"a\": 0.5, \"b\": 0.5, \"c\": 0.2}, \"b\")`: no job has a higher value than `\"b\"`, so its place is 1, shared with `\"a\"`. And `\"c\"` comes after two jobs, so its place is 3.",
            "`        if index[other] ___ index[job]:`",
        ],
        why="`index[other] > index[job]` counts only the jobs with a higher value, so jobs with the same value share a place. The check first shows indices in which no two jobs have the same value, so counting other jobs with an equal value gives the same there; but `rank_of({\"a\": 0.5, \"b\": 0.5, \"c\": 0.2}, \"b\")` should give `1`, not `2`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Where it shows first

        `gap(table, age)` gives, for one age group, the mean change in jobs with high exposure minus the mean change in jobs with low exposure, in percentage points, rounded to 1 decimal. `table` is a table like `C.STARTERS`, and `age` is an age group like `"22-25"`. `rows` keeps the rows of that age group, and `means` holds, with `groupby` and `mean`, the mean `change` for each value of `exposure`: one number for `"high"`, and one for `"low"`. Like a dict, `means` gives the number of a group when you put its label between square brackets. Below zero, jobs with high exposure did worse than jobs with low exposure. Replace the `...` with the mean of `"high"` minus the mean of `"low"`.

        The check calls `gap(C.STARTERS, "22-25")`, which should give `-14.0`. Then `gap(C.STARTERS, "26-30")`, which should give `-5.0`. Then more cases, with the older age groups among them.
        """),
        L.task("Subtract the mean change of the jobs with low exposure from the mean change of the jobs with high exposure."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=5)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`means` holds the mean change of each group, `\"high\"` and `\"low\"` are its labels, and `round` rounds the gap to 1 decimal. How do you look up the number of one label in `means`?",
            "Check by hand for the age group 35-40: the jobs with high exposure changed by 8, 6 and 7 percent, a mean of 7; the jobs with low exposure by 5, 6 and 4, a mean of 5. The gap is 7 minus 5, so `2.0`: at this age, the jobs with high exposure grew more.",
            "`    return round(means[___] - means[___], 1)`",
        ],
        why="`means[\"high\"] - means[\"low\"]` is below zero when the jobs with high exposure did worse, and above zero when they did better. The check first shows the two youngest age groups, where the group `\"high\"` has the smallest mean, so the smallest mean minus the largest gives the same there; but `gap(C.STARTERS, \"35-40\")` should give `2.0`, not `-2.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up news site writes that a new study puts writers among the jobs most exposed to AI, and concludes that most writers will lose their work within a few years. A writer you know reads it, and asks whether it is time to switch careers.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does an exposure index say about this case?",
        options={
            "doom": "Switch now: high exposure means that the job disappears",
            "right": "It says how many tasks AI could touch, not whether the job shrinks; look at what happens to jobs, starters first",
            "safe": "Nothing changes, since an index is only a guess",
            "young": "Only young writers need to worry, since the Canaries study shows that every exposed job will cut its starters in the years to come, and that older workers in every job are safe",
        },
        correct="right",
        why={
            "right": "Right: an exposure index measures what AI could do with the tasks of a job, not what happens to the job. The Canaries study found drops where AI is used to automate work, not where it complements workers. Which tasks of a writer would AI help with, and which would stay?",
            "doom": "Exposure is about the tasks AI could do or speed up, not about jobs that disappear. What else decides whether a job shrinks?",
            "safe": "An index is an estimate, but the Canaries study saw real changes in jobs with high exposure. Who did they hit first?",
            "young": "The study found a drop for young workers in exposed jobs on average, in the data so far; it does not predict every job. What does it say about jobs where AI complements workers?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Like steam and electricity? AI as a general-purpose technology](/course/open/soc-general-purpose-technology?lang=en), you looked at how slowly a general-purpose technology shows in a whole economy; here, you looked at which jobs it touches and who feels it first, with the groups of [One number per group: groupby](/course/open/data-groupby?lang=en). By your `exposure`, the made-up writer has the highest exposure, 0.8, and the nurse the lowest, 0.2. By your `rank_of`, the cashier comes first in the made-up automation risk but fifth in exposure, and the writer fifth in risk but first in exposure. By your `gap`, jobs with high exposure did 14 percentage points worse than jobs with low exposure in the age group 22-25, and 2 points better in the age group 35-40. Next on the route of this domain comes *Does AI make work faster? Productivity studies*: what experiments measure when people work with AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_exposure, result_gap, result_rank_of):
    L.wrap_up(result_exposure, result_rank_of, result_gap, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
