# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-literacy-programme. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-literacy-programme", "en")
    C = L.checks   # modules_for, gaps and progress, the roles, modules, levels and people of the insurer, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_omnibus():
    quick_omnibus = L.choice(
        "quick-omnibus",
        question="Since the Digital Omnibus entered into force on 27 July 2026, what does Article 4 of the AI Act ask of providers and deployers?",
        options={
            "nothing": "Nothing; the duty was dropped",
            "right": "To take measures to support the AI literacy of their staff",
            "exam": "To make every member of staff pass a yearly AI exam",
            "level": "To ensure a sufficient level of AI literacy, shown by a certificate for each member of staff",
        },
        correct="right",
        why={
            "right": "Right: since 27 July 2026, providers and deployers \"shall take measures to support the development of AI literacy of their staff\", without a set level. Which measures fit which person?",
            "nothing": "The Omnibus softened Article 4, but the duty is still there. What does it ask now? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "exam": "Article 4 asks for no test: the Commission writes that it does not oblige anyone to measure what the staff know about AI. What does it ask instead? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "level": "That is close to the first wording, with \"ensure\", and even then a certificate was not needed. What changed with the Omnibus? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
        },
    )
    quick_omnibus
    return (quick_omnibus,)


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="The Commission names four steps to consider at least for AI literacy: a general understanding of AI in the organization, the role of the organization, the risk of its AI systems, and a fourth. Which is the fourth?",
        options={
            "exam": "A yearly exam for all staff",
            "cert": "A certificate from an approved course",
            "right": "Training built on that analysis, fit to what the staff know and to the context",
            "hours": "At least 16 hours of training a year for each member of staff, whatever the role, the risk of the systems or the context",
        },
        correct="right",
        why={
            "right": "Right: the fourth step builds the training on the first three, fit to what people know and to the context in which they use AI. What does that mean for people with different roles?",
            "exam": "The Commission asks for no exam. What does the fourth step build on? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "cert": "A certificate is not needed. What does the fourth step build on? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "hours": "The AI Act names no hours, and the same hours for everyone ignore the role and the context. What does the fourth step build on? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en), you saw that Article 4 of the AI Act asks providers and deployers to take measures for the AI literacy of their staff, fit to what the staff know and to the context. But what does that look like in an organization where one person builds a model, another decides with its output, and a third chooses which systems to buy? One course for everyone is easy to tick off, and easy to miss the point with. With the Python you know, you give each person the modules of every role the person has, find where people fall short of what a role asks for, and work out how far each person has come.

    **An everyday example.** In a restaurant kitchen, everyone learns to wash hands and to keep food cold. The cook also learns knife work and the allergens of each dish, the waiter how to answer a guest who asks about allergens, and the owner what the food inspector checks. A course with knife work for everyone would waste the time of the waiter, and leave the owner without the rules.
    """)
    return


@app.cell(hide_code=True)
def predict_modules():
    guess_modules = L.guess(
        "modules",
        question="In a made-up program, a decider needs the modules basics, limits and oversight, and a manager needs basics, limits, law and risk. A head of claims is both a decider and a manager. How many different modules does the head of claims need? Answer before you read on.",
        options={
            "three": "3, the modules of the decider",
            "right": "5",
            "seven": "7, the modules of both roles added up",
            "all": "All the modules of the program, since a person with two roles has to know everything",
        },
        reveal="**5.** Basics and limits count once, oversight comes from the decider, and law and risk come from the manager. In a set, each module is there only once: in Exercise 1, `modules_for` joins the modules of all the roles of a person.",
    )
    guess_modules
    return (guess_modules,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Role-based training.** One video for everyone treats all staff alike, but people work with AI in different ways. Role-based training gives each role the knowledge its work needs, at the level that work needs. Article 4 of the AI Act points the same way: providers and deployers take measures for the AI literacy of their staff, taking into account their "technical knowledge, experience, education and training and the context the AI systems are to be used in", and "considering the persons or groups of persons on whom the AI systems are to be used". The fourth step of the Commission says it too: "Concretely build their AI literacy actions on the preceding analysis".

        **Three roles.** The course sorts people by what they do with AI. A developer builds or adapts AI systems: the data, the training, the tests and the monitoring. A decider makes decisions with the output of an AI system, such as a claims handler at an insurer who reads the score of a model before paying out a claim; a decider needs to know where that output goes wrong, and when to overrule it. A manager decides which AI is used for what, with which risks and under which law. One person can have more than one role: a head of claims decides about claims and manages a team. The three roles are the way the course sorts; an organization can draw its own.

        **Long and Magerko.** In 2020, Duri Long and Brian Magerko, at Georgia Tech, went through 150 documents to pin down what AI literacy is. They define it as "a set of competencies that enables individuals to critically evaluate AI technologies", to communicate and work together with AI, and to "use AI as a tool online, at home, and in the workplace". They group 17 competencies under five questions: what AI is, what it can do, how it works, how it should be used, and how people perceive it. Among them are recognizing AI, the strengths and weaknesses of AI, the role of people in AI, data literacy and ethics. They add 15 design considerations for those who make learning materials.

        **DigComp 2.2.** For all citizens, the JRC, the research body of the European Commission, published DigComp 2.2 on 17 March 2022: the Digital Competence Framework for Citizens. It "provides a common understanding of what digital competence is", for digital competence in general, not for AI alone, and this version adds "more than 250 new examples of knowledge, skills and attitudes".

        **The AILit Framework.** The OECD and the European Commission drafted an AI Literacy Framework in May 2025, asked for comments, with more than 2,000 respondents from more than 100 countries, and presented it on 18 June 2026. It has "19 competences organised around knowledge, skills and attitudes", in four domains: Engage with AI, Create with AI, Manage AI and Shape AI. Its levels run from basic to intermediate to advanced. It is written "for primary and secondary education", so an employer borrows its building blocks, not its lessons.

        **From frameworks to a program.** A framework says what people could know; a program says who learns what, and how far. The course builds a made-up program for a made-up insurer in three steps. First, a role matrix lists the modules of each role, and a person gets the modules of every role the person has. Second, each role asks for a level in each of its modules, from 1, basic, to 3, advanced, and a skills scan gives the level each person has now, from 0, none, to 3; a module where a person is below the target level is a gap. Third, a record of the modules done, as the Commission suggests: "Organisations can keep an internal record of trainings". The progress of a person is the share of the planned modules done. The names of the levels are those of the AILit Framework; the 0 is the course's.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The role matrix of the course's made-up program: a row for each of the seven modules, with a few words on what it covers, and a column for each role. The dots in a cell give the level the role asks for: one dot for basic, two for intermediate, three for advanced; a dash means the role does not need the module. Every role needs basics and limits; only the developer needs data and building, only the decider oversight, and only the manager law and risk. At the bottom, the three frameworks the program borrows from.

        **The data in code.** `C.ROLES` is the list of the three roles: `["developer", "decider", "manager"]`, and `C.MODULES` the list of the seven modules. `C.MATRIX` is the role matrix, a dict with a list of modules for each role, such as `C.MATRIX["decider"]`, which is `["basics", "limits", "oversight"]`. `C.TARGETS` gives, for each role, a dict with the target level of each of its modules, such as `C.TARGETS["decider"]`, which is `{"basics": 1, "limits": 2, "oversight": 3}`. `C.ROLES_OF` gives the roles of five made-up people at an insurer, by job title, such as `C.ROLES_OF["head of claims"]`, which is `["decider", "manager"]`. `C.LEVELS` gives the level each person has now in each of the seven modules, `C.DONE` the set of modules each person has done, and `C.PLAN` the set of modules each person needs. The frameworks come from the sources; the modules, levels, people and records are made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **role-based training** | ROHL-bayst TRAY-ning | training that gives each role the modules and the levels its work needs, instead of one course for everyone | `C.MATRIX` |
        | **role matrix** | ROHL MAY-triks | a table with the modules each role needs | `C.MATRIX["decider"]` |
        | **target level** | TAR-git LEV-ul | the level a role asks for in a module, here from 1, basic, to 3, advanced | `C.TARGETS["decider"]["oversight"]` gives `3` |
        | **gap** | GAP | a module where the level of a person is below the target level | `"oversight"` |
        | `set(a_list)` | | a set with the items of a list, each once | `set(["law", "law"])` gives `{"law"}` |
        | `a & b`, <code>a &#124; b</code> | | the items in both sets, and the items in at least one of the two | `{"law"} & {"law", "risk"}` gives `{"law"}` |
        | `round(x)` | | the whole number nearest to `x` | `round(66.7)` gives `67` |
        """),
        L.watch_out("This lesson is not legal advice. Article 4 and the frameworks are summarized here as the course read them on 3 December 2026. The modules, the role matrix, the levels, the insurer and its people are made up by the course: the AI Act names no modules and no levels."),
        L.watch_out("A framework is not a program. The AILit Framework is written for schools and DigComp for all citizens; neither says which role in an organization needs which module, at which level. That choice stays with the organization."),
        L.watch_out("A module done is not a level reached. The claims handler did the limits module and still has level 1 of the 2 the role asks for: progress counts what was done, and gaps what is still missing."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To set up an AI literacy program by role:

        1. List the roles in the organization by what people do with AI: build it, decide with its output, or decide about its use.
        2. For each role, choose the modules, with frameworks such as those of Long and Magerko, DigComp 2.2 and the AILit Framework as building blocks, and the target level of each module.
        3. Give each person the modules of every role the person has, each module once.
        4. Find where each person stands, and mark the gaps: the modules below the target level.
        5. Keep a record of what is done, follow the progress, and look again when a role, a system or the law changes.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the roles of the head of claims and the modules of a decider. Then it compares the level of the claims handler in oversight with the target level of a decider, shows what the analyst has done next to the size of the analyst's plan, and rounds a share. Run the cell.
    """)
    return


@app.cell
def example_roles():
    print(C.ROLES_OF["head of claims"])
    print(C.MATRIX["decider"])
    print(C.LEVELS["claims handler"]["oversight"], C.TARGETS["decider"]["oversight"])
    print(sorted(C.DONE["analyst"]), len(C.PLAN["analyst"]))
    print(round(100 * 2 / 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The head of claims has two roles, `decider` and `manager`, and a decider needs 3 modules: `basics`, `limits` and `oversight`. The claims handler has level `2` in oversight, and the decider asks for `3`: one level short, so oversight is a gap. `sorted(...)` makes a list of a set, from A to Z: the analyst has done 3 modules of a plan of `4`. And `round(100 * 2 / 3)` gives `67`: 2 of 3 is 67 percent, rounded. In Exercise 1, `modules_for` gives the modules of all the roles of a person; in Exercise 2, `gaps` finds the modules below the target level; in Exercise 3, `progress` gives the share of the plan a person has done.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_modules_for():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which modules does a person need?

        `modules_for(roles, matrix)` gives the set of modules a person needs for all the roles the person has. `roles` is a list of roles like `C.ROLES_OF["head of claims"]`, and `matrix` a role matrix like `C.MATRIX`, with a list of modules for each role. `plan` starts as an empty `set()`, and the loop goes through the roles, one `role` at a time. Replace the `...` with `plan` joined with the modules of `role`, made into a set with `set(...)`.

        The check calls `modules_for(C.ROLES_OF["claims handler"], C.MATRIX)`, which should give `{"basics", "limits", "oversight"}`. Then `modules_for(C.ROLES_OF["analyst"], C.MATRIX)`, which should give `{"basics", "building", "data", "limits"}`. Then more cases, with people who have two roles and an empty list among them.
        """),
        L.task("Join the modules of each role to the plan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_modules_for():
    box_modules_for = L.code_box("modules_for", lines=6)
    box_modules_for
    return (box_modules_for,)


@app.cell(hide_code=True)
def check_modules_for(box_modules_for):
    result_modules_for = L.check("modules_for", box_modules_for.value)
    result_modules_for
    return (result_modules_for,)


@app.cell(hide_code=True)
def hints_modules_for():
    L.hints(
        "modules_for",
        [
            "`plan` holds the modules so far, and `set(matrix[role])` holds the modules of one `role`, as a set. Which sign gives the items in at least one of two sets?",
            "Check by hand with `modules_for(C.ROLES_OF[\"head of claims\"], C.MATRIX)`: the decider brings basics, limits and oversight, and the manager basics, limits, law and risk. Together, that makes five modules, with basics and limits once.",
            "`        plan = plan ___ set(matrix[role])`",
        ],
        why="`plan | set(matrix[role])` adds the modules of each role to what `plan` already holds. The check first shows people with one role, so `set(matrix[role])` alone gives the same there; but the head of claims has two roles, and `modules_for(C.ROLES_OF[\"head of claims\"], C.MATRIX)` should give five modules.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gaps():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where is a person short?

        `gaps(levels, target)` gives the modules where a person is below the level a role asks for, in the order of `target`. `levels` is a dict with the level of a person in each module, like `C.LEVELS["analyst"]`, and `target` a dict with the level a role asks for in each of its modules, like `C.TARGETS["developer"]`. The loop goes through the modules of the role, one `name` at a time, and each time the condition holds, `short.append(name)` adds the module to `short`. Replace the `...` with a condition: the level of the person in `name` is below the level the role asks for.

        The check calls `gaps(C.LEVELS["analyst"], C.TARGETS["developer"])`, which should give `["building"]`. Then `gaps(C.LEVELS["team lead"], C.TARGETS["manager"])`, which should give `["law", "risk"]`. Then more cases, with levels just below the target among them.
        """),
        L.task("Make the condition hold for a module below the target level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gaps():
    box_gaps = L.code_box("gaps", lines=7)
    box_gaps
    return (box_gaps,)


@app.cell(hide_code=True)
def check_gaps(box_gaps):
    result_gaps = L.check("gaps", box_gaps.value)
    result_gaps
    return (result_gaps,)


@app.cell(hide_code=True)
def hints_gaps():
    L.hints(
        "gaps",
        [
            "`levels[name]` is the level of the person in the module `name`, and `target[name]` the level the role asks for. Which sign says that one number is smaller than another?",
            "Check by hand with `gaps(C.LEVELS[\"analyst\"], C.TARGETS[\"developer\"])`: the analyst has 2 for basics where the developer asks for 2, 3 for limits where 2 is asked, 3 for data where 3 is asked, and 0 for building where 3 is asked. Only building is below, so the check expects `[\"building\"]`.",
            "`        if levels[name] ___ target[name]:`",
        ],
        why="`levels[name] < target[name]` holds for every module below its target, whatever the level. The check first shows people whose gaps are all at 0, so `levels[name] == 0` gives the same there; but the claims handler has 1 for limits where the decider asks for 2: `gaps(C.LEVELS[\"claims handler\"], C.TARGETS[\"decider\"])` should give `[\"limits\", \"oversight\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_progress():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How far has a person come?

        `progress(done, plan)` gives the share of the plan a person has done, as a whole percent. `done` is the set of modules a person has done, like `C.DONE["analyst"]`, and `plan` the set of modules the person needs, like `C.PLAN["analyst"]`, made with `modules_for`. An empty plan counts as done, so the first `if` gives `100`. Then `round(...)` makes a whole number of 100 times the count, divided by `len(plan)`. Replace the `...` with the number of modules in both `done` and `plan`.

        The check calls `progress(C.DONE["analyst"], C.PLAN["analyst"])`, which should give `75`. Then `progress(C.DONE["team lead"], C.PLAN["team lead"])`, which should give `25`. Then more cases, with a module done outside the plan and an empty plan among them.
        """),
        L.task("Count the modules that are both done and in the plan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_progress():
    box_progress = L.code_box("progress", lines=5)
    box_progress
    return (box_progress,)


@app.cell(hide_code=True)
def check_progress(box_progress):
    result_progress = L.check("progress", box_progress.value)
    result_progress
    return (result_progress,)


@app.cell(hide_code=True)
def hints_progress():
    L.hints(
        "progress",
        [
            "`done` and `plan` are sets, `len(...)` gives the number of items in a set, and `round(...)` is already there. Which sign gives the items that are in both sets?",
            "Check by hand with `progress(C.DONE[\"analyst\"], C.PLAN[\"analyst\"])`: the analyst did basics, limits and data, and the plan holds basics, limits, data and building. 3 of the 4 modules are in both, and 100 times 3, divided by 4, is 75, so the check expects `75`.",
            "`    return round(100 * len(done ___ plan) / len(plan))`",
        ],
        why="`len(done & plan)` counts only the modules that are done and in the plan. The check first shows people who did only modules of their plan, so `len(done)` gives the same there; but the claims handler did law as well, outside the plan: `progress(C.DONE[\"claims handler\"], C.PLAN[\"claims handler\"])` should give `67`, not `100`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up insurer meets Article 4 with one video of an hour on AI for all its staff: the analysts who build its claims model, the claims handlers who decide with its score, and the managers who chose the model. After the video, everyone ticks a box that says done.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What would a role-based program do differently?",
        options={
            "longer": "Show everyone a longer video that covers every module for every role",
            "experts": "Train only the analysts, since only they work with the model",
            "right": "Give each role the modules and levels its work needs, such as checking the score for those who decide with it",
            "exam": "Keep the one video, and add a hard exam with a certificate that each employee must pass before using any AI system at work",
        },
        correct="right",
        why={
            "right": "Right: role-based training starts from the work. The claims handler needs to know where the score goes wrong and when to overrule it, the analyst how to build and test the model, and the manager the risks and the law. Which of your three functions finds what each person still lacks?",
            "longer": "A longer video gives everyone more of what most of them do not need, and still checks nothing. What does each role need?",
            "experts": "The claims handlers decide with the score, so they deal with the model too, and Article 4 concerns everyone who deals directly with an AI system. What does each role need?",
            "exam": "The Commission writes that a certificate is not needed, and an exam on one general video still misses what each role needs. What would fit each role?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en), Article 4 asked for measures that fit the people and the context; here, you turned that into a program by role. By your `modules_for`, the five people of the insurer need 22 modules in all, from 3 for the claims handler to 6 for the data lead, who has two roles. By your `gaps`, there are 9 gaps over 7 pairs of person and role, and as a manager, the head of claims lacks only law. By your `progress`, 13 of the 22 planned modules are done, and the claims handler is at 67, not 100, since the law module was outside the plan. Next on the route of this domain comes *Tasks, not jobs: automation and augmentation*: how AI changes the tasks within a job.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_gaps, result_modules_for, result_progress):
    L.wrap_up(result_modules_for, result_gaps, result_progress, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
