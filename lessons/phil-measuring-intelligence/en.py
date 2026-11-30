# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-measuring-intelligence. Route: course/route/lessen/mens.yaml. Checks, the course's task and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-measuring-intelligence", "en")
    C = L.checks   # the course's task in the style of ARC, its grids, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_competent():
    quick_competent = L.choice(
        "quick-competent",
        question="In Levels of AGI, when does a system reach the level Competent on a task?",
        options={
            "any": "When it can do the task at all",
            "right": "When it does at least as well as the 50th percentile of skilled adults",
            "all": "When it does better than all people",
            "average": "When it does as well as an average person who never practiced the task, such as someone on a first try at a new game",
        },
        correct="right",
        why={
            "right": "Right: Competent means better than half of the people who are skilled at the task. A level says how well a system does a task now. In this lesson, you meet the view that this is not yet intelligence.",
            "any": "Doing a task at all lies closer to Emerging, the level below. Which bar did the paper set for Competent? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
            "all": "Better than all people is the top level, Superhuman. Which bar did the paper set for Competent? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
            "average": "The paper compares Competent with skilled adults, not with people who never practiced. Which bar did it set? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
        },
    )
    quick_competent
    return (quick_competent,)


@app.cell(hide_code=True)
def quick_check_general():
    quick_general = L.choice(
        "quick-general",
        question="In Levels of AGI, what makes a system general rather than narrow?",
        options={
            "fast": "It answers quickly",
            "right": "It reaches a level on a wide range of tasks, learning new skills included",
            "big": "It runs on a large computer",
            "data": "It learned from a huge amount of data from many sources, such as the whole web, so it has seen almost every kind of task",
        },
        correct="right",
        why={
            "right": "Right: the general column is for a \"wide range of non-physical tasks, including metacognitive tasks like learning new skills\". Learning new skills is what this lesson is about.",
            "fast": "Speed is not what the grid measures. What does the general column ask of a system? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
            "big": "The size of the computer is not part of the grid. What does the general column ask of a system? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
            "data": "Having seen many tasks is not the same as reaching a level on them. What does the general column ask of a system? See [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en).",
        },
    )
    quick_general
    return (quick_general,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In Levels of AGI, a system climbs by doing more tasks better. But how did it get its skill? A chess program can beat every person at chess because its makers put years of chess knowledge into it, or because it practiced on millions of games, and neither tells you how well it would learn a game it has never seen. In 2019, François Chollet, then at Google, argued that skill at a task does not measure intelligence, since enough built-in knowledge or enough practice can buy almost any skill. Chollet proposed to measure how efficiently a system learns new skills instead, and built a test for it: ARC, small puzzles on grids, each with a rule of its own. In this lesson, you meet the definition, the test and its results from 2019 to 2026, and you write two functions: one that solves a task in the style of ARC, and one that scores an answer the way ARC does.

    **An everyday example.** Two people speak Spanish well enough to order dinner and ask the way. One has lived in Spain for ten years; the other started three months ago. Today their skill is the same, and yet you would bet on the second one to pick up a third language faster. Skill shows where someone is; how quickly they got there says more about how they learn.
    """)
    return


@app.cell(hide_code=True)
def predict_kaggle():
    guess_kaggle = L.guess(
        "kaggle",
        question="In 2020, a competition on Kaggle invited anyone to build a program for the hidden tasks of ARC. What share of the tasks did the best program solve?",
        options={
            "few": "Almost none: under 1 percent",
            "right": "About 20 percent",
            "most": "About 80 percent",
            "all": "All of them: a program can try every possible rule on grids of ten colors, so the tasks fell in the first week",
        },
        reveal="**About 20 percent.** The winner, who went by the name icecuber, solved 20 percent of the hidden tasks. According to the organizers, no approach based on deep learning scored above 1 percent, and four years later the best score in a competition had only reached 33 percent. People do much better: in a study from 2024, 1,729 people solved on average 64.2 percent of the public evaluation tasks, with three attempts per task.",
    )
    guess_kaggle
    return (guess_kaggle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Skill is not intelligence.** Chollet's definition reads: "The intelligence of a system is a measure of its skill-acquisition efficiency over a scope of tasks, with respect to priors, experience, and generalization difficulty." Right after it: "It is distinct from skill itself: skill is merely the output of the process of intelligence." Skill is what a system can do now; intelligence is how much new skill it gets out of what it was given. Generalization difficulty is how far a new task lies from anything the system has seen: learning a task that is very different from all earlier ones counts for more.

        **What you can buy.** In Chollet's words: "unlimited priors or unlimited training data allow experimenters to “buy” arbitrary levels of skills for a system, in a way that masks the system’s own generalization power." Priors are the knowledge a system starts with, built in by its makers or, in people, by evolution; experience is the data or practice it gets on the way. With enough of either, a system can look skilled without learning anything new. A fair test, then, lists the priors it assumes, and gives every test-taker the same small amount of experience.

        **ARC.** Chollet's test is the Abstraction and Reasoning Corpus, ARC for short, now called ARC-AGI. Each task is a handful of grids: a few demonstrations, each a pair of an input and its output, 3.3 on average, and a test input. The test-taker works out the hidden rule from the demonstrations and builds the output for the test input, cell by cell. A grid has between 1x1 and 30x30 cells, and each cell has one of 10 colors. The first version had 400 training tasks and 600 evaluation tasks, of which 200 were kept private, so nobody could practice on them. Only an output that is right in every cell counts, and the test-taker had three trials per test input, later two.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The task in the picture is the course's own, and much easier than a real ARC task: each input has a frame, and its output is what lies inside the frame. Real tasks ask for other rules, such as filling closed shapes or continuing a pattern, and every task has its own.

        **Core Knowledge.** ARC lists the priors it assumes, and keeps them "as close as possible to Core Knowledge priors": the knowledge that, according to research on babies and young children, people have from very early on. ARC's list has four groups: objects, goals that an agent pursues, numbers and counting, and basic geometry and topology. "All quantities featured in ARC are smaller than approximately 10." Everything else that people learn stays out, such as language: ARC avoids "acquired knowledge such as language".

        **People and programs.** In 2019, Chollet wrote: "A typical human can solve most of the ARC evaluation set without any previous training." In a study from 2024, Solim LeGris and others at New York University gave all 800 public tasks to 1,729 people. On the evaluation tasks, they solved 64.2 percent on average with three attempts, and 790 of the 800 tasks were solved by at least one person. Programs had a much harder time:

        | When | What happened |
        |---|---|
        | 2019 | Chollet publishes the definition and ARC. |
        | 2020 | First competition on Kaggle: best score 20 percent. |
        | 2024 | ARC Prize: best shared solution 53.5 percent on the private tasks, by the ARChitects; MindsAI reached 55.5 percent and did not share its solution. Nobody won the grand prize for 85 percent. |
        | December 2024 | OpenAI's o3, trained on the public training tasks, scores 75.7 percent on the semi-private tasks, a set kept apart for testing, and 87.5 percent with 172 times as much compute. |
        | March 2025 | ARC-AGI-2, with harder tasks: every task was solved by at least 2 people in 2 attempts or fewer; o3 scores an estimated 4 percent. |
        | 2025 | ARC Prize 2025: best score 24.03 percent on ARC-AGI-2, by NVARC. |
        | March 2026 | ARC-AGI-3, games without instructions: people score 100 percent, the best AI systems 0.51 percent. |
        | September 2026 | GPT-6 Astra scores 62.7 percent on the semi-private games of ARC-AGI-3. |

        **Doubts.** Several doubts follow from Chollet's own rules. In 2019, Chollet wrote: "It should not be possible to “buy” performance on the benchmark by sampling unlimited training data." Yet o3 was trained on the public training tasks, and its highest score took 172 times as much compute: you can ask whether that buys skill. About the result, Chollet wrote: "Passing ARC-AGI does not equate to achieving AGI, and, as a matter of fact, I don't think o3 is AGI yet." ARC Prize wrote the same about GPT-6 Astra: "we are not claiming that it is AGI." And ARC tests one kind of learning, puzzles on grids, while the definition speaks of "a scope of tasks": a high score shows efficient learning on ARC, not on everything.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **skill-acquisition efficiency** | skill-ak-wih-ZISH-un ih-FISH-un-see | Chollet's measure of intelligence: how much new skill a system gains from its priors and experience, over a range of tasks; the same skill from less experience is more intelligent | — |
        | **ARC-AGI** | ark ay-jee-EYE | a benchmark by François Chollet of small visual puzzles on grids, each with its own hidden rule; it tests how well a system learns a new skill from a few examples, which is easy for people and was long hard for AI | `solve`, `exact` |
        | **priors** | PRY-urz | in Chollet's sense: the knowledge a system starts with before it sees a task, built in by its makers or, in people, by evolution | — |
        | **Core Knowledge** | kor NOL-ij | a small set of basic systems for objects, numbers, places and other agents that babies seem to have from very early on; ARC assumes only priors close to these | — |
        | **demonstration** | dem-un-STRAY-shun | in ARC: a pair of an input grid and its output grid, which shows the hidden rule of a task | `EXAMPLE_1` |
        """),
        L.watch_out("Priors here means everything a system knows before it starts on a task. In statistics, which comes later in the course, a prior is a narrower thing: what you believe about an unknown number before you see the data, written as probabilities. The two share a word and an idea, knowledge from before, but not their details."),
        L.watch_out("Scores on ARC change fast, and they depend on the version, the set of tasks and the rules, such as the number of attempts and the compute allowed. Compare a score only with scores of the same date, version, set and rules."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To solve a task in the style of ARC:

    1. Look at each demonstration: what is the same in its input and its output, and what changed?
    2. Guess a rule that turns every input into its output.
    3. Check the rule on every demonstration; if one does not fit, guess again.
    4. Apply the rule to the test input, even when its size differs from the demonstrations.
    5. Compare your output with the expected one cell by cell: only an output that is right in every cell, and of the right size, counts.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.TEST_1` is the test input of the course's task, as a NumPy array: `0` is an empty cell, `5` a cell of the frame, and the other numbers are colors. `grid.shape` gives the number of rows and columns, `grid[1]` the second row, and `grid[:, 1]` the second column. A negative index counts from the end, as in a list: `grid[-1]` is the last row. Run the cell.
    """)
    return


@app.cell
def example_grid():
    grid = C.TEST_1
    print(grid.shape)
    print(grid[1])
    print(grid[:, 1])
    print(grid[-1])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The test input has 6 rows and 4 columns. Its second row, `[5 1 2 5]`, starts and ends in the frame; its second column, `[5 1 0 3 2 5]`, too; and the last row, `[5 5 5 5]`, is all frame. In Exercise 1, your `solve` turns any input of the task into its output; in Exercise 2, your `exact` decides whether an answer counts.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_solve():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Solve the task

        `solve(grid)` gives the output of the course's task for an input `grid`: the cells inside the frame, without the first and the last row and without the first and the last column. `inside` is that part of `grid`, and `return inside` gives it back. Replace the `...` with a slice of `grid` that keeps the rows and the columns between the frame, for a grid of any size.

        The check calls `solve(EXAMPLE_1)`, which should give `array([[1, 0, 2], [0, 3, 0]])`, and `solve(EXAMPLE_2)`. `EXAMPLE_1` is `C.EXAMPLE_1`, the input of demonstration 1, and `EXAMPLE_2` is `C.EXAMPLE_2`. Then demonstration 3, the two test inputs, whose outputs you never see, and two other grids. The picture shows all five inputs of the task with what your `solve` gives next to the expected output.
        """),
        L.task("Take the frame off any grid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_solve():
    box_solve = L.code_box("solve", lines=4)
    box_solve
    return (box_solve,)


@app.cell(hide_code=True)
def check_solve(box_solve):
    result_solve = L.check("solve", box_solve.value)
    result_solve
    return (result_solve,)


@app.cell(hide_code=True)
def hints_solve():
    L.hints(
        "solve",
        [
            "`inside` is the part of `grid` to give back. Between the square brackets of `grid`, you give a slice for the rows, a comma, and a slice for the columns. Where should each slice start, and where should it stop?",
            "A slice stops just before its end, and a negative index counts from the end. Which index starts after the first row, and which end stops before the last one?",
            "`    inside = ___`",
        ],
        why="`grid[1:-1, 1:-1]` starts at row 1 and stops before the last row, and does the same for the columns, so it works for a grid of any size. A slice with fixed numbers, such as the size of example 1, only fits grids of that one size.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_exact():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Does the answer count?

        `exact(answer, expected)` gives `True` when the grid `answer` is right in every cell, and `False` otherwise. If `answer.shape != expected.shape`, the sizes differ and the answer does not count: `return False`. Otherwise, `wrong` holds the cells of `answer` that differ from `expected`, and `return len(wrong) == 0` gives `True` when there are none. Replace the `...` in `answer[...]` with a boolean mask of the cells where `answer` and `expected` differ.

        The check calls `exact(SAME, EXPECTED)`, which should give `True`, and `exact(ONE_OFF, EXPECTED)`, which should give `False`. `EXPECTED` is `C.EXPECTED`, the expected output of test 1; `SAME` is `C.SAME`, an answer with the same cells; and `ONE_OFF` is `C.ONE_OFF`, an answer with one cell off. Then other answers and grids. The picture shows four answers to test 1 with what your `exact` says about each.
        """),
        L.task("Count an answer only when every cell is right."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exact():
    box_exact = L.code_box("exact", lines=6)
    box_exact
    return (box_exact,)


@app.cell(hide_code=True)
def check_exact(box_exact):
    result_exact = L.check("exact", box_exact.value)
    result_exact
    return (result_exact,)


@app.cell(hide_code=True)
def hints_exact():
    L.hints(
        "exact",
        [
            "`wrong` holds the cells of `answer` that a mask picks. Between the square brackets of `answer`, which comparison of `answer` with `expected` gives `True` exactly where the two differ?",
            "Work out `ONE_OFF` by hand: one cell holds a 0 where `EXPECTED` has a 3. A comparison on two arrays gives one `True` or `False` per cell; which comparison is `True` for that cell, and `False` for every other?",
            "`    wrong = answer[___]`",
        ],
        why="`answer != expected` is `True` in every cell where the two differ, whichever is larger. `answer[answer != expected]` keeps those cells, and an answer counts only when there are none, as in ARC, where only an output that is right in every cell counts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_efficiency():
    mo.md(r"""
    ### Exercise 3. Same score, different experience

    What does Chollet's definition say about two systems with the same skill?
    """)
    return


@app.cell(hide_code=True)
def choice_efficiency_cell():
    choice_efficiency = L.choice(
        "efficiency",
        question="Systems A and B both solve 60 percent of new grid tasks. A practiced on a million grid tasks first, B on three hundred, and both started with the same priors. By Chollet's definition, which is more intelligent?",
        options={
            "a": "A, since it has seen more tasks",
            "same": "Equally intelligent, since their scores are the same",
            "right": "B: the same skill from much less experience",
            "neither": "Neither can be called intelligent, since only a system that solves every task, as well as the best people do, counts as intelligent",
        },
        correct="right",
        why={
            "right": "Right: intelligence in Chollet's sense is skill-acquisition efficiency. With the same priors and the same skill, the system that needed less experience learned more efficiently, and A's extra practice is the skill that experience buys.",
            "a": "Having seen more tasks is the experience, not the intelligence. What does the definition say about skill that comes from a lot of practice?",
            "same": "The score shows the skill, and in Chollet's view skill is only the output. What else does the definition take into account?",
            "neither": "The definition does not ask for a perfect score: it compares how efficiently systems learn. Which of the two learned more efficiently?",
        },
    )
    choice_efficiency
    return (choice_efficiency,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Levels of AGI: performance and generality](/course/open/phil-levels-of-agi?lang=en), a level measured skill: how well a system does a task, compared with people. Chollet adds a question: how much experience did that skill take? Your `solve` and `exact` used the slices and masks of [Selecting parts of an array](/course/open/np-indexing?lang=en) to solve a small task in the style of ARC and to score answers as ARC does. ARC asks how fast a system learns; in *An intelligence explosion? Self-improvement, takeoff and the singularity*, you meet the question of what happens if a system could improve itself, and then improve faster.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_efficiency, result_exact, result_solve):
    L.wrap_up(result_solve, result_exact, choice_efficiency)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
