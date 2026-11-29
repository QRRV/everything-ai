# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-before-computers. Route: course/route/lessen/mens.yaml. Checks, the four shapes, the small worlds and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-before-computers", "en")
    C = L.checks   # the four shapes, the small worlds and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A short history of AI](/course/open/start-short-history?lang=en) and [Functions](/course/open/py-functions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_wave():
    quick_wave = L.choice(
        "quick-wave",
        question="In the first wave of AI, from 1956 into the 1990s, where did a program's knowledge come from?",
        options={
            "data": "From millions of examples, which it learned from",
            "web": "From the internet, which it searched for every answer",
            "right": "From rules that people wrote down, one by one, in the program",
            "chips": "From special chips that held all the answers of the world in advance",
        },
        correct="right",
        why={
            "right": "The first wave of AI reasoned with rules written by people. This lesson goes back much further: the dream of reasoning by rules alone is more than 2,000 years old.",
            "data": "Learning from millions of examples is the latest wave, with deep learning. Where did the knowledge of the first programs come from? See [A short history of AI](/course/open/start-short-history?lang=en).",
            "web": "The internet came long after 1956. What did people put into the first programs? See [A short history of AI](/course/open/start-short-history?lang=en).",
            "chips": "A chip holds no answers in advance: a program does what its code says. Who wrote what that code knew? See [A short history of AI](/course/open/start-short-history?lang=en).",
        },
    )
    quick_wave
    return (quick_wave,)


