# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-skills. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-skills", "en")
    C = L.checks   # skills_needed, skill_demand and task_share, the made-up jobs and programs, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_so_so():
    quick_so_so = L.choice(
        "quick-so-so",
        question="What is so-so automation?",
        options={
            "right": "Automation that replaces workers but adds little productivity",
            "new": "Automation that creates many new tasks for workers",
            "faster": "Any technology that makes each worker a little faster",
            "help": "AI built to work alongside people, so that more of the gains go to workers instead of to the owners of the machines",
        },
        correct="right",
        why={
            "right": "Right: so-so automation brings the displacement effect with hardly any productivity effect, as with many automated customer services. Which skills would people need in the tasks that remain?",
            "new": "New tasks bring labor back, with the reinstatement effect; so-so automation does the opposite. What does it do to workers? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
            "faster": "A technology that makes workers faster raises productivity, while so-so automation replaces workers and adds little. What sets it apart? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
            "help": "That describes augmentation, the way out of the Turing trap. What does so-so automation do instead? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
        },
    )
    quick_so_so
    return (quick_so_so,)


@app.cell(hide_code=True)
def quick_check_effects():
    quick_effects = L.choice(
        "quick-effects",
        question="Acemoglu and Restrepo split what technology does to labor demand. Which effect brings work back for people when new tasks appear?",
        options={
            "displacement": "the displacement effect",
            "trap": "the Turing trap",
            "right": "the reinstatement effect",
            "productivity": "the productivity effect, and only that one",
        },
        correct="right",
        why={
            "right": "Right: new tasks in which people are needed again bring labor back, the polar opposite of the displacement effect. Which skills do such new tasks ask for?",
            "displacement": "The displacement effect is negative: machines take over tasks of workers. Which effect works the other way? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
            "trap": "The Turing trap is the path of AI built to replace people, not an effect on labor demand. Which effect comes from new tasks? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
            "productivity": "The productivity effect comes from cheaper production, with or without new tasks. Which effect comes from the new tasks themselves? See [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en).",
        },
    )
    quick_effects
    return (quick_effects,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en), AI took over some tasks and left others, and new tasks could bring people back. But what should people learn to keep up? In this lesson, you see which skills employers expect to grow by 2030, why skills of working with people became worth more, and which training programs raise what people earn. Then you link the tasks of made-up jobs to the skills they ask for, count which skills the most workers need, and measure how much of a training program goes to what a job really needs.

    **An everyday example.** At a bank, a chatbot now answers the simple questions about a card. The people at the desk get the harder cases: an angry customer, an odd mistake, an answer the chatbot got wrong. Their work now asks less for knowing every rule by heart, and more for calm, judgment and checking what the chatbot said.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_training = L.guess(
        "training",
        question="In *The Future of Jobs Report 2025*, employers estimated how many of 100 workers will need training by 2030. How many do you think? Answer before you read on.",
        options={
            "few": "About 10 of 100, mostly in tech jobs",
            "third": "About 30 of 100",
            "right": "About 60 of 100, though not all will get it",
            "all": "All 100, since AI will change every job so much that no worker can keep doing the same work without a new course",
        },
        reveal="**About 60 of 100.** For 100 workers, the report counts: \"29 will require training and be upskilled within their current roles.\" Another 19 will learn new skills for another role, and \"11 will require training, but it will not be accessible to them in the foreseeable future;\". 29 plus 19 plus 11 is 59; that sum is the course's own.",
    )
    guess_training
    return (guess_training,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Skills on the move.** The World Economic Forum asks employers around the world what they expect for jobs and skills. In *The Future of Jobs Report 2025*: "Overall, employers expect 39% of workers’ core skills to change by 2030 (Figure 3.1)." The share was larger in the edition before: "it is down from 44% in 2023." The fastest risers are technical: "AI and big data top the list as the fastest-growing skills, followed closely by networks and cybersecurity" "and technological literacy." Human skills rise too: "creative thinking and two socio-emotional attitudes", resilience, flexibility and agility, and curiosity and lifelong learning, "are also seen as rising in importance." And "analytical thinking remains the top core skill for employers, with seven out of 10 companies considering it as essential." Skills of the hands go down: "Manual dexterity, endurance, and precision stands out with a notable anticipated net decline".

        **Who needs training.** For a group of 100 workers, the report expects that "41 will not require significant training by 2030;". Then "29 will require training and be upskilled within their current roles.": that is **upskilling**, learning more for the work you already do. "19 out of 100 workers will require training and will be reskilled and redeployed within their organization by 2030.": that is **reskilling**, learning new skills for different work. And "11 will require training, but it will not be accessible to them in the foreseeable future;". Together, 59 of 100 workers need training; the sum is the course's own.

        **Skills that work next to machines.** In *The Growing Importance of Social Skills in the Labor Market*, published in 2017, the economist David Deming writes: "The labor market increasingly rewards social skills." "Between 1980 and 2012, jobs requiring high levels of social interaction grew by nearly 12 percentage points" "as a share of the U.S. labor force." Meanwhile, "Math-intensive but less social jobs - including many STEM occupations - shrank by 3.3 percentage points". Why? The NBER summary of the paper puts it this way: "computers are still very poor at simulating human interaction." In the model of Deming, "social skills reduce coordination costs, allowing workers to specialize and work together more efficiently." And both together count most: "Employment and wage growth was particularly strong for jobs requiring high levels of both math skill and social skill." Skills that grow in value next to a technology, since it does them badly, are **complementary skills**: next to AI, think of judgment, care and dealing with people.

        **Training that pays off.** Not every course helps. In 2022, Lawrence Katz, Jonathan Roth, Richard Hendra and Kelsey Schaberg compared randomized trials of sector-focused programs in the US, which train people for jobs in one sector. The programs "combine upfront screening, occupational and soft skills training, and wraparound services", and "The programs work with local employers in targeted sectors to identify in-demand occupations". The result: "substantial and persistent earnings gains (11 to 40 percent) following training completion". In the second year after the lottery that decided who could join, the gains ran from 14 percent for WorkAdvance to 39 percent for Year Up. How? "Earnings gains are generated by getting participants into higher-wage jobs in higher-earning industries and occupations". The authors add that "the market may under-provide training in transferable skills useful at multiple employers in particular sectors.": a single firm hesitates to pay for skills its workers could take to a competitor.

        **What it means for AI.** Put together: the tasks AI takes over shift what a job asks for. What stays often asks for skills AI does badly, and the new work around AI asks for knowing how to use it and how to check it; the report of the World Economic Forum adds that "human oversight remains crucial even in areas where GenAI can provide assistance." Training works best when it starts from the tasks people really do and the work employers really need.

        **From research to code.** The course turns these ideas into three functions on made-up data. `skills_needed` keeps the skills of the tasks AI does not take over. `skill_demand` counts how many workers need each skill. And `task_share` measures how much of a training program goes to what a job needs.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Above, 100 workers as employers expect them by 2030: 41 need no significant training, 29 learn more in their own role, 19 learn new skills for another role, and 11 need training but will not get it. Below, the change in the share of US jobs from 1980 to 2012: jobs with a lot of social interaction grew by nearly 12 points, math-intensive but less social jobs shrank by 3.3.

        **The data in code.** `C.TASKS` is a dict of three made-up jobs, `"support agent"`, `"bookkeeper"` and `"nurse"`. Each job holds a list of tasks, and each task is a tuple `(task, ai_share, skill)`: the name of the task, the share of it AI can do, and the skill it asks for. `C.LIMIT` is `0.7`: in this lesson, AI takes a task over when it can do at least 70 percent of it, a rule made up by the course. `C.NEEDED` holds, for each job, the skills of the tasks that stay with people. `C.WORKERS` gives the made-up number of workers in each job, in thousands. `C.PROGRAMS` holds two made-up training programs, `"general"` and `"tasks"`, each a dict with the hours for each skill it teaches.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **upskilling** | UP-skil-ing | learning more for the work you already do | |
        | **reskilling** | ree-SKIL-ing | learning new skills for different work, often in another role | `task_share` |
        | **complementary skills** | kom-pluh-MEN-tuh-ree SKILZ | skills that grow in value next to a technology, since it does them badly, such as judgment and dealing with people | `skills_needed` |
        | **social skills** | SOH-shul SKILZ | skills of working with people: listening, explaining, working together | |
        | **sector-focused program** | SEK-tur FOH-kust PROH-gram | training for in-demand jobs in one sector, set up together with local employers | `C.PROGRAMS` |
        """),
        L.watch_out("The jobs, their tasks, the shares AI can do, the workers and the training programs are made up by the course: they show the ideas of the sources, not their measurements."),
        L.watch_out("The 39 percent and the 59 of 100 are what employers expect in a survey, not measurements of what will happen. Look at the date and at who was asked before you use the numbers."),
        L.watch_out("A skill that rises on a list is not a reason for everyone to learn the same thing: which skills a person needs depends on the tasks of their work."),
        L.watch_out("The trials of Katz and others measured programs in the US that screened people up front: the gains hold for those programs and their participants, not for every course."),
        L.watch_out("What AI does badly today can change: look again at the tasks of a job when the tools change."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To plan which skills to learn or to teach:

        1. List the tasks of the job, not just its title.
        2. For each task, ask how much of it AI can do.
        3. Keep the skills of the tasks that stay with people, and add the skill of working with the AI and checking it.
        4. Count which skills the most workers need, across jobs.
        5. Check that a training program spends its hours on those skills, together with employers who need them.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell goes through the tasks of the made-up support agent in `C.TASKS` and shows each task with the share AI can do and its skill. Then it shows `C.LIMIT` and the support agents in `C.WORKERS`, and the hours of the program `"general"` in `C.PROGRAMS`. Run the cell.
    """)
    return


