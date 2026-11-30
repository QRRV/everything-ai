# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-what-is-agi. Route: course/route/lessen/mens.yaml. Checks, the six systems and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-what-is-agi", "en")
    C = L.checks   # the six systems, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_game():
    quick_game = L.choice(
        "quick-game",
        question="In Turing's imitation game, what does the interrogator have to do?",
        options={
            "chess": "Beat the machine at a game of chess",
            "right": "Tell two hidden players apart by questioning them in writing",
            "build": "Build a machine that thinks",
            "feel": "Find out whether the machine has feelings, by looking at how it is built inside and asking about pain",
        },
        correct="right",
        why={
            "right": "Right: Turing put a game that you can play in place of the question whether machines can think. In this lesson, you meet a question the game leaves open: good like a person at what, and at how many things?",
            "chess": "Chess is a game a program can win without saying a word. What does the interrogator do in Turing's game? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "build": "The interrogator only asks questions and judges the answers. What does the interrogator have to find out? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "feel": "Turing set questions about the inside aside; the game only looks at answers in writing. What does the interrogator have to do? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
        },
    )
    quick_game
    return (quick_game,)


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="A judge who only guesses which player is the machine picks right in what share of the rounds?",
        options={
            "none": "In none of the rounds",
            "right": "In about half of the rounds",
            "seventy": "In 70 percent of the rounds",
            "all": "In all rounds, since a guess that is repeated often enough always ends up right in the long run",
        },
        correct="right",
        why={
            "right": "Right: with two players, a guess is right half the time, like a coin. In this lesson, you meet other tests that people have proposed: not for thinking, but for general intelligence.",
            "none": "Even a blind guess hits the machine now and then. With two players, how often? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "seventy": "70 percent comes from Turing's prediction about judges after five minutes of questioning, not from guessing. With two players, how often is a guess right? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "all": "Each guess is right or wrong on its own, and more rounds do not change that. With two players, how often is a guess right? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A chess program can beat any person at chess, and cannot tell you what a cup is. A chatbot can write a poem, and cannot fold a shirt. Are such systems intelligent, and if not, what would be? People speak of artificial general intelligence, AGI, and OpenAI's charter puts it in its mission, yet nobody agrees on what exactly it is. In this lesson, you meet narrow AI, AGI and superintelligence, two tests that people have proposed for AGI, and the word AI-complete. You write two functions: one that lists the tasks on which a system reaches a skilled person's level, and one that calls a system narrow, general or super.

    **An everyday example.** A pocket calculator multiplies faster than anyone, and a three-year-old child is much better at nearly everything else: finding the kitchen, recognizing a voice, learning a new game. Nobody calls the calculator more intelligent than the child. Being very good at one thing is not the same as being good at many things.
    """)
    return


@app.cell(hide_code=True)
def predict_coffee():
    guess_coffee = L.guess(
        "coffee",
        question="Which is harder for a machine: beating the best people at chess, or walking into a house it has never seen and making a cup of coffee?",
        options={
            "chess": "Chess: it takes deep thinking",
            "right": "The coffee: it takes many different skills at once",
            "same": "They are equally hard",
            "neither": "Neither is hard any more: machines have done both for decades, in homes as well as in competitions",
        },
        reveal="**The coffee.** Programs have played chess at the level of the best people for decades, and such a program can do nothing else. Making coffee in a strange house takes walking, seeing, finding the kitchen, recognizing a coffee machine, and handling cups and water. In 2007, Steve Wozniak said: \"Every one of these robots will kind of do one thing well, but we never will see a robot that makes a cup of coffee, never.\" Others later turned the remark into a test for general intelligence.",
    )
    guess_coffee
    return (guess_coffee,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Narrow AI.** Most AI systems are narrow: good at one task or a limited set of tasks, such as playing chess, translating text or recognizing speech, and unable to simply take on tasks outside that range. A chess program that beats every person cannot drive a car, and a self-driving car cannot play chess. Whether today's chatbots are still narrow is argued about: they write, translate, explain and plan, and still fail at things a child finds easy.

        **General.** Artificial general intelligence, AGI, would be AI that can learn and carry out most of the intellectual tasks a person can, at human level or better. Nobody has given a definition that everyone accepts. OpenAI's charter speaks of "highly autonomous systems that outperform humans at most economically valuable work". Shane Legg and Marcus Hutter collected many definitions of intelligence, and summed them up in one sentence: "Intelligence measures an agent’s ability to achieve goals in a wide range of environments." The word that matters in all of them is general: not one task, but many, new ones included.

        **Super.** Nick Bostrom wrote in 1998: "By a “superintelligence” we mean an intellect that is much smarter than the best human brains in practically every field, including scientific creativity, general wisdom and social skills." No such system exists, and people disagree about whether one ever could.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Tests.** If nobody agrees on a definition, how would you know AGI when you met it? For thinking, Turing proposed a conversation in writing. In 2005, Nils Nilsson proposed something else: "I suggest we replace the Turing test by something I will call the “employment test.” To pass the employment test, AI programs must be able to perform the jobs ordinarily performed by humans." Progress would be "measured by the fraction of these jobs that can be acceptably performed by machines." A smaller test grew from Wozniak's remark about coffee. Sam Adams, Ben Goertzel and others later put it as a robot that could "walk into an unfamiliar house and make a cup of coffee", and called this Wozniak test "a single, special case" of Nilsson's employment test: making coffee is one job among many.

        **AI-complete.** Some problems seem to need everything at once. The Jargon File, a dictionary of programmers' slang, calls a problem AI-complete when solving it would take a human-level intelligence, and gives as examples seeing as well as a person, and understanding and speaking a language as well as a person. In 1988, John Mallery credited the word to Fanya Montalvo, who made it by analogy with a word from computer science. It is informal: nobody can prove that a problem is AI-complete, and translating text, once given as an example, is something today's chatbots do fairly well, while whether they are general is still argued about.

        **And today?** Since people agree on neither a definition nor a test, they can look at the same chatbot and call it narrow, nearly general, or a first step toward AGI. The course's own rule, in Exercise 2, draws one line between narrow and general. Another rule would draw it elsewhere, and that is exactly the problem.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **narrow AI** | NAR-oh ay-EYE | AI that is good at one task or a limited set of tasks, such as recognizing faces or playing chess, and cannot simply take on tasks outside that range | `matched` |
        | **artificial general intelligence** | ar-tih-FISH-ul JEN-uh-rul in-TEL-ih-junss | AGI for short: AI that can learn and carry out most of the intellectual tasks a person can, at human level or better, instead of being good at only a few tasks | `kind` |
        | **superintelligence** | SOO-pur-in-TEL-ih-junss | a hypothetical intelligence that is far better than the best people in practically every field, including science, strategy and social skills | `"super"` |
        | **employment test** | em-PLOY-ment TEST | Nils Nilsson's test for human-level AI: can machines do the jobs that people do, and what share of them? | — |
        | **coffee test** | KAW-fee TEST | a test after a remark by Steve Wozniak: can a robot walk into a house it has never seen and make a cup of coffee? | — |
        | **AI-complete** | ay-EYE kum-PLEET | said of a problem that is as hard as AI itself; solving it would take general intelligence at human level, as is often claimed for translating perfectly or understanding stories | — |
        """),
        L.watch_out("The course's scores are made up to show the idea, and the household robot and the superintelligence do not exist. Real systems have no single score per task: how well a chatbot translates depends on the languages, the text and the test."),
        L.watch_out("General does not mean good at everything, and narrow does not mean weak: a narrow chess program beats every person at chess. The two words are about how many kinds of tasks a system can do, not about how well it does one."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To ask whether a system is narrow, general or super:

    1. Choose the tasks: the more kinds of tasks, and the newer to the system, the better the test.
    2. Choose the level: a skilled person, the average person, or the best people.
    3. Measure on each task whether the system reaches that level.
    4. Count: on how many of the tasks does it reach the level, and on how many does it go far beyond?
    5. Say which rule you used to draw the line, since another rule can give another answer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CHESS_PROGRAM` is one of the course's six systems: a dictionary with a score for each task, as a percentage of a skilled person, so 100 is a skilled person's level. The `for` goes through each `task`, and prints the task and the score. Run the cell.
    """)
    return


@app.cell
def example_scores():
    for task in C.CHESS_PROGRAM:
        print(task, C.CHESS_PROGRAM[task])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The chess program scores `400` at chess, four times a skilled person, and `0` or `10` at everything else. That is narrow AI: superhuman at one task, and nothing at the others. In Exercise 1, your `matched` lists the tasks on which a system reaches a level; in Exercise 2, your `kind` calls a system narrow, general or super.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_matched():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Where a system reaches people's level

        `matched(scores, level)` gives the list of tasks on which a system reaches `level`. `scores` is a dictionary: each key is a task, and its value the system's score on that task. `tasks` starts as an empty list. The `for` goes through each `task` in `scores`, and `tasks.append(task)` adds a task to the list. `return tasks` gives the list. Replace the `...` with the condition: the score on this `task` is at least `level`.

        The check calls `matched(CHESS_PROGRAM, 100)`, which should give `["chess"]`, and `matched(CHATBOT, 100)`, which should give `["translate", "write", "plan"]`. `CHESS_PROGRAM` and `CHATBOT` are `C.CHESS_PROGRAM` and `C.CHATBOT`; the numbers are the course's own. Then the other systems, other levels and an empty dictionary. The picture shows the six systems on the six tasks, with the tasks your `matched` lists.
        """),
        L.task("Add each task whose score is at least the level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_matched():
    box_matched = L.code_box("matched", lines=7)
    box_matched
    return (box_matched,)


@app.cell(hide_code=True)
def check_matched(box_matched):
    result_matched = L.check("matched", box_matched.value)
    result_matched
    return (result_matched,)


@app.cell(hide_code=True)
def hints_matched():
    L.hints(
        "matched",
        [
            "`scores[task]` is the score on this `task`, and `level` the level to reach. Which comparison, after `if`, gives `True` when the score is at least the level, the level itself included?",
            "Work out the second case by hand: the chatbot scores `110` at translating, `105` at writing and exactly `100` at planning, and less on the other tasks. Which of these reach `100`?",
            "`        if ___:`",
        ],
        why="`scores[task] >= level` is `True` from the level up, so a score of exactly 100 counts: a skilled person reaches a skilled person's level. Narrow systems get a short list, and a general one would get a long list, whatever the tasks are.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Narrow, general or super?

        `kind(scores, level)` gives `"narrow"`, `"general"` or `"super"`. The course needs a rule, since nobody agrees on one, and takes this one: super when the system reaches twice the `level` on every task, general when it reaches the `level` on more than half of its tasks, and narrow otherwise. The `for` goes through each `task`, and counts in `above` the tasks at the `level` or higher, and in `far` the tasks at twice the `level` or higher. `if far == len(scores)` gives `"super"`. Replace the `...` with the condition for `"general"`: `above` is more than half of the number of tasks, `len(scores)`.

        The check calls `kind(CHATBOT, 100)`, which should give `"narrow"`, and `kind(ROBOT, 100)`, which should give `"general"`. `ROBOT` is `C.ROBOT`, a household robot that does not exist. Then the other systems, other levels and other dictionaries. The picture shows the six systems with what your `kind` gives.
        """),
        L.task("Give \"general\" when more than half of the tasks reach the level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_kind():
    box_kind = L.code_box("kind", lines=14)
    box_kind
    return (box_kind,)


@app.cell(hide_code=True)
def check_kind(box_kind):
    result_kind = L.check("kind", box_kind.value)
    result_kind
    return (result_kind,)


@app.cell(hide_code=True)
def hints_kind():
    L.hints(
        "kind",
        [
            "`above` is the number of tasks at the level, and `len(scores)` the number of tasks. How do you write, after `if`, that `above` is more than half of `len(scores)`? Multiplying by `2` keeps fractions out of it.",
            "Work out the first case by hand: the chatbot reaches the level on `3` of its `6` tasks. Is 3 more than half of 6?",
            "`    if ___:`",
        ],
        why="`above * 2 > len(scores)` is `True` when more than half of the tasks are at the level. The chatbot, with three of six, stays narrow; with one task more, it would be general. Another course could put the line elsewhere, and that is the point: AGI has no agreed definition, so every test draws its own line.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_complete():
    mo.md(r"""
    ### Exercise 3. AI-complete

    What does it mean to call a problem AI-complete?
    """)
    return


@app.cell(hide_code=True)
def choice_complete_cell():
    choice_complete = L.choice(
        "complete",
        question="Some people call understanding any story you are told AI-complete. What do they mean?",
        options={
            "hard": "That it is the hardest problem in AI",
            "solved": "That an AI has already completed it",
            "right": "That solving it would take general intelligence at a person's level",
            "proof": "That mathematicians have proven that no machine can ever solve it, as with some problems in computer science",
        },
        correct="right",
        why={
            "right": "Right: an AI-complete problem would need human-level intelligence as a whole, not one special trick. The word is informal: nobody proves it, and some tasks once given as examples turned out easier than expected.",
            "hard": "Many problems are hard without needing a whole mind. What would solving an AI-complete problem take?",
            "solved": "Complete here is about how hard the problem is, by analogy with a word from computer science, not about being finished. What would solving such a problem take?",
            "proof": "The word is informal: nobody has a proof that a problem is AI-complete. What do people mean by it, then?",
        },
    )
    choice_complete
    return (choice_complete,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en), Turing replaced a vague question by a game. This lesson met the same move again: since nobody agrees on what AGI is, people propose tests, such as Nilsson's employment test and the coffee test. Your `matched` listed the tasks on which a system reaches people's level, and your `kind` drew a line between narrow and general, with the chatbot right next to it. In *Levels of AGI: performance and generality*, you meet a way to place systems in a grid with two axes instead of on one line.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_complete, result_kind, result_matched):
    L.wrap_up(result_matched, result_kind, choice_complete)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