@app.cell(hide_code=True)
def quick_check_return():
    quick_return = L.choice(
        "quick-return",
        question="A function `big(x)` has one line in it: `return x > 3`. What does `print(big(5))` show?",
        options={
            "five": "`5`",
            "right": "`True`",
            "text": "`x > 3`",
            "none": "Nothing, since `big` has no `print` inside it",
        },
        correct="right",
        why={
            "right": "`5 > 3` is `True`, and `return` hands that value back to `print`. Values that are `True` or `False` are what this lesson calculates with.",
            "five": "`big` does not give back `x` itself, but what `x > 3` gives. What does a comparison give? See [Functions](/course/open/py-functions?lang=en).",
            "text": "Python does not give back the text of the line: it works the line out. What is `5 > 3`? See [Functions](/course/open/py-functions?lang=en).",
            "none": "`print(big(5))` prints what `big` gives back with `return`. What does it give back for 5? See [Functions](/course/open/py-functions?lang=en).",
        },
    )
    quick_return
    return (quick_return,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Every program in this course follows rules: an `if` tests whether something is true, and a function does the same steps every time. Long before the first computer, people asked whether reasoning itself could work like that: by rules that anyone, or any machine, can follow without understanding what the reasoning is about. Their answers gave computers the ideas you use in every lesson: logic, a program as a list of instructions, and calculating with true and false. And one answer was a limit: some questions no procedure can decide. In this lesson, you follow that line from Aristotle to 1936, and you write two of its ideas as Python functions.

    **An everyday example.** A referee at a chess tournament does not need to play well to check that a move is allowed: the rules are clear enough to check step by step. Could you check an argument the same way, by its form alone, without knowing what it is about?
    """)
    return


@app.cell(hide_code=True)
def predict_age():
    guess_age = L.guess(
        "age",
        question="Aristotle wrote down rules for which arguments are always right, such as: all squares are rectangles; all rectangles have four corners; so all squares have four corners. How long ago?",
        options={
            "medieval": "About 800 years ago",
            "right": "About 2,400 years ago",
            "renaissance": "About 300 years ago",
            "computers": "About 90 years ago, together with the first computers",
        },
        reveal="**About 2,400 years ago.** Aristotle set out the syllogism in the *Prior Analytics*, around 350 BCE. Logic hardly changed in the two thousand years after it, until Boole and others turned it into algebra in the 19th century.",
    )
    guess_age
    return (guess_age,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The syllogism.** Around 350 BCE, the Greek philosopher Aristotle described which forms of argument are always right. The best known is the **syllogism**: two premises and a conclusion. *All squares are rectangles. All rectangles have four corners. So all squares have four corners.* What makes it right is the form, not the words: write A for squares, B for rectangles and C for things with four corners, and you get *All A are B. All B are C. So all A are C.* An argument is **valid** when its conclusion is true in every situation in which its premises are true, whatever A, B and C stand for. *All squares have four corners. All rectangles have four corners. So all squares are rectangles.* has a true conclusion, but its form, *All A are C. All B are C. So all A are B.*, is not valid: put triangles in place of rectangles and things with corners in place of four corners, and both premises are true while the conclusion, all squares are triangles, is false.

        **Reasoning as calculating.** Around 1305, the philosopher Ramon Llull, from Majorca, made discs of paper that turn on each other, with basic ideas written around their edges: turning them gave every combination, a way to reason by turning instead of thinking. In 1685, the German philosopher and mathematician Gottfried Wilhelm Leibniz dreamed of a language in which every thought is a formula, so that two people who disagree could settle it by saying "Let us calculate". Leibniz also built one of the first machines that could multiply.

        **A machine with a program.** From 1837, the English mathematician Charles Babbage designed the Analytical Engine: a machine of gears that would follow instructions on punched cards. It was never built. In 1843, the mathematician Ada Lovelace published notes on the engine with step-by-step instructions to compute a series of numbers, the Bernoulli numbers, often called the first published computer program. Lovelace saw that such a machine could work with more than numbers, such as music, but wrote too that it "has no pretensions whatever to originate anything": it does what we know how to tell it.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **An algebra of true and false.** In 1854, the English mathematician George Boole published *An Investigation of the Laws of Thought*, which turns reasoning into algebra with two values: true and false. Three operations combine them: *and* gives true when both are true, *or* gives true when at least one is true, and *not* turns true into false and false into true. This is **Boolean logic**, and Python has it built in: the values `True` and `False`, and the words `and`, `or` and `not`. A **truth table** lists the outcome for every combination of values: two values that are each true or false give four rows. In the 1930s, Claude Shannon showed that circuits of electrical switches can do Boole's algebra, which is how every chip calculates today.

        **If p, then q.** A shop says: "If you pay by card, you type your PIN." Who breaks that rule? Only someone who pays by card and types no PIN. Someone who pays cash breaks nothing, PIN or no PIN. So "if p, then q" is false in one row of its truth table only: p true and q false. And "all A are B" says the same about every thing at once: for every thing, if it is A, then it is B.

        **The decision problem.** In 1928, the German mathematicians David Hilbert and Wilhelm Ackermann asked a question that became famous under its German name, the **Entscheidungsproblem**, the decision problem: is there a procedure, a list of steps that a person or a machine can follow without thinking, that decides for every statement of logic whether it is valid? With such a procedure, a large part of mathematics would become calculating, as Leibniz had dreamed. In 1936, the American logician Alonzo Church and the English mathematician Alan Turing each showed that no such procedure exists. For the proof, Turing described a very simple machine on paper that can carry out any procedure: the idea of a computer that runs any program, a few years before the first electronic computers were built.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **syllogism** | SIL-uh-jiz-um | an argument with two premises and a conclusion, such as all A are B, all B are C, so all A are C | |
        | **valid** | | an argument whose conclusion is true in every situation in which its premises are true | |
        | **Boolean logic** | BOO-lee-un | Boole's algebra of true and false, with *and*, *or* and *not* | `True`, `False` |
        | `and` | | true when both sides are true | `True and False` gives `False` |
        | `or` | | true when at least one side is true | `True or False` gives `True` |
        | `not` | | turns true into false, and false into true | `not True` gives `False` |
        | **truth table** | | a table with the outcome for every combination of true and false | |
        | **Entscheidungsproblem** | ent-SHY-doongs-pro-blame | German for decision problem: does a procedure exist that decides for every statement of logic whether it is valid? No, since 1936 | |
        """),
        L.watch_out("In everyday language, \"coffee or tea?\" usually means one of the two. Python's `or` is `True` when both sides are `True` as well: `True or True` gives `True`."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Turning a rule into a test in Python:

    1. Name the parts that are true or false, such as `p` and `q`, or `a[k]` and `b[k]` for thing `k`.
    2. Ask when the rule is broken, and write that case with `and`, `or` and `not`.
    3. For a rule about all things, go through the things with `for`, and `return False` at the first thing that breaks the rule.
    4. After the loop, no thing broke the rule: `return True`.
    5. Try it on a case where you know the answer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell first prints a truth table: for each combination of `p` and `q`, the values of `p and q`, `p or q` and `not p`. Then it keeps four shapes in lists, with one value per shape, in the order a square, a long rectangle, a kite and a circle: `squares`, `rectangles`, `corners` for the shapes with four corners, and `curved` for the round one. `some_are(a, b)` tests "some A are B": it goes through the things, and gives back `True` at the first thing that is A and B. Run the cell.
    """)
    return


@app.cell
def example_logic():
    for p in [False, True]:
        for q in [False, True]:
            print(p, q, "|", p and q, p or q, not p)

    squares = [True, False, False, False]
    rectangles = [True, True, False, False]
    corners = [True, True, True, False]
    curved = [False, False, False, True]


    def some_are(a, b):
        for k in range(len(a)):
            if a[k] and b[k]:
                return True
        return False


    print(some_are(rectangles, squares))
    print(some_are(curved, corners))
    return corners, curved, p, q, rectangles, some_are, squares


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The table has four rows, one for each combination of `p` and `q`: `p and q` is `True` in the last row only, `p or q` in the last three, and `not p` in the first two. Then `some_are(rectangles, squares)` gives `True` at the first shape: the square is a rectangle and a square. `some_are(curved, corners)` goes through all four shapes without finding a round one with four corners, and gives `False` after the loop. One thing is enough to make "some A are B" true; one thing is enough to make "all A are B" false.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_implies():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. If p, then q

        `implies(p, q)` gets two values that are each `True` or `False`, and gives back whether "if p, then q" is true. `broken` says whether the promise is broken, and the function gives back `not broken`: true when the promise is kept. Replace the `...` with a value for `broken`, made from `p` and `q`.

        The check calls `implies(True, False)`: you pay by card and type no PIN. Then `implies(False, False)`, you pay cash and type no PIN, and the other two rows of the truth table.
        """),
        L.task("Make `broken` true only when the promise is broken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_implies():
    box_implies = L.code_box("implies", lines=4)
    box_implies
    return (box_implies,)


@app.cell(hide_code=True)
def check_implies(box_implies):
    result_implies = L.check("implies", box_implies.value)
    result_implies
    return (result_implies,)


@app.cell(hide_code=True)
def hints_implies():
    L.hints(
        "implies",
        [
            "In the shop, `p` is paying by card and `q` is typing the PIN. `broken` is true in one row only: which values do `p` and `q` have there?",
            "`p` has to be `True` there, and `q` has to be `False`. Something that is `True` when a value is `False` is made with `not`; two things that must both be true are joined with `and`.",
            "`    broken = p and ___`",
        ],
        why="`broken = p and not q` is true only when you pay by card and type no PIN. `return not broken` then gives `False` in that row, and `True` in the other three.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_all():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. All A are B

        `all_are(a, b)` gets two lists with one value per thing: `a[k]` says whether thing `k` is A, and `b[k]` whether it is B. The function gives back whether all A are B. The loop goes through the things with `k` in `range(len(a))`, and gives back `False` at the first thing that breaks the rule; after the loop comes `return True`. Replace the `...` with a test that is `True` for a thing that breaks the rule.

        The check calls `all_are(C.SQUARES, C.RECTANGLES)`: are all squares rectangles? `C.SQUARES` is `[True, False, False, False]` and `C.RECTANGLES` is `[True, True, False, False]`, for the four shapes of the worked example. Then whether all rectangles are squares, whether all things with four corners are rectangles, with `C.CORNERS`, which is `[True, True, True, False]`, whether all rectangles have four corners, and four short lists of their own.
        """),
        L.task("Test whether thing `k` breaks \"all A are B\"."),
    ])
    return


@app.cell(hide_code=True)
def exercise_all():
    box_all = L.code_box("all", lines=6)
    box_all
    return (box_all,)


@app.cell(hide_code=True)
def check_all(box_all):
    result_all = L.check("all", box_all.value)
    result_all
    return (result_all,)


@app.cell(hide_code=True)
def hints_all():
    L.hints(
        "all",
        [
            "Exercise 1 again, for one thing: the rule \"if it is A, then it is B\" is broken by a thing for which `a[k]` is true and `b[k]` is false.",
            "With the four shapes and \"all squares are rectangles\": the square is both, and the other three are not squares. A thing that breaks the rule would be a square that is not a rectangle.",
            "`        if a[k] and ___:`",
        ],
        why="`if a[k] and not b[k]:` finds a thing that is A and not B. One such thing is enough to make \"all A are B\" false; when the loop finds none, the function gives back `True`. A list without things gives `True` as well: nothing breaks the rule.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decide():
    mo.md(r"""
    ### Exercise 3. What 1936 showed

    The decision problem of 1928, and the answer of 1936.
    """)
    return


@app.cell(hide_code=True)
def choice_decide_cell():
    choice_decide = L.choice(
        "decide",
        question="In 1928, Hilbert and Ackermann asked whether a procedure can decide, for every statement of logic, whether it is valid. What did Church and Turing show in 1936?",
        options={
            "faster": "That such a procedure exists, but needs a faster machine than any of 1936",
            "boole": "That Boole's algebra has an error, so logic had to start over",
            "right": "That no procedure, on any machine, can decide this for every statement",
            "engine": "That Babbage's Analytical Engine would have been such a procedure, if it had been built",
        },
        correct="right",
        why={
            "right": "Church and Turing each showed in 1936 that no such procedure exists, however fast the machine: some questions of logic cannot be decided by following steps. For the proof, Turing described a simple machine that can carry out any procedure, the idea behind every computer since.",
            "faster": "Speed was not the problem: the answer holds for every machine, however fast. What did Church and Turing show about every procedure?",
            "boole": "Boole's algebra stood firm, and every chip still uses it. What did the answer of 1936 say about procedures?",
            "engine": "The Analytical Engine could follow a program, but no program decides every statement of logic. What did Church and Turing show about every procedure?",
        },
    )
    choice_decide
    return (choice_decide,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [A short history of AI](/course/open/start-short-history?lang=en), AI began in 1956 with programs that reason by rules. This lesson showed where that idea comes from: Aristotle's syllogisms, Leibniz's dream of calculating instead of arguing, the machine with a program of Babbage and Lovelace, and Boole's algebra of true and false, which every `if` in your programs tests, as in [Functions](/course/open/py-functions?lang=en). And it showed a limit that holds for every computer: no procedure decides every statement of logic. In the next lesson, *Cybernetics: feedback before AI*, you follow another line that came before AI: machines that steer themselves by measuring how far they are from a goal.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_decide, result_all, result_implies):
    L.wrap_up(result_implies, result_all, choice_decide)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
