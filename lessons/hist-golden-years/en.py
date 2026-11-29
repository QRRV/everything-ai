# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-golden-years. Route: course/route/lessen/mens.yaml. Checks, the blocks worlds and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-golden-years", "en")
    C = L.checks   # the blocks worlds, their rules and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en) and [Dictionaries](/course/open/py-dicts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_feedback():
    quick_feedback = L.choice(
        "quick-feedback",
        question="A heater adds half of the gap to the goal at each step. An old thermostat turns its heater on whenever the room is too cold. Which of the two is negative feedback?",
        options={
            "first": "Only the heater that adds half of the gap, since its correction depends on the size of the gap",
            "second": "Only the old thermostat, since it turns on and off",
            "right": "Both: each one works against the gap between the room and the goal",
            "neither": "Neither: negative feedback would make the room colder",
        },
        correct="right",
        why={
            "right": "Both correct against the gap: one by an amount that depends on the gap, the other always by the same amount. In this lesson, programs do not steer by feedback, but follow rules that people wrote down.",
            "first": "The old thermostat corrects too, always by the same amount. Does its correction work against the gap or with it? See [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en).",
            "second": "The heater that adds half of the gap makes the gap smaller at each step too. Which way does its correction go? See [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en).",
            "neither": "Negative says which way the correction works: against the gap, not toward the cold. What do both devices do when the room is too cold? See [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en).",
        },
    )
    quick_feedback
    return (quick_feedback,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question="What does this program show?\n\n```python\non = {\"A\": \"table\", \"B\": \"A\"}\non[\"B\"] = \"table\"\non[\"C\"] = \"B\"\nprint(len(on), on[\"B\"])\n```",
        options={
            "two": "`2 A`: a dictionary does not change after it is made",
            "same": "`3 A`: a new key is added, and a key that exists keeps its first value",
            "right": "`3 table`: `\"B\"` gets a new value, and `\"C\"` is added",
            "error": "An error: `\"C\"` is not a key of `on` yet, so nothing can be stored under it",
        },
        correct="right",
        why={
            "right": "`on[\"B\"] = \"table\"` replaces the value of a key that exists, and `on[\"C\"] = \"B\"` adds a new key. In this lesson, one line like that moves a block.",
            "two": "A line with square brackets and `=` changes the dictionary. How many keys does `on` have after those two lines? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "same": "Giving a key that exists a new value replaces the old one. What is `on[\"B\"]` after the second line? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "error": "Giving a new key a value adds the key; only reading a key that is missing gives an error. Is `on[\"C\"]` read or set here? See [Dictionaries](/course/open/py-dicts?lang=en).",
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In the years after 1956, AI researchers were confident. Their programs proved theorems of school geometry, solved integrals and held a conversation about blocks on a table, and many researchers expected that cleverer programs were only a matter of time. These programs followed rules for symbols, and they worked best in a small world with few things in it. Those years still shape how people talk about AI: a program that shines in a demonstration and stumbles in the real world. In this lesson, you build such a small world yourself: blocks on a table, kept in a dictionary, with rules that refuse what cannot be done.

    **An everyday example.** A game of chess has a small world: 64 squares, 32 pieces and rules that fit on one page. A walk to the shop has no such world: cars, dogs, puddles, a friend who calls out to you, a road that is suddenly closed. For which of the two would you rather write the rules?
    """)
    return


@app.cell(hide_code=True)
def predict_pyramids():
    guess_pyramids = L.guess(
        "pyramids",
        question="SHRDLU, a program from about 1970, moved blocks and pyramids in a world on a screen, and talked about it in English. Someone asked: \"CAN A PYRAMID SUPPORT A PYRAMID?\" SHRDLU answered: \"I DON'T KNOW.\" Then the person typed: \"STACK UP TWO PYRAMIDS.\" What did SHRDLU do?",
        options={
            "ok": "It stacked two pyramids and said \"OK.\"",
            "right": "It tried, failed and said \"I CAN'T.\"",
            "ask": "It asked which two pyramids were meant",
            "know": "It said \"I DON'T KNOW.\" again, without trying, since it had no rule about pyramids on pyramids",
        },
        reveal="**It tried, failed and said \"I CAN'T.\"** SHRDLU did not know the answer to the question, but it could try in its own world and see what happened. That is the strength of a world this small: a program can know every block and every rule in it. In this lesson, you build a world like that.",
    )
    guess_pyramids
    return (guess_pyramids,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Programs that seemed to think.** In [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en), you saw that AI went another way after 1956, with rules and symbols. The years from 1956 to 1974 are often called the golden years of AI. In 1959, Herbert Gelernter built a program that proved theorems of school geometry; in 1961, James Slagle's SAINT solved integrals from calculus. Such programs work with symbols: signs such as `x`, `+` or `ON` that stand for something, combined by rules that people wrote down. Most of the money came from DARPA, the research agency of the American Department of Defense: MIT's Project MAC, which started in 1963, got two million dollars.

        **Lisp.** For programs that work with symbols, John McCarthy began a new programming language at MIT in 1958: **Lisp**, after *List Processor*, and written LISP at the time. In Lisp, everything is a list between parentheses: `(PLUS 2 3)` is a list of three symbols, and at the same time the instruction to add 2 and 3. Since a program is itself a list, a Lisp program can build and change other programs as easily as data. McCarthy described the language in 1960, in *Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I*. The programmer Steve Russell saw that one function from that paper, `eval`, could run Lisp programs, and wrote it out by hand for the IBM 704 computer. For decades, Lisp was the main language of AI research.

        **Microworlds.** The real world turned out to be far too big for rules written by hand. In 1970, Marvin Minsky and Seymour Papert at MIT proposed to work in **microworlds**: small, made-up worlds with only a few kinds of things and a few rules, in which a program can know everything. The hope was that a program that fully understands a small world could later grow into one that understands more.

        **SHRDLU.** The best-known microworld was the **blocks world**: blocks, pyramids and a box on a table, which a program can stack and move. From 1968 to 1970, Terry Winograd wrote SHRDLU at MIT, in Lisp and Micro Planner. A person typed English, and SHRDLU moved the blocks in a world shown on a screen, answered questions and said what it could not do. The conversation began like this:

        > Person: Pick up a big red block.<br>
        > SHRDLU: OK.

        Later, the person asked "Can a pyramid be supported by a block?", and SHRDLU answered "YES." Its odd name comes from ETAOIN SHRDLU, the order of the letter keys on a Linotype, a machine that set type for newspapers, by how often each letter is used in English. In the picture below, a blocks world is a dictionary in Python: for each block, what it stands on.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the small world hid.** In a microworld, a program knows every block and every rule. The world outside has no such edge: there are always more things, more exceptions and more ways in which a sentence can be meant, and the number of possibilities to check grows very fast as a problem gets bigger. Programs that shone in their microworlds did not grow into programs for the real world. When the big promises did not come true, the money dried up, and by 1974 the golden years were over: the first AI winter began, although historians disagree about how cold it was.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **Lisp** | | a programming language from 1958 by John McCarthy, built around lists and symbols; for decades the main language of AI research | |
        | **microworld** | MY-kro-world | a small, made-up world with only a few kinds of things and a few rules, in which a program can know everything | |
        | **blocks world** | | a microworld of blocks on a table, which a program can stack and move | `world` |
        """),
        L.watch_out("SHRDLU seemed to understand English, but only sentences about its own blocks. When the person used a word from outside its world, it answered: `SORRY, I DON'T KNOW THE WORD \"STEEPLE\".` Its understanding stopped where its microworld stopped."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Building a small world with rules in Python:

    1. Write the world as a dictionary: for each block, what it stands on, another block or `"table"`.
    2. Read the world from the dictionary: `world["C"]` says what `C` stands on.
    3. To find out whether anything stands on a block, go through the dictionary and compare each value with that block.
    4. Before a move, check the rules: the block must be clear, and so must the target, unless the target is the table.
    5. Only then change the world: one line with `=` moves a block.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell keeps the world of the picture in the dictionary `world`. The loop goes through the blocks and collects the ones that stand on the table in `on_table`. Then one line puts `C` on `B`, and the cell prints the world again. Run the cell.
    """)
    return


@app.cell
def example_blocks():
    world = {"A": "table", "B": "table", "C": "A"}
    on_table = []
    for block in world:
        if world[block] == "table":
            on_table.append(block)
    print(on_table)
    world["C"] = "B"
    print(world)
    return on_table, world


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The blocks on the table are `['A', 'B']`. Then `world["C"] = "B"` moves `C` from `A` to `B`, and the dictionary says `{'A': 'table', 'B': 'table', 'C': 'B'}`. Nothing in the cell checked whether that move was allowed: Python would just as well put `C` on a block that something already stands on. In Exercises 1 and 2, you write the rules that SHRDLU's world kept.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_clear():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Is anything on it?

        A block is clear when nothing stands on it: only a clear block can be picked up. `is_clear(world, block)` goes through the blocks of `world` with `for other in world:`, and gives back `False` as soon as it finds a block `other` that stands on `block`. When the loop finds none, it gives back `True`. Replace the `...` with that test.

        The check calls `is_clear({"A": "table", "B": "table", "C": "A"}, "A")`, the world of the worked example, in which `C` stands on `A`, so the answer is `False`. With `"C"` in place of `"A"`, it should give `True`. Then a tower of three blocks, and other worlds.
        """),
        L.task("Write the test: does block `other` stand on `block`?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_clear():
    box_clear = L.code_box("clear", lines=6)
    box_clear
    return (box_clear,)


@app.cell(hide_code=True)
def check_clear(box_clear):
    result_clear = L.check("clear", box_clear.value)
    result_clear
    return (result_clear,)


@app.cell(hide_code=True)
def hints_clear():
    L.hints(
        "clear",
        [
            "What a block stands on is in the dictionary: you look it up with the block as the key, the way `world[\"C\"]` gives `\"A\"`. Compare what `other` stands on with `block`.",
            "In the world of the worked example, `C` stands on `A`. When the loop reaches `\"C\"` and `block` is `\"A\"`, the value of the key `\"C\"` is `\"A\"`: the same as `block`. So the test compares a value with `block`, using `==`.",
            "`        if ___ == block:`",
        ],
        why="`if world[other] == block:` looks up what `other` stands on, and compares it with `block`. The function stops with `False` at the first block on top of `block`; only after the whole loop does it reach `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_put():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Can that move be made?

        SHRDLU refused what its world did not allow. `can_put(world, block, target)` answers whether `block` can be put on `target`: another block, or `"table"`. The first test is already there: a block cannot go onto itself, and a block with something on it cannot be picked up, so then the function gives back `False`. The function may use `is_clear`, the course's own version of your function from Exercise 1. Replace the `...` with the last answer: the table always has room, and another block only when it is clear.

        The check calls `can_put({"A": "table", "B": "table", "C": "A"}, "C", "table")`: `C` onto the table, which is allowed. Then `C` onto `B`, allowed too, and `B` onto `A`, which is not, since `C` stands on `A`. Then other moves, in other worlds.
        """),
        L.task("Give back `True` when `target` is the table, or a block that nothing stands on."),
    ])
    return


@app.cell(hide_code=True)
def exercise_put():
    box_put = L.code_box("put", lines=5)
    box_put
    return (box_put,)


@app.cell(hide_code=True)
def check_put(box_put):
    result_put = L.check("put", box_put.value)
    result_put
    return (result_put,)


@app.cell(hide_code=True)
def hints_put():
    L.hints(
        "put",
        [
            "The answer has two parts, joined with `or`: `target == \"table\"` for the table, which always has room, and a test for a block as `target`.",
            "For a block as target, the question is the one from Exercise 1: does anything stand on it? `is_clear` answers that, given the world and the block it should look at.",
            "`    return target == \"table\" or ___`",
        ],
        why="`return target == \"table\" or is_clear(world, target)` is `True` for the table, and for a block only when nothing stands on it. In the world of the lesson, `B` onto `A` is refused: `is_clear(world, \"A\")` is `False`, since `C` stands on `A`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_small():
    mo.md(r"""
    ### Exercise 3. Why it looked so clever

    A small world, and a big impression.
    """)
    return


@app.cell(hide_code=True)
def choice_small_cell():
    choice_small = L.choice(
        "small",
        question="SHRDLU answered questions about its blocks so well that it seemed to understand English. Why did it look so clever in its blocks world?",
        options={
            "camera": "A camera and a robot arm let it see and touch real blocks",
            "right": "Its world was small and fully known, so rules written by hand could cover almost everything one could say about it",
            "learned": "It had read millions of English sentences about blocks and boxes, and learned from them how people talk about the things around them",
            "fast": "The computers of 1970 were fast enough to try every sentence in English",
        },
        correct="right",
        why={
            "right": "In a microworld, a program can know every object and every rule, so rules written by hand go a long way. Outside it, there are always more things and more ways to say something, and the rules ran out.",
            "camera": "SHRDLU's blocks existed only in the computer, shown on a screen. What made it easy to know everything about that world?",
            "learned": "SHRDLU learned nothing from examples: Winograd wrote its rules by hand. Where did its knowledge of blocks come from?",
            "fast": "The sentences one can make in English never run out. Can any computer try them all?",
        },
    )
    choice_small
    return (choice_small,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Cybernetics: feedback before AI](/course/open/hist-cybernetics?lang=en), machines corrected themselves by feedback; in this lesson, programs followed rules for symbols, in a world small enough for the rules to cover it. With what you learned in [Dictionaries](/course/open/py-dicts?lang=en), you kept a blocks world and wrote two of its rules: which blocks are clear, and which moves can be made. In the next lesson, *Expert systems and the boom of the 1980s*, rules leave the microworld and go to work: programs that store the knowledge of a specialist as if-then rules.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_small, result_clear, result_put):
    L.wrap_up(result_clear, result_put, choice_small)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
