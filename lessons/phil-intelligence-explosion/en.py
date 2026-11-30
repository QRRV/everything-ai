# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-intelligence-explosion. Route: course/route/lessen/mens.yaml. Checks, the course's model and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-intelligence-explosion", "en")
    C = L.checks   # the course's model of self-improvement, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Measuring intelligence: skill, or learning new skills? ARC-AGI](/course/open/phil-measuring-intelligence?lang=en), and one about [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_skill():
    quick_skill = L.choice(
        "quick-skill",
        question="In Chollet's view, what does the intelligence of a system measure?",
        options={
            "now": "How well it does a task now",
            "right": "How efficiently it gains new skills from its priors and experience",
            "speed": "How fast it answers",
            "total": "How much it knows in total, from all the data and practice it ever had, summed over every task it can do",
        },
        correct="right",
        why={
            "right": "Right: Chollet calls it skill-acquisition efficiency. In this lesson, the question turns around: what if a system became better and better at the one skill of improving itself?",
            "now": "How well a system does a task now is its skill, and for Chollet skill is only the output. What does the definition measure instead? See [Measuring intelligence: skill, or learning new skills? ARC-AGI](/course/open/phil-measuring-intelligence?lang=en).",
            "speed": "Speed of answering is not part of the definition. What does it measure instead? See [Measuring intelligence: skill, or learning new skills? ARC-AGI](/course/open/phil-measuring-intelligence?lang=en).",
            "total": "All the data and practice a system had is its experience, which in Chollet's view can buy skill. What does the definition measure instead? See [Measuring intelligence: skill, or learning new skills? ARC-AGI](/course/open/phil-measuring-intelligence?lang=en).",
        },
    )
    quick_skill
    return (quick_skill,)


