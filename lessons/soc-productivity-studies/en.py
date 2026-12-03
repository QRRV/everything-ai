# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-productivity-studies. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-productivity-studies", "en")
    C = L.checks   # effect, effect_by_level and points, the made-up agents and consultants, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en) and [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_exposure():
    quick_exposure = L.choice(
        "quick-exposure",
        question="An exposure index gives a made-up writer 0.8 and a made-up nurse 0.2. What does that say?",
        options={
            "loss": "Writers will lose their jobs four times as fast as nurses",
            "right": "AI could do or speed up much more of the tasks of the writer than of the nurse",
            "use": "Writers use AI four times as much as nurses",
            "pay": "Writers earn more, since every study since 2013 found that jobs with a high exposure pay better, whatever the country",
        },
        correct="right",
        why={
            "right": "Right: exposure is about the tasks AI could touch, not about what happens to the job. Whether AI makes the work of a writer faster in practice is what an experiment measures. How would you set one up?",
            "loss": "Exposure is about the tasks AI could do or speed up, not about jobs that disappear. What does 0.8 measure? See [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en).",
            "use": "An exposure index says what AI could do with the tasks of a job; how much people actually use AI is a different measure, such as the Anthropic Economic Index. What does the index measure? See [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en).",
            "pay": "An exposure index scores tasks, and says nothing about pay. What do the scores measure? See [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en).",
        },
    )
    quick_exposure
    return (quick_exposure,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Five agents resolve 2, 2, 3, 3 and 15 issues in an hour. Which number describes a typical agent best?",
        options={
            "right": "The median, 3, since one outlier pulls the mean up",
            "mean": "The mean, 5, since it uses every value",
            "max": "15, the highest value",
            "std": "The standard deviation, since it says how far the values lie from the mean, and that is what a typical agent is",
        },
        correct="right",
        why={
            "right": "Right: the median is the middle value, and one agent at 15 does not move it, while the mean, 5, is pulled up by that one agent. When would you still want the mean, which counts every issue resolved?",
            "mean": "The mean uses every value, so one agent at 15 pulls it up to 5, above four of the five agents. Which number stays in the middle? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "max": "15 is one agent far above the rest, an outlier. Which number describes the middle? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "std": "The standard deviation says how far the values spread, not where the middle lies. Which number gives the middle? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en), you saw which jobs AI could touch, and where the first changes in jobs show. But does AI actually make people work faster, or better? Exposure says what AI could do; an experiment measures what happens when people work with it. In this lesson, you read three experiments that give mixed answers, and you compute their kind of numbers yourself, with the means of [Describing data: mean, median and spread](/course/open/stats-describe?lang=en): the effect of AI in percent, the effect per level of experience, and a difference in percentage points.

    **An everyday example.** A runner buys new shoes, and the next week runs a minute faster. Did the shoes do it? Maybe, or maybe the runner trained more, or the weather was cooler. You only know what the shoes do when chance decides who runs in the new shoes and who in the old ones, and you compare many runners.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_slower = L.guess(
        "slower",
        question="In early 2025, 16 experienced developers worked on tasks in large open-source projects of their own. For each task, chance decided whether AI tools were allowed. Beforehand, the developers expected AI to save them about a quarter of their time. What did the measurement show? Answer before you read on.",
        options={
            "quarter": "About 24 percent faster, as they expected",
            "more": "Even faster than they expected: about 40 percent",
            "right": "They took about 19 percent longer with AI than without",
            "same": "No difference at all, since experienced developers hardly use the tools they are allowed to use",
        },
        reveal="**They took about 19 percent longer.** METR, the research group that ran the study, writes: \"When developers are allowed to use AI tools, they take 19% longer to complete issues\". Afterwards, the developers still estimated that AI had made them 20 percent faster. In Exercise 1, `effect` compares the mean of a group with AI with the mean of a group without.",
    )
    guess_slower
    return (guess_slower,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Productivity.** Productivity is how much work gets done per unit of time, such as the number of customer questions a support agent resolves per hour. The effect of AI on productivity is the change when people work with AI, compared with the same work without AI.

        **Why an experiment.** Suppose a firm gives an AI tool to its best team first, and that team gets more done. Was it the tool, or the team? An **experiment** changes one thing on purpose, keeps the rest the same, and measures what happens. In a **randomized controlled trial**, or RCT, chance decides who works with AI and who works without; the group without AI is the **control group**. Since chance made the groups, they differ only by chance, and the difference in outcome shows the effect of AI.

        **Customer support.** Erik Brynjolfsson, Danielle Li and Lindsey Raymond studied an AI assistant for the chats of support agents at one firm, "using data from 5,179 customer support agents." Their main result: "Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average", "including a 34% improvement for novice and low-skilled workers", "but with minimal impact on experienced and highly skilled workers." The authors "provide suggestive evidence that the AI model disseminates the best practices of more able workers" and "helps newer workers move down the experience curve": the assistant passes on what the best agents do, so that new agents learn faster. The study appeared as a working paper in April 2023, and in *The Quarterly Journal of Economics* in 2025.

        **Skill leveling.** When AI helps the least experienced workers most, the gap between them and the most experienced workers narrows. This pattern is called **skill leveling**. It does not mean that everyone ends up equally good, nor that experience stops mattering; it means that a tool can carry part of the know-how of the best workers to the rest.

        **The jagged frontier.** Fabrizio Dell'Acqua, Ethan Mollick and seven other researchers ran an experiment with Boston Consulting Group, a consulting firm: "The pre-registered experiment involved 758 consultants", about 7 percent of the consultants of the firm without a management role. Pre-registered means that the researchers wrote down beforehand what they would measure, and how. They describe how "the capabilities of AI create a “jagged technological frontier” where some tasks are easily done by AI," while other tasks, which seem just as hard, lie beyond it. On tasks inside the frontier, consultants with AI were more productive: "they completed 12.2% more tasks on average", worked "25.1% more quickly", and delivered "more than 40% higher quality compared to a control group". On a task outside the frontier, consultants using AI "were 19 percentage points less likely to produce correct solutions compared to those without AI." Here too, the consultants in the bottom half by skill gained most: 43 percent, against 17 percent for the top half.

        **Experienced developers.** METR, a research group that studies what AI models can do, ran an RCT in which "16 developers with moderate AI experience complete 246 tasks in mature projects", large open-source projects of their own. "Each task is randomly assigned to allow or disallow usage of early 2025 AI tools." The tools were "primarily Cursor Pro with Claude 3.5/3.7 Sonnet—frontier models at the time of the study". Before the study, "developers forecast that allowing AI will reduce completion time by 24%." After it, "developers estimate that allowing AI reduced completion time by 20%." The measurement said the opposite: "When developers are allowed to use AI tools, they take 19% longer to complete issues". METR calls its result "a snapshot of early-2025 AI capabilities in one relevant setting", and by now, its page says: "These results are out of date." In February 2026, METR published new data on the tools of late 2025.

        **Three answers.** Plus 14 percent for support agents, plus or minus for consultants depending on the task, and minus 19 percent for experienced developers. The experiments measured different people, new and experienced; different tasks, inside and outside the frontier, or in large projects the developers knew well; different tools; and different moments. A single number rarely holds for every job.

        **From research to code.** The course turns these ideas into three functions on made-up data. `effect` computes a relative effect: the mean with AI divided by the mean without, minus 1, in percent. `effect_by_level` does the same for each level of experience, so that you can see skill leveling. And `points` computes a difference in percentage points between two shares of correct answers, as in the experiment with the consultants.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** For each study, a bar per number it reports, from a zero line. Support agents resolved 14 percent more issues per hour, novice and low-skilled agents 34 percent more, and experienced and highly skilled agents hardly more. Consultants were 25.1 percent faster and more than 40 percent better on tasks inside the frontier, but 19 percentage points less often correct on a task outside it. Experienced developers expected to save 24 percent of their time, felt afterwards that they had saved 20 percent, and took 19 percent more time. For the developers, a bar to the right means more time per task: slower.

        **The data in code.** `C.WITH_AI` and `C.WITHOUT` are lists with the made-up issues resolved per hour by the agents of one made-up support center, the north: 8 agents with an AI assistant, 10 without. `C.CENTERS` is a dict with three made-up centers, `"north"`, `"south"` and `"east"`, each with a pair of such lists. `C.AGENTS` is a table with the columns `level`, `group` and `resolved`: 20 made-up agents, each with a level of experience, `"novice"`, `"middle"` or `"experienced"`, a group, `"ai"` or `"control"`, and the issues it resolves per hour. `C.LEVELS` lists the three levels. `C.INSIDE_AI`, `C.INSIDE`, `C.OUTSIDE_AI` and `C.OUTSIDE` are lists of zeros and ones: the answers of 10 made-up consultants with AI and 10 without, on a task inside the frontier and on a task outside it, with 1 for a correct solution.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **productivity** | proh-duk-TIV-ih-tee | how much work gets done per unit of time, such as issues resolved per hour | `C.WITH_AI` |
        | **experiment** | ik-SPER-ih-ment | a planned test: change one thing on purpose, keep the rest the same, and measure what happens | |
        | **randomized controlled trial** (RCT) | RAN-duh-mized kun-TROHLD TRY-ul | an experiment in which chance decides who gets the treatment, here AI, so that the groups differ only by chance | |
        | **control group** | kun-TROHL GROOP | the group without the treatment, to compare with | `C.WITHOUT` |
        | **relative effect** | REL-uh-tiv ih-FEKT | the change as a share of the value without AI, in percent: from 2.0 to 2.28 is 14 percent | `effect` |
        | **skill leveling** | SKIL LEV-uh-ling | AI helps the least experienced workers most, so that the gap between workers narrows | `effect_by_level` |
        | **jagged frontier** | JAG-id frun-TEER | the uneven border between tasks AI does well and tasks it fails at; tasks that seem equally hard can lie on different sides of it | `points` |
        """),
        L.watch_out("The agents, their numbers per hour and the answers of the consultants are made up by the course: they show the ideas of the sources, not their measurements."),
        L.watch_out("Each experiment measured one kind of worker, task, tool and moment: support agents at one firm, consultants of one firm, experienced developers in their own large projects with tools of early 2025. A number from one study does not carry over to every job."),
        L.watch_out("AI tools change fast. METR calls its result a snapshot of early 2025, and its page now says that the results are out of date. Look at the date and the tool before you use a number."),
        L.watch_out("Feeling faster is not being faster: the developers estimated that AI saved them 20 percent of their time, while the measurement showed 19 percent more time. Only a comparison with a control group shows the effect."),
        L.watch_out("A relative effect in percent and a difference in percentage points are not the same. From 70 to 90 percent correct is 20 percentage points more, but about 29 percent more. Look at which of the two a study reports."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To find out whether AI makes work faster or better:

        1. Pick what you measure, such as issues resolved per hour, or the share of correct answers.
        2. Let chance decide who works with AI and who works without: the control group.
        3. Compare the means: divide for a relative effect in percent, or subtract two shares for a difference in percentage points.
        4. Split by group, such as the level of experience: who gains most?
        5. Read the date, the tool and the tasks before you carry a number over to other work.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell takes the mean of the two lists of the north with `np.mean`, rounded to 2 decimals, and their median with `np.median`. Then it counts the rows of `C.AGENTS` for each level, and shows the share of correct answers of the consultants with AI, inside and outside the frontier. Run the cell.
    """)
    return


@app.cell
def example_productivity():
    import numpy as np

    print(round(np.mean(C.WITH_AI), 2), np.mean(C.WITHOUT))
    print(np.median(C.WITH_AI), np.median(C.WITHOUT))

    print(C.AGENTS.groupby("level").size())
    print(np.mean(C.INSIDE_AI), np.mean(C.OUTSIDE_AI))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        In the north, agents with AI resolve `2.28` issues per hour on average, and agents without AI `2.0`. The medians are the same, `2.28` and `2.0`, since the values of each list lie evenly around the middle. `C.AGENTS` holds 7 novice agents, 7 middle agents and 6 experienced agents. With AI, 9 of 10 consultants are correct inside the frontier, a share of `0.9`, and 6 of 10 outside it, `0.6`. In Exercise 1, `effect` turns two means into an effect in percent; in Exercise 2, `effect_by_level` does it for each level of experience; in Exercise 3, `points` subtracts two shares.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_effect():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The effect in percent

        `effect(with_ai, without)` gives the effect of AI in percent: how much higher the mean of `with_ai` is than the mean of `without`, as a share of the mean of `without`, rounded to 1 decimal. `with_ai` and `without` are lists of numbers, such as `C.WITH_AI` and `C.WITHOUT`, and the two lists can differ in length. The first line imports `numpy` as `np`. `gain` should be a share, such as 0.14 for 14 percent more; the `return` line multiplies it by 100 and rounds it. Replace the `...` with the mean of `with_ai` divided by the mean of `without`, minus 1.

        The check calls `effect(C.WITH_AI, C.WITHOUT)`, which should give `14.0`. Then `effect([3.06, 3.36, 3.66], [3.0, 3.0, 3.2, 3.4, 3.4])`, which should give `5.0`. Then more cases, with a center where one agent is much faster than the rest among them.
        """),
        L.task("Make `gain` the mean of `with_ai` divided by the mean of `without`, minus 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect():
    box_effect = L.code_box("effect", lines=7)
    box_effect
    return (box_effect,)


@app.cell(hide_code=True)
def check_effect(box_effect):
    result_effect = L.check("effect", box_effect.value)
    result_effect
    return (result_effect,)


@app.cell(hide_code=True)
def hints_effect():
    L.hints(
        "effect",
        [
            "`np.mean` gives the mean of a list, `with_ai` holds the agents with AI and `without` the agents without, and `gain` is the share by which the first mean is higher. Which mean goes on top of the division, and what do you subtract to keep only the change?",
            "Check by hand for the north: the mean with AI is 2.28, and the mean without is 2.0. 2.28 divided by 2.0 is 1.14, minus 1 is 0.14, and the `return` line makes that `14.0`. A hidden case has a center in the east where one agent resolves 4 issues per hour: with AI, 1.0, 1.2, 1.4 and 4.0 have a mean of 1.9, against 1.1 without, so `effect` should give `72.7`.",
            "`    gain = np.mean(___) / np.mean(___) - 1`",
        ],
        why="`np.mean(with_ai) / np.mean(without) - 1` counts every issue resolved, those of a very fast agent included, and that fits the work a team gets done. The check first shows centers whose lists lie evenly around the middle, so the median gives the same there; but in the east, with one agent at 4.0, `effect` should give `72.7`, not `18.2`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effect_by_level():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who gains most?

        `effect_by_level(table, level)` gives the effect of AI in percent for the agents of one level of experience, rounded to 1 decimal. `table` is a table like `C.AGENTS`, and `level` is a level like `"novice"`. `rows` should keep the rows of `table` of that level. Then `means` holds, with `groupby` and `mean`, the mean of `resolved` for each value of `group`: one number for `"ai"`, and one for `"control"`. The `return` line turns the two into an effect in percent, as in Exercise 1. Replace the `...` with the rows of `table` in which the column `"level"` equals `level`.

        The check calls `effect_by_level(C.AGENTS, "novice")`, which should give `34.0`. Then more cases, with the other levels among them.
        """),
        L.task("Make `rows` the rows of `table` in which the column `\"level\"` equals `level`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect_by_level():
    box_effect_by_level = L.code_box("effect_by_level", lines=5)
    box_effect_by_level
    return (box_effect_by_level,)


@app.cell(hide_code=True)
def check_effect_by_level(box_effect_by_level):
    result_effect_by_level = L.check("effect_by_level", box_effect_by_level.value)
    result_effect_by_level
    return (result_effect_by_level,)


@app.cell(hide_code=True)
def hints_effect_by_level():
    L.hints(
        "effect_by_level",
        [
            "`table[\"level\"] == level` gives `True` for each row of the level, and `table[...]` with such a column of `True` and `False` between the square brackets keeps those rows. `rows` holds the result. How do you put the one inside the other?",
            "Check by hand for the experienced agents: the control group resolves 2.9, 3.0 and 3.1 issues per hour, a mean of 3.0, and the group with AI 2.93, 3.03 and 3.13, a mean of 3.03. 3.03 divided by 3.0 is 1.01, so the effect is `1.0`: almost nothing, against `34.0` for the novices.",
            "`    rows = table[table[___] == ___]`",
        ],
        why="`table[table[\"level\"] == level]` keeps the rows of the level the check asks for. The check first shows the novices, so keeping the rows of `\"novice\"` gives the same there; but `effect_by_level(C.AGENTS, \"experienced\")` should give `1.0`, not `34.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Inside and outside the frontier

        `points(with_ai, without)` gives the difference in the share of correct answers, with AI minus without, in percentage points, rounded to 1 decimal. `with_ai` and `without` are lists of zeros and ones, such as `C.INSIDE_AI` and `C.INSIDE`, with 1 for a correct solution. The mean of such a list is the share of ones: the share of correct answers. The first line imports `numpy` as `np`. `diff` should be the difference of the two shares, such as 0.2 for 20 points more; the `return` line multiplies it by 100 and rounds it. Below zero, consultants with AI were correct less often. Replace the `...` with the share of correct answers with AI minus the share without AI.

        The check calls `points(C.INSIDE_AI, C.INSIDE)`, which should give `20.0`. Then `points(C.OUTSIDE_AI, C.OUTSIDE)`, which should give `-20.0`. Then more cases, with groups of different sizes among them.
        """),
        L.task("Make `diff` the share of correct answers with AI minus the share without AI."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=7)
    box_points
    return (box_points,)


@app.cell(hide_code=True)
def check_points(box_points):
    result_points = L.check("points", box_points.value)
    result_points
    return (result_points,)


@app.cell(hide_code=True)
def hints_points():
    L.hints(
        "points",
        [
            "`np.mean` of a list of zeros and ones gives the share of ones, `with_ai` holds the consultants with AI and `without` the consultants without, and `diff` is the difference of the two shares. Which sign gives a difference?",
            "Check by hand with groups of different sizes: with AI, 7 of 8 consultants are correct, a share of 0.875; without, 8 of 12, a share of 0.667. The difference is 0.208, so `20.8` points. Dividing the difference of the counts, 7 minus 8, by the 8 of the first group would give `-12.5`.",
            "`    diff = np.mean(with_ai) ___ np.mean(without)`",
        ],
        why="`np.mean(with_ai) - np.mean(without)` divides each count of correct answers by the size of its own group. The check first shows groups of 10 consultants each, so dividing the difference of the counts by 10 gives the same there; but with 8 consultants with AI and 12 without, `points` should give `20.8`, not `-12.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up software company lets its programmers use a new AI coding tool for a month. Everyone says that the work feels much faster. Based on what the team says, the team lead wants to report to the board that the tool made the team 30 percent more productive.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What should the team lead do first?",
        options={
            "trust": "Report the 30 percent: the people who do the work know best how fast it goes",
            "right": "Measure: let chance decide which tasks are done with the tool, and compare the time per task with a control group",
            "survey": "Ask the team again, now with a survey on a scale from 1 to 10",
            "copy": "Report 14 percent instead, the number from the support study: a published experiment holds for every job and every tool, so it holds for programmers as well",
        },
        correct="right",
        why={
            "right": "Right: in the METR study, developers estimated that AI saved them 20 percent of their time, while the measurement showed 19 percent more time. Only a comparison with a control group shows the effect. What would you measure for this team?",
            "trust": "Feeling faster and being faster can differ: in the METR study, developers felt 20 percent faster and were 19 percent slower. What would show the real effect?",
            "survey": "A survey still measures what people feel, now as a number. What would show the time a task really takes?",
            "copy": "The support study measured support agents at one firm, with one tool, and experienced developers in the METR study were slower. Which number fits this team?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Which jobs are exposed, and where it shows first](/course/open/soc-exposure-and-starters?lang=en), you looked at which jobs AI could touch; here, you looked at what experiments measure when people work with AI, with the means and medians of [Describing data: mean, median and spread](/course/open/stats-describe?lang=en). By your `effect`, agents with AI in the made-up north resolve 14 percent more issues per hour, and in the east, one very fast agent pulls the effect up to 72.7 percent. By your `effect_by_level`, novices gain 34 percent and experienced agents 1: skill leveling. By your `points`, AI adds 20 percentage points of correct answers inside the frontier, and takes 20 away outside it. Next on the route of this domain comes *A boss made of code: algorithmic management*: what happens when software hands out, rates and pays the work.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_effect, result_effect_by_level, result_points):
    L.wrap_up(result_effect, result_effect_by_level, result_points, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
