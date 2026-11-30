# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-levels-of-agi. Route: course/route/lessen/mens.yaml. Checks, the levels, the six systems and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-levels-of-agi", "en")
    C = L.checks   # the levels, the six systems, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_narrow():
    quick_narrow = L.choice(
        "quick-narrow",
        question="What makes an AI system narrow AI?",
        options={
            "weak": "It does its one task badly",
            "right": "It is good at one task or a limited set, and cannot simply take on others",
            "small": "It is a small program",
            "data": "It learned from a narrow slice of data, such as English texts only, so it knows less than a general system",
        },
        correct="right",
        why={
            "right": "Right: narrow is about how many kinds of tasks a system can do, not about how well it does one. In this lesson, you meet a framework that asks both questions separately: how well, and on how many tasks.",
            "weak": "A narrow chess program beats every person at chess. What does narrow say, if not how well? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
            "small": "Size is not what the word is about. What does narrow say about the tasks of a system? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
            "data": "The data a system learned from can be wide or narrow, and the word is not about that. What does narrow say about the tasks of a system? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
        },
    )
    quick_narrow
    return (quick_narrow,)


@app.cell(hide_code=True)
def quick_check_employ():
    quick_employ = L.choice(
        "quick-employ",
        question="What did Nils Nilsson propose in place of the Turing test?",
        options={
            "coffee": "Making coffee in a strange house",
            "right": "An employment test: can machines do the jobs people do?",
            "chess": "A chess match against a world champion",
            "talk": "A longer conversation in writing, of an hour or more, with several judges instead of a single judge",
        },
        correct="right",
        why={
            "right": "Right: Nilsson wanted to measure progress by the share of jobs that machines can do. In this lesson, a share comes back: on how many tasks does a system reach a level?",
            "coffee": "The coffee test came from a remark by Steve Wozniak, and was later called a special case of Nilsson's test. What did Nilsson propose? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
            "chess": "Chess shows how good one narrow program is, not how general a system is. What did Nilsson propose? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
            "talk": "That would still be a conversation, like Turing's game. What did Nilsson propose in its place? See [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en).",
        },
    )
    quick_employ
    return (quick_employ,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Your `kind` drew one line between narrow and general, and the chatbot sat right next to it. One line hides two questions. How well does a system do a task, compared with people? And on how many tasks does it do that well? A chatbot can write a short essay like a skilled person, and still get sums wrong that a child would catch. In 2023, Meredith Ringel Morris and seven colleagues at Google DeepMind proposed Levels of AGI: a grid with performance as rows and generality as columns. In this lesson, you meet the grid, its levels and the six principles behind it, and you write two functions: one that turns a percentile into a level, and one that measures on what share of the tasks a system reaches a level.

    **An everyday example.** A school report has a grade for each subject. One student gets an A in math and fails everything else; another gets a B in every subject. Asking which one is the better student mixes two questions: how high the grades are, and in how many subjects. A report card keeps the two apart, and so does the grid.
    """)
    return


@app.cell(hide_code=True)
def predict_chatbots():
    guess_chatbots = L.guess(
        "chatbots",
        question="In 2023, Morris and others placed chatbots such as ChatGPT, Bard and Llama 2 in their grid. In which cell?",
        options={
            "narrow": "Superhuman Narrow AI: better than all people at writing",
            "right": "Emerging AGI: general, at a low level",
            "competent": "Competent AGI: as good as a skilled person on most tasks",
            "none": "Level 0, No AI, next to calculator software: a chatbot only predicts the next word, so it does not count as AI",
        },
        reveal="**Emerging AGI.** The table puts ChatGPT, Bard, Llama 2 and, in the later version, Gemini in the cell Emerging AGI: a wide range of tasks, at the level of an unskilled person or somewhat better. The authors wrote that such models \"exhibit “Competent” performance levels for some tasks (e.g., short essay writing, simple coding), but are still at “Emerging” performance levels for most tasks (e.g., mathematical abilities, tasks involving factuality).\" No system was placed at Competent AGI or higher: those cells were \"not yet achieved\".",
    )
    guess_chatbots
    return (guess_chatbots,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two questions.** Morris and others split the question of AGI in two: "Performance refers to the depth of an AI system’s capabilities, i.e., how it compares to human-level performance for a given task." And: "Generality refers to the breadth of an AI system’s capabilities, i.e., the range of tasks for which an AI system reaches a target performance threshold." Depth is measured on one task at a time; breadth counts over many tasks.

        **Five levels and a zero.** Performance has six levels. Level 0, No AI, covers programs such as calculator software. Level 1, Emerging, is "equal to or somewhat better than an unskilled human". Level 2, Competent, is "at least 50th percentile of skilled adults": better than half of the people who are skilled at the task. Level 3, Expert, is at least the 90th percentile; Level 4, Virtuoso, at least the 99th; and Level 5, Superhuman, "outperforms 100% of humans". A version of the paper from 2025 calls Level 4 Exceptional instead of Virtuoso.

        **The grid.** Each level comes in two kinds: narrow, for a "clearly scoped task or set of tasks", and general, for a "wide range of non-physical tasks, including metacognitive tasks like learning new skills". That gives a grid of twelve cells. The paper fills the narrow column with examples, from SHRDLU at Emerging to Deep Blue and AlphaGo at Virtuoso and AlphaFold, AlphaZero and Stockfish at Superhuman. In the general column, it puts the chatbots of 2023 at Emerging AGI, and every cell above them is "not yet achieved".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Competent AGI.** The authors write that the level Competent AGI "best corresponds to many prior conceptions of AGI". Such a system "must have performance at least at the 50th percentile for skilled adult humans on most cognitive tasks, but may have Expert, Virtuoso, or even Superhuman performance on a subset of tasks." A general system can be uneven, then: what counts is the level it reaches on most tasks.

        **Six principles.** The grid rests on six principles, each a short instruction: "Focus on Capabilities, not Processes.", "Focus on Generality and Performance.", "Focus on Cognitive and Metacognitive, but not Physical, Tasks.", "Focus on Potential, not Deployment.", "Focus on Ecological Validity." and "Focus on the Path to AGI, not a Single Endpoint." The first means looking at what a system can do, not at how it works inside: "The majority of definitions focus on what an AGI can accomplish, not on the mechanism by which it accomplishes tasks." The third leaves robots out of the requirement: physical tasks increase a system's generality, "but should not be considered a necessary prerequisite to achieving AGI." Ecological validity means testing on tasks that people really value, and the last principle asks for levels along the way instead of a single finish line.

        **Autonomy is another question.** A second table separates what a system can do from how much it does on its own, in six levels of autonomy: No AI, AI as a Tool, AI as a Consultant, AI as a Collaborator, AI as an Expert and AI as an Agent. A capable system does not have to act on its own: people choose how to use it, and each step toward more autonomy brings risks of its own.

        **Like levels for cars.** The authors compare their idea with the six levels of driving automation for self-driving cars, which "allowed for clear discussions of policy and progress". A shared scale lets people say where a system stands without arguing about one word.

        **Doubts.** The placements are rough, and the authors say so: "The assignment of example systems to cells is approximate." To place a system without doubt, people would need "a standardized benchmark of tasks", and nobody has agreed on one. Which tasks, which skilled adults, and how many tasks count as most: every choice moves a system in the grid.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Levels of AGI** | LEV-ulz uv ay-jee-EYE | a framework from Google DeepMind (2023) that rates AI systems on performance, from emerging to superhuman, and on generality, from narrow to general, much like the levels of driving automation for self-driving cars | `level`, `breadth` |
        | **performance** | pur-FOR-munss | in Levels of AGI: how well a system does a task compared with people, as a level from Emerging to Superhuman | `level` |
        | **generality** | jen-uh-RAL-ih-tee | in Levels of AGI: the range of tasks on which a system reaches a given level, from narrow to general | `breadth` |
        | **percentile** | pur-SEN-tile | the share of a group that does worse: at the 90th percentile, you do better than 90 percent of the group | `percentile` |
        | **level of autonomy** | LEV-ul uv aw-TON-uh-mee | how much a system does on its own, from a tool that a person controls to an agent that acts fully on its own | — |
        | **ecological validity** | ee-kuh-LOJ-ih-kul vuh-LID-ih-tee | testing on tasks that people value in real life, not only on tasks that are easy to score | — |
        """),
        L.watch_out("The course's percentiles are made up to show the idea: the paper gives no numbers for systems, only cells, and calls its placements approximate. The course also uses one scale, the percentile of skilled adults, for every level, while the paper compares Emerging with unskilled people and Superhuman with all people."),
        L.watch_out("A higher level of performance does not decide the level of autonomy. How much a system may do on its own is a choice that people make, with risks of its own."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To place a system in the grid:

    1. Choose a wide range of non-physical tasks that people value, learning new skills included.
    2. Measure on each task the percentile of skilled adults that the system reaches.
    3. Turn each percentile into a level: Emerging, Competent, Expert, Virtuoso or Superhuman.
    4. For each level, count the share of the tasks at that level or higher.
    5. The system is general at the highest level it reaches on most tasks; if it reaches no level on most tasks, it is narrow, at the level of its best task.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.BARS` is the course's dictionary of levels: each key is a level, and its value the lowest percentile of skilled adults that reaches it. Emerging starts at `1`, for a system that does the task at all. The `for` goes through each `name`, and prints the level and its bar. Run the cell.
    """)
    return


@app.cell
def example_bars():
    for name in C.BARS:
        print(name, C.BARS[name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The bars climb from `1` to `100`, and the last three lie close together: at the 90th percentile, 10 percent of skilled adults still do better; at the 99th, 1 percent; at the 100th, nobody. In Exercise 1, your `level` turns a percentile into the highest level it reaches; in Exercise 2, your `breadth` measures on what share of the tasks a system reaches a bar.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From a percentile to a level

        `level(percentile, bars)` gives the name of the highest level that `percentile` reaches. `bars` is a dictionary like `C.BARS`, from the lowest level to the highest: each key is a level, and its value the bar. `best` starts as `"none"`, for a percentile below every bar. The `for` goes through each `name` in `bars`, and `best = name` keeps a level; since the levels come from low to high, the last level kept is the highest. `return best` gives it. Replace the `...` with the condition: `percentile` is at least the bar of this `name`.

        The check calls `level(95, BARS)`, which should give `"Expert"`, and `level(50, BARS)`, which should give `"Competent"`. `BARS` is `C.BARS`. Then other percentiles, among them `0`, `89.5` and `100`, and other dictionaries of bars. The picture shows eight percentiles with what your `level` gives.
        """),
        L.task("Keep each level whose bar the percentile reaches."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=7)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "`bars[name]` is the bar of this level, and `percentile` the percentile to place. Which comparison, after `if`, gives `True` when `percentile` is at least the bar, the bar itself included?",
            "Work out the first case by hand: 95 reaches the bars `1`, `50` and `90`, and not `99` or `100`. Which level is the last one it reaches?",
            "`        if ___:`",
        ],
        why="`percentile >= bars[name]` is `True` from the bar up, so exactly 50 is Competent, as the paper's \"at least 50th percentile\" says. Since `best` is overwritten at each level that is reached, it ends at the highest one.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_breadth():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. On how many tasks?

        `breadth(percentiles, bar)` gives the share of the tasks, in percent, on which a system reaches `bar`. `percentiles` is a dictionary like `C.CHATBOT`: each key is a task, and its value the system's percentile on that task. `count` starts at `0`. The `for` goes through each `task`, and `if percentiles[task] >= bar` adds one to `count` for each task that reaches the bar. Replace the `...` with the share in percent: `count` out of the number of tasks, `len(percentiles)`, times `100`.

        The check calls `breadth(CHATBOT, 50)`, which should give `40.0`, and `breadth(CHATBOT, 1)`, which should give `100.0`. `CHATBOT` is `C.CHATBOT`, the course's chatbot, with five tasks: writing, coding, math, facts and learning. Then the other systems, other bars and dictionaries with two or three tasks. The picture shows the six systems with your `breadth` at the bar of each level, and the place in the grid that follows.
        """),
        L.task("Give the share of the tasks that reach the bar, in percent."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breadth():
    box_breadth = L.code_box("breadth", lines=7)
    box_breadth
    return (box_breadth,)


@app.cell(hide_code=True)
def check_breadth(box_breadth):
    result_breadth = L.check("breadth", box_breadth.value)
    result_breadth
    return (result_breadth,)


@app.cell(hide_code=True)
def hints_breadth():
    L.hints(
        "breadth",
        [
            "`count` is the number of tasks that reach the bar, and `len(percentiles)` the number of tasks. What does `return` give back for the share in percent? A share of `1` out of `2` is `50.0`.",
            "Work out the first case by hand: the chatbot reaches 50 on writing, `60`, and on coding, `55`, so on 2 of its 5 tasks. What percentage is 2 of 5?",
            "`    return ___`",
        ],
        why="`100 * count / len(percentiles)` is the share in percent: 2 of 5 tasks is 40 percent. The chatbot reaches Emerging on all five tasks, `100.0`, and Competent on two, `40.0`: general at Emerging, where Morris and others put the chatbots of 2023.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_autonomy():
    mo.md(r"""
    ### Exercise 3. Capability and autonomy

    What follows from a high level for how a system is used?
    """)
    return


@app.cell(hide_code=True)
def choice_autonomy_cell():
    choice_autonomy = L.choice(
        "autonomy",
        question="A lab shows that its system reaches Expert AGI on a wide range of tests. In the framework of Morris and others, what follows for how much the system does on its own?",
        options={
            "agent": "It must act fully on its own, as an agent",
            "tool": "It may only be used as a tool from now on",
            "right": "Nothing yet: its level of autonomy, from tool to agent, is a separate choice",
            "deploy": "It only counts as Expert AGI once it is deployed in the open world and used every day, since a capability nobody uses does not count",
        },
        correct="right",
        why={
            "right": "Right: the paper keeps capability and autonomy apart. A capable system can still be used as a tool or a consultant, and each step toward an agent brings risks of its own, so people choose it with care.",
            "agent": "Being able to do much does not mean having to do it alone. Does the paper tie the level of autonomy to the level of capability?",
            "tool": "Nothing in the levels forbids more autonomy either. Who decides how much a system does on its own?",
            "deploy": "One principle says the opposite: \"Focus on Potential, not Deployment.\" What follows, then, for autonomy?",
        },
    )
    choice_autonomy
    return (choice_autonomy,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Narrow, general, super: what AGI means and how you would test it](/course/open/phil-what-is-agi?lang=en), your `kind` drew one line between narrow and general. Levels of AGI turns that line into a grid: your `level` measured depth on one task, and your `breadth` measured on how many tasks a system reaches a level, which together give a cell such as Emerging AGI. The grid still needs tests that everyone accepts, and a choice of tasks. In *Measuring intelligence: skill, or learning new skills? ARC-AGI*, you meet the view that intelligence is how efficiently a system learns new skills, and a test built on that view.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_autonomy, result_breadth, result_level):
    L.wrap_up(result_level, result_breadth, choice_autonomy)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