@app.cell
def example_data():
    for task, ai_share, skill in C.TASKS["support agent"]:
        print(task, ai_share, skill)

    print(C.LIMIT, C.WORKERS["support agent"])

    for module, hours in C.PROGRAMS["general"].items():
        print(module, hours)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Each task gives three values. AI can do `0.9` of answering routine questions, which asks for `product knowledge`; of handling complaints, AI can do only `0.2`, and it asks for `empathy`. `C.LIMIT` is `0.7`, and there are `60` thousand support agents. The general program spends `6` hours on `AI history`, `12` on `coding` and `6` on `AI use`: 24 hours in all. In Exercise 1, `skills_needed` keeps the skills of the tasks below the limit; in Exercise 2, `skill_demand` counts the workers for each skill; in Exercise 3, `task_share` gives the share of the hours that goes to skills a job needs.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_skills_needed():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What stays with people?

        `skills_needed(tasks, limit)` gives the skills of the tasks that stay with people, in the order of `tasks`. `tasks` is a list like `C.TASKS["support agent"]`, with a tuple `(task, ai_share, skill)` for each task, and `limit` is the share from which AI takes a task over, such as `0.7`. `skills` starts as an empty list, and the loop goes through `tasks`: `task` is the name of a task, `ai_share` the share of it AI can do, and `skill` the skill it asks for. When the `if` holds, `skills.append(skill)` adds the skill to the list. Replace the `...` with the test of a task that stays with people: AI can do less of it than `limit`.

        The check calls `skills_needed(C.TASKS["support agent"], 0.7)`, which should give `["AI use", "empathy", "judgment"]`. Then `skills_needed(C.TASKS["bookkeeper"], 0.7)`, which should give `["communication", "judgment", "AI use"]`. Then more cases, with other limits among them.
        """),
        L.task("Make the `if` keep the tasks AI can do less of than `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skills_needed():
    box_skills_needed = L.code_box("skills_needed", lines=7)
    box_skills_needed
    return (box_skills_needed,)


@app.cell(hide_code=True)
def check_skills_needed(box_skills_needed):
    result_skills_needed = L.check("skills_needed", box_skills_needed.value)
    result_skills_needed
    return (result_skills_needed,)


@app.cell(hide_code=True)
def hints_skills_needed():
    L.hints(
        "skills_needed",
        [
            "`ai_share` is the share of a task AI can do, and AI takes a task over from `limit` on. A task stays with people when its share is below the limit. Which sign means smaller than?",
            "Check by hand for the support agent: answering routine questions is `0.9`, not below `0.7`, so it goes to AI; writing replies is `0.6`, so it stays, with `\"AI use\"`. Matching payments of the bookkeeper is exactly `0.7`: it goes to AI. A hidden case has the limit `0.5`: then `skills_needed(C.TASKS[\"support agent\"], 0.5)` should give `[\"empathy\", \"judgment\"]`.",
            "`        if ai_share ___ limit:`",
        ],
        why="`ai_share < limit` keeps exactly the tasks AI can do less of than the limit. The check first shows cases with the limit 0.7, so `ai_share < 0.7` gives the same there; but `skills_needed(C.TASKS[\"support agent\"], 0.5)` should give `[\"empathy\", \"judgment\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skill_demand():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which skills are wanted most?

        `skill_demand(needed, workers)` gives, for each skill, the workers of all jobs that need it, in thousands. `needed` is a dict like `C.NEEDED`, with a list of skills for each job, and `workers` is a dict like `C.WORKERS`, with the workers of each job. `demand` starts as an empty dict. The outer loop goes through `needed.items()`: `name` is a job, and `skills` its list of skills; the inner loop goes through `skills`, one `skill` at a time. The first time a skill comes by, `demand[skill]` starts at `0`. Replace the `...` with the count so far plus the workers of this job.

        The check calls `skill_demand({"nurse": ["empathy", "AI use", "communication"]}, C.WORKERS)`, which should give `{"empathy": 90, "AI use": 90, "communication": 90}`. Then `skill_demand({"pilot": ["judgment", "communication"], "cook": ["taste", "planning"]}, {"pilot": 5, "cook": 20})`, which should give `{"judgment": 5, "communication": 5, "taste": 20, "planning": 20}`. Then more cases, with skills that several jobs need among them.
        """),
        L.task("Make `demand[skill]` grow by the workers of the job `name`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skill_demand():
    box_skill_demand = L.code_box("skill_demand", lines=9)
    box_skill_demand
    return (box_skill_demand,)


@app.cell(hide_code=True)
def check_skill_demand(box_skill_demand):
    result_skill_demand = L.check("skill_demand", box_skill_demand.value)
    result_skill_demand
    return (result_skill_demand,)


@app.cell(hide_code=True)
def hints_skill_demand():
    L.hints(
        "skill_demand",
        [
            "`demand[skill]` is the count so far, `workers` is the dict of workers, and `name` is the job of this pass through the loop. How do you look up the workers of `name` in `workers`, and add them to the count?",
            "Check by hand for empathy: the support agents need it, `60` thousand, and the nurses too, `90` thousand, so `150`. A hidden case is `skill_demand(C.NEEDED, C.WORKERS)`, which should give `190` for `\"AI use\"`: all three jobs need it.",
            "`            demand[skill] = demand[skill] + ___[___]`",
        ],
        why="`demand[skill] + workers[name]` adds the workers of this job to what the skill already had. The check first shows cases where no skill comes back in a second job, so `workers[name]` alone gives the same there; but `skill_demand(C.NEEDED, C.WORKERS)` should give `150` for empathy, not `90`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_task_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Does the training fit the job?

        `task_share(program, needed)` gives the percentage of the hours of a training program that goes to skills a job needs, rounded to a whole number. `program` is a dict like `C.PROGRAMS["general"]`, with the hours for each skill it teaches, and `needed` is a list of skills like `C.NEEDED["support agent"]`. The loop goes through `program.items()`: `module` is a skill the program teaches, and `hours` its hours. `total` adds up all hours, and `useful` only the hours of skills in `needed`. `share` should hold the share of the hours that is useful; the `return` line multiplies it by 100 and rounds it. Replace the `...` with the share of the hours that goes to skills the job needs.

        The check calls `task_share(C.PROGRAMS["general"], C.NEEDED["support agent"])`, which should give `25`. Then `task_share(C.PROGRAMS["tasks"], C.NEEDED["support agent"])`, which should give `83`. Then more cases, with programs of other lengths among them.
        """),
        L.task("Make `share` the useful hours divided by all hours."),
    ])
    return


@app.cell(hide_code=True)
def exercise_task_share():
    box_task_share = L.code_box("task_share", lines=10)
    box_task_share
    return (box_task_share,)


@app.cell(hide_code=True)
def check_task_share(box_task_share):
    result_task_share = L.check("task_share", box_task_share.value)
    result_task_share
    return (result_task_share,)


@app.cell(hide_code=True)
def hints_task_share():
    L.hints(
        "task_share",
        [
            "`useful` holds the hours for skills the job needs, and `total` all hours of the program; `share` should hold the share of the hours that is useful. A share is a part divided by the whole: which one goes on top?",
            "Check by hand for the general program and the support agent: only `\"AI use\"` is useful, `6` of `24` hours, so `0.25`, and the `return` line makes `25` of it. A hidden case has a program of 10 hours that is all useful: then the answer should be `100`.",
            "`    share = ___ / ___`",
        ],
        why="`useful / total` is the share of the hours that goes to skills the job needs. The check first shows two programs of 24 hours, so `useful / 24` gives the same there; but a program of 10 useful hours should give `100`, not `42`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up city wants to prepare its 2,000 office workers for AI. A consultant offers three plans: one general online course for everyone, coding lessons for everyone, or a plan that starts from the tasks of each job. A fourth voice says to wait and see.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which plan fits the lesson best?",
        options={
            "general": "One general course on the history of AI, the same for everyone",
            "right": "Start from the tasks AI changes in each job, and train the skills those tasks need",
            "coding": "Coding lessons for all, since coding will be the most wanted skill in every job",
            "wait": "Wait until AI has taken over tasks, then retrain the people who lost their work as programmers, since only programmers will still be needed by then",
        },
        correct="right",
        why={
            "right": "Right: the lesson starts from tasks: what stays with people, which skills that asks for, and training tied to the work. Which tasks would you look at first in your own work?",
            "general": "A general course spends most of its hours on skills a job may not need, as the general program in Exercise 3 did. What would fit the work better?",
            "coding": "AI use tops the list in Exercise 2, but the human skills after it count more workers together, and not every job needs coding. What should the training start from?",
            "wait": "Waiting leaves people without training when their tasks change, and the programs that worked trained people for jobs employers needed. What could the city do earlier?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [So-so automation and the Turing trap](/course/open/soc-macroeconomics?lang=en), you weighed what AI does to work as a whole; here, you followed what it asks of people. By your `skills_needed`, AI takes over 5 of the 14 tasks of the made-up jobs, and what stays asks for empathy, communication, judgment and AI use. By your `skill_demand`, AI use tops the list with 190 thousand workers, but the three human skills after it reach 380 thousand together. By your `task_share`, the general program spends 25 percent of its hours on what the jobs need, and the program built from the tasks 50 to 83 percent. Next on the route of this domain comes *Learning with your own AI assistant*: an assistant that helps you learn, while the thinking stays with you.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_skill_demand, result_skills_needed, result_task_share):
    L.wrap_up(result_skills_needed, result_skill_demand, result_task_share, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