@app.cell(hide_code=True)
def quick_check_doublings():
    quick_doublings = L.choice(
        "quick-doublings",
        question="A number doubles every year. After how many years is it 64 times as large?",
        options={
            "half": "After 32 years: half of 64",
            "times": "After 64 years: one year for each time",
            "right": "After 6 years: the log2 of 64, since 2 to the power 6 is 64",
            "root": "After 8 years: the square root of 64, since doubling a number again and again works like squaring it",
        },
        correct="right",
        why={
            "right": "Right: the log2 of a number counts how many doublings it takes to get there. In this lesson, you use it to count the doublings to a goal.",
            "half": "32 is where the number stands one year before it reaches 64. How many doublings take 1 to 64? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "times": "One year for each time would mean the number grows by the same amount each year, not by the same factor. How many doublings take 1 to 64? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "root": "8 times 8 is 64, but doubling multiplies by 2 each time. How many doublings take 1 to 64? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_doublings
    return (quick_doublings,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Chollet asked how efficiently a system learns new skills. Take one step further: what if a system became very good at one particular skill, building better systems? In 1965, the statistician I. J. Good argued that such a machine would design a better machine, which would design a better one still, and called the result an "intelligence explosion". Others later spoke of a singularity, a point after which nobody can say what comes next, and some put a date on it. Whether this happens, and how fast, turns on a question that fits in a few lines of Python: does each improvement make the next one easier or harder? In this lesson, you meet the idea, its history and its critics, and you write two functions: one that counts the steps a system needs when it improves itself, and one that turns a steady doubling into months.

    **An everyday example.** Money in a savings account earns interest, and next year the interest earns interest too: the amount grows by the same share each year and doubles at a steady pace. A runner who starts training gets faster quickly at first, then more and more slowly: each second off the time is harder to win than the one before. Those are two kinds of returns, equal and shrinking. An intelligence explosion needs a third kind: each improvement makes the next one easier.
    """)
    return


@app.cell(hide_code=True)
def predict_good():
    guess_good = L.guess(
        "good",
        question="In 1965, I. J. Good wrote that an ultraintelligent machine, one that far surpasses every person in every intellectual activity, would probably be built. By when?",
        options={
            "decade": "Within ten years",
            "right": "Within the twentieth century",
            "2045": "By 2045",
            "never": "Not at all: Good only asked the question as a thought experiment, and wrote that nobody could ever say when or whether it would happen",
        },
        reveal="**Within the twentieth century.** Good thought it \"more probable than not that, within the twentieth century,\" such a machine would be built. The century passed without one. In 1993, Vernor Vinge expected superhuman intelligence between 2005 and 2030; Ray Kurzweil set the date of the singularity at 2045. Dates like these come and go: what this lesson asks is what the speed depends on.",
    )
    guess_good
    return (guess_good,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Good's argument.** I. J. Good wrote: "Let an ultraintelligent machine be defined as a machine that can far surpass all the intellectual activities of any man however clever. Since the design of machines is one of these intellectual activities, an ultraintelligent machine could design even better machines; there would then unquestionably be an "intelligence explosion," and the intelligence of man would be left far behind." And then: "Thus the first ultraintelligent machine is the last invention that man need ever make, provided that the machine is docile enough to tell us how to keep it under control." The argument has two steps: designing machines is an intellectual activity, and a machine that does it better than people builds a successor that does it better still. A system that improves the methods its own intelligence comes from is said to do **recursive self-improvement**. Note the condition at the end: the machine has to be docile enough to tell us how to keep it under control.

        **The singularity.** In 1958, the mathematician Stanislaw Ulam recalled a conversation with John von Neumann about "the ever accelerating progress of technology and changes in the mode of human life, which gives the appearance of approaching some essential singularity in the history of the race beyond which human affairs, as we know them, could not continue." In 1993, Vernor Vinge, a mathematician at San Diego State University, joined the two ideas in a talk at a NASA symposium: "Within thirty years, we will have the technological means to create superhuman intelligence. Shortly after, the human era will be ended." Vinge called this event a singularity: "It is a point where our models must be discarded and a new reality rules." And: "I'll be surprised if this event occurs before 2005 or after 2030." Ray Kurzweil wrote: "I set the date for the Singularity [...] as 2045."

        **Takeoff.** In 2014, the philosopher Nick Bostrom asked in the book "Superintelligence" what such a system could look like and how fast it could arrive. Bostrom describes three kinds of superintelligence: a speed superintelligence can do everything a human mind can do, only much faster; a collective one is made of many smaller minds that together outdo any current system; a quality superintelligence is at least as fast as a human mind and much smarter in kind. The move from about human level to superintelligence is the takeoff: slow over decades or centuries, moderate over months or years, fast over minutes, hours or days. To reason about the speed, Bostrom uses a ratio: the rate at which intelligence grows is the optimization power, the effort that goes into improving the system, divided by the recalcitrance, how hard the system is to improve. Once the system supplies most of the effort itself, a smarter system brings more effort; if the recalcitrance does not rise as fast, the growth speeds up.

        **Returns.** The course puts the question into a small model. A system has a level, which starts at 1. Each step of self-improvement adds a tenth of `level ** returns`: `**` is the power, as in [Exponents and logarithms](/course/open/math-exp-log?lang=en). The returns say how much a higher level helps the next improvement. With returns 1, each step adds 10 percent of the level: steady growth by the same factor, a doubling about every 7 steps. With returns below 1, the share shrinks as the level rises, and the growth slows. With returns above 1, the share grows with the level, and the level shoots up. With returns 0, each step adds the same 0.1, however capable the system already is.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The scale goes up by a factor of 10 at each line, so steady growth by the same factor is a straight line. With returns 1, the level reaches 1,000 after 73 steps; with returns 2, after 15 steps, and one step later it is past a million. In a version of the model with infinitely small steps, a level with returns above 1 would become infinitely large in a limited time: a singularity in the mathematical sense.

        **Shrinking returns.** In 2010, the philosopher David Chalmers took the argument apart into steps, each holding "absent defeaters", that is, unless something stops it. The most important assumption is a "proportionality thesis": increases in intelligence "always lead to proportionate increases in the capacity to design intelligent systems." It fails with "diminishing returns: perhaps beyond a certain point, a 10% increase in intelligence yields only a 5% increase at the next generation, which yields only a 2.5% increase at the next generation, and so on." Those increases add up to no more than 20 percent in all. Chalmers called diminishing returns "perhaps the most serious structural obstacle". In 2016, the AI researcher Toby Walsh gave six arguments against a runaway, among them that speed is not enough, "a faster thinking dog is still unlikely to play chess", and shrinking returns, where a system "will never get beyond doubling its overall intelligence".

        **What we can measure.** Nobody knows the returns of real AI research, but you can measure how fast skills grow. In 2025, the research group METR measured the **time horizon** of AI systems: the length of the tasks, in the time people need for them, that a system completes in half of the cases. For Claude 3.7 Sonnet, that was about 50 minutes, and the time horizon "has been doubling approximately every seven months since 2019, though the trend may have accelerated in 2024." In January 2026, METR measured a **doubling time** of 196 days over the whole period, 131 days since 2023 and 89 days since 2024. A steady doubling is fast, but it is not an explosion: in an explosion, the doubling time itself keeps getting shorter. Whether the shorter doubling time since 2024 is the start of growing returns or a bump, the measurements cannot tell yet, and METR calls its measurements above 16 hours unreliable with its current tasks. The scenario AI 2027 (April 2025) put the median at about a year from an AI that codes at a superhuman level to superintelligence; a note added in December 2025 says the forecast "relies substantially on intuitive judgment, and involves high levels of uncertainty".

        **Doubts.** Good's twentieth century passed without an ultraintelligent machine, and Vinge's window closes in 2030. Even if a system can improve itself, the returns decide whether that gives years, days or a ceiling, and the course's model only shows that each answer is possible. Bostrom's ratio has the same open question: nobody knows how the recalcitrance changes.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **intelligence explosion** | in-TEL-ih-junss ek-SPLOH-zhun | the idea, from I. J. Good (1965), that an AI able to improve its own design would build an even better AI, and so on, so that intelligence rises faster and faster | `takeoff` |
        | **technological singularity** | tek-nuh-LOJ-ih-kul sing-gyuh-LAIR-ih-tee | a hypothetical point at which technology, driven by AI that improves itself, changes so fast that the future after it can no longer be predicted; after the first mention, the singularity | — |
        | **takeoff** | TAYK-off | the move from AI at about human level to superintelligence; Bostrom calls it slow over decades or centuries, moderate over months or years, and fast over minutes, hours or days | `takeoff` |
        | **returns** | rih-TURNZ | in this lesson: how much a higher level helps the next improvement; growing returns make each step bigger, shrinking returns make it smaller | `returns` |
        | `**` | power | `a ** b` is a to the power b, as in `2 ** 10`, which gives 1024 | `level ** returns` |
        """),
        L.watch_out("The course's model is made up to show the shapes: the tenth per step, the levels and the returns are the course's own. Nobody knows the returns of real AI research, and they could change along the way, growing at first and shrinking later, or the other way around."),
        L.watch_out("A trend that has held for years is not a law. Following a doubling out to a working month assumes it keeps the same pace; METR's doubling time went from about 7 to about 3 months within a few years, and could change again in either direction."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out how fast something that improves itself grows:

    1. Write down where it starts, and the rule for one step.
    2. Ask how the size of a step depends on the level: the same each time, in proportion to the level, or more or less than in proportion.
    3. Repeat the step with `while` until the level passes the goal, and count the steps.
    4. For a steady doubling, you need no loop: the number of doublings is the log2 of how many times as large the goal is, and the time is that number times the doubling time.
    5. Compare the answers for several kinds of returns before you trust any one of them.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A level that doubles every step: how many steps take it from 1 to 1,000? The `while` loop repeats as long as `level < 1000`, doubles `level` with `level * 2`, and counts the steps. `import math` makes `math.log2` available, which gives the number of doublings at once. Run the cell.
    """)
    return


@app.cell
def example_doubling():
    import math

    level = 1
    steps = 0
    while level < 1000:
        level = level * 2
        steps = steps + 1
    print(steps)
    print(math.log2(1000))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Ten doublings take 1 to 1,024, the first power of 2 past 1,000; `math.log2(1000)` says 1,000 itself lies 9.97 doublings away. The loop counts whole steps and works for any rule; the logarithm works only for a steady doubling, and gives the answer in one go. In Exercise 1, your `takeoff` uses a loop for a rule in which the size of a step depends on the returns; in Exercise 2, your `months` uses the logarithm.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_takeoff():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count the takeoff

        `takeoff(returns, limit)` counts the steps a system needs to go from level 1 to `limit`, in the course's model. `level` starts at 1 and `steps` at 0. The `while` loop runs as long as `level < limit and steps < 1000`: the second condition stops it after 1,000 steps, for returns at which the level never gets there. Each step makes `steps` one larger, and `return steps` gives the count back. Replace the `...` with the new level: the old `level` plus a tenth of `level` to the power `returns`.

        The check calls `takeoff(1, 1000)`, which should give `73`, and `takeoff(2, 1000)`, which should give `15`. Then other returns and limits, such as returns 0.5 and a limit of a million. The picture shows your `takeoff` for five kinds of returns, to 1,000 and on to a million.
        """),
        L.task("Count the steps from level 1 to a limit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_takeoff():
    box_takeoff = L.code_box("takeoff", lines=8)
    box_takeoff
    return (box_takeoff,)


@app.cell(hide_code=True)
def check_takeoff(box_takeoff):
    result_takeoff = L.check("takeoff", box_takeoff.value)
    result_takeoff
    return (result_takeoff,)


@app.cell(hide_code=True)
def hints_takeoff():
    L.hints(
        "takeoff",
        [
            "`level` gets a new value each step: the old `level` plus an improvement. How do you write a tenth of `level` to the power `returns`, with `0.1`, `*` and `**`?",
            "Python works out `**` before `*`, and `*` before `+`, as in maths, so you need no brackets. Check by hand for returns 1: from level 1, the next level should be 1.1.",
            "`        level = ___`",
        ],
        why="`level + 0.1 * level ** returns` adds a tenth of the level to the power of the returns. With returns 1, that is 10 percent of the level each step, a doubling about every 7 steps; with returns above 1, the step grows faster than the level, and the level shoots up.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. From doublings to months

        `months(now, goal, doubling)` gives the months until AI systems complete tasks of `goal` hours, if they now complete tasks of `now` hours and the length doubles every `doubling` months. `import math` makes `math.log2` available. `times = goal / now` is how many times as long the goal is, and `return` gives the months back. Replace the `...` with the months: how many doublings make a task `times` as long, and how long do those doublings take together?

        The check calls `months(1, 16, 7)`, which should give `28.0`, and `months(2, 8, 7)`, which should give `14.0`. Then other tasks and doubling times, such as 167 hours, about a working month. The picture shows your `months` from a task of one hour, about where METR measured in early 2025, to a working day, a working week and a working month, at a doubling every 7 and every 4 months.
        """),
        L.task("Turn a steady doubling into months."),
    ])
    return


@app.cell(hide_code=True)
def exercise_months():
    box_months = L.code_box("months", lines=7)
    box_months
    return (box_months,)


@app.cell(hide_code=True)
def check_months(box_months):
    result_months = L.check("months", box_months.value)
    result_months
    return (result_months,)


@app.cell(hide_code=True)
def hints_months():
    L.hints(
        "months",
        [
            "`return` gives back the months. `math.log2` of `times` is the number of doublings that make a task `times` as long. How long do those doublings take, at `doubling` months each?",
            "From 1 hour to 16 hours is 16 times as long: 4 doublings, since 2 to the power 4 is 16. At 7 months for each doubling, how many months is that?",
            "`    return ___`",
        ],
        why="`doubling * math.log2(times)` counts the doublings with the logarithm and multiplies them by the months each one takes. From 1 to 167 hours is about 7.4 doublings: 51.7 months at 7 months each, 29.5 months at 4 months each.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_returns():
    mo.md(r"""
    ### Exercise 3. Years or days?

    Two people can agree on Good's first step and still expect very different futures. What do they disagree on?
    """)
    return


@app.cell(hide_code=True)
def choice_returns_cell():
    choice_returns = L.choice(
        "returns",
        question="Two experts agree that AI will soon help to improve AI. One expects superintelligence decades later, the other within days. What do they most likely disagree on?",
        options={
            "money": "Whether anyone will pay for the research",
            "speed": "How fast today's computers are",
            "right": "Whether each improvement makes the next one easier or harder",
            "word": "Whether intelligence can be defined at all, since a system cannot improve something that nobody has defined, so the question has no answer",
        },
        correct="right",
        why={
            "right": "Right: with growing returns, each step makes the next one bigger, as with returns above 1 in your `takeoff`, and the takeoff takes days. With shrinking returns, each step gets harder, and the level creeps up or stops at a ceiling. Chalmers called that perhaps the most serious obstacle.",
            "money": "Money can speed the research up or slow it down, but both experts expect AI to help. What decides whether the help grows or shrinks with each step?",
            "speed": "Both experts know how fast today's computers are. What decides whether a system that improves itself speeds up or slows down?",
            "word": "Chollet defined intelligence, and both experts already agree that AI will help to improve AI. What decides whether that help grows or shrinks?",
        },
    )
    choice_returns
    return (choice_returns,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measuring intelligence: skill, or learning new skills? ARC-AGI](/course/open/phil-measuring-intelligence?lang=en), intelligence was how efficiently a system learns; an intelligence explosion asks what happens when the skill it learns is improving itself. Your `takeoff` repeats one step with the `while` loop of [Repeating until something happens: while](/course/open/py-while?lang=en), and your `months` counts doublings with the log2 of [Exponents and logarithms](/course/open/math-exp-log?lang=en). Some people do not only expect a singularity, they welcome it, and want to merge with technology themselves: you meet them in *Transhumanism, mind uploading and cyborgs*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_returns, result_months, result_takeoff):
    L.wrap_up(result_takeoff, result_months, choice_returns)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
