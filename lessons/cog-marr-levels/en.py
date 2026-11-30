# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-marr-levels. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-marr-levels", "en")
    C = L.checks   # the course's add_columns and one_and_zeros, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en), and one about [Functions](/course/open/py-functions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cogsci():
    quick_cogsci = L.choice(
        "quick-cogsci",
        question="What did cognitive science do that behaviorism did not?",
        options={
            "measure": "Measure behavior in experiments",
            "right": "Describe the steps between stimulus and response, and test them with experiments",
            "introspect": "Rely on people describing their own thoughts",
            "neurons": "Explain each thought by the neurons that fire for it, since a mind is nothing but its neurons and needs no other description",
        },
        correct="right",
        why={
            "right": "Right: cognitive science opened the box between stimulus and response. In this lesson, you meet a way to explain what happens inside such a box, at three levels.",
            "measure": "Behaviorists measured behavior too, and very carefully. What did cognitive science add about what happens in between? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
            "introspect": "Cognitive science tests its ideas with experiments, not with what people say about their own thoughts alone. What did it add to behaviorism? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
            "neurons": "Cognitive science describes a mind as information processing, not as a list of neurons. What did it add to behaviorism? See [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en).",
        },
    )
    quick_cogsci
    return (quick_cogsci,)


@app.cell(hide_code=True)
def quick_check_return():
    quick_return = L.choice(
        "quick-return",
        question="What does `return` do in a function?",
        options={
            "print": "It shows a value on the screen",
            "name": "It names the function",
            "right": "It gives a value back to the code that called the function, and ends the function",
            "repeat": "It runs the function again from the top, as many times as there are lines in it, until the last line is reached",
        },
        correct="right",
        why={
            "right": "Right: the value after `return` is what the call gives back. In this lesson, your functions give back a list of digits and `True` or `False`.",
            "print": "Showing a value is what `print` does; the value does not come out of the function. What does `return` do with it? See [Functions](/course/open/py-functions?lang=en).",
            "name": "The name comes after `def`. What does `return` do with the value after it? See [Functions](/course/open/py-functions?lang=en).",
            "repeat": "A function runs once for each call, and `return` ends it. What happens to the value after `return`? See [Functions](/course/open/py-functions?lang=en).",
        },
    )
    quick_return
    return (quick_return,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A brain reads a word; a neural network on a GPU reads it too. Do the two do the same thing? The question has no answer until you say which kind of same you mean: the same task, the same steps, or the same stuff they run on. The vision scientist David Marr gave a way to keep these apart: any system that processes information can be explained at three levels, and each level asks something else. Researchers use the three levels to this day, to compare a brain with an AI system and to say what an explanation of a mind, or of a model, still lacks. In this lesson, you meet Marr's three levels, you write an algorithm for addition, and you test in Python how much the way a number is written matters.

    **An everyday example.** A child adds 37 and 48 with pencil and paper: 7 and 8 make 15, write 5 and carry 1; 3 and 4 and the 1 make 8: 85. At the checkout, a cash register adds the prices of your shopping. Both add, and both may even take the same steps, while one is made of wires and transistors and the other of a brain, a pencil and paper.
    """)
    return


@app.cell(hide_code=True)
def predict_same():
    guess_same = L.guess(
        "same",
        question="A child adds two numbers with pencil and paper, and a cash register adds the same two numbers. In what are the two the same?",
        options={
            "nothing": "In nothing: one is a person and the other a machine",
            "right": "In what they compute, and possibly in how, but not in what they are made of",
            "everything": "In everything, since the same sum is the same process",
            "answer": "Only in the answer: the child carries digits, while a machine works so differently inside that no step of the two can be compared",
        },
        reveal="**In what they compute, possibly in how, and not in what they are made of.** Marr wrote that the child \"may be using the same algorithm that is implemented by the wires and transistors of the cash register in the neighborhood supermarket\". In this lesson, those are three different levels of explanation.",
    )
    guess_same
    return (guess_same,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **David Marr.** David Marr studied vision: how a brain, or a machine, turns the light in the eyes into a picture of the world. From 1973, Marr worked at the Artificial Intelligence Laboratory of the Massachusetts Institute of Technology, and from 1977 in its department of psychology. Marr died in 1980; a book on vision, written in the last months of Marr's life, appeared in 1982. Its first chapter sets out a way to explain any system that processes information, worked out together with Tomaso Poggio.

        **Three levels.** Marr's book names "The three levels at which any machine carrying out an information-processing task must be understood." The top level, the **computational theory**, asks: "What is the goal of the computation, why is it appropriate, and what is the logic of the strategy by which it can be carried out?" The middle level asks for a representation and an algorithm: "what is the representation for the input and output, and what is the algorithm for the transformation?" The bottom level, the **hardware implementation**, asks: "How can the representation and algorithm be realized physically?" Today, the three are usually called the computational, the algorithmic and the implementation level: together, **Marr's levels**.

        **The cash register.** Marr's own example is a cash register. At the top level: "What it does is arithmetic, so our first task is to master the theory of addition." Why addition, and not something else? Because a cash register must follow rules such as these: "If you buy nothing, it should cost you nothing;" "The order in which goods are presented to the cashier should not affect the total." And "If you buy an item and then return it for a refund, your total expenditure should be zero." Marr adds: "It is a mathematical theorem that these conditions define the operation of addition, which is therefore the appropriate computation to use." That is the what and the why. Then: "If the first of our levels specifies what and why, this second level specifies how." For addition, Marr chose Arabic numerals as the representation, and as the algorithm "adding the least significant digits first", with a **carry** "if the sum exceeds 9." At the third level, the same steps can run in very different stuff: "The child who methodically adds two numbers from right to left, carrying a digit when necessary, may be using the same algorithm that is implemented by the wires and transistors of the cash register in the neighborhood supermarket, but the physical realization of the algorithm is quite different in these two cases."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Representation.** Marr wrote: "A representation is a formal system for making explicit certain entities or types of information, together with a specification of how the system does this." The number thirty-seven is 37 in Arabic numerals, XXXVII in Roman numerals, and 100101 in **binary**, which "makes explicit the number's decomposition into powers of 2." The choice matters: "if one chooses the Arabic numeral representation, it is easy to discover whether a number is a power of 10 but difficult to discover whether it is a power of 2. If one chooses the binary representation, the situation is reversed." With Roman numerals, adding is hard, and multiplying even harder. In Marr's words, "any particular representation makes certain information explicit at the expense of information that is pushed into the background and may be quite hard to recover."

        **Loosely coupled.** "These three levels are coupled, but only loosely." One computation can have several algorithms: "even for a given fixed representation, there are often several possible algorithms for carrying out the same process." And one algorithm can run in several kinds of hardware: "the same algorithm may be implemented in quite different technologies." So each level needs its own answer. Marr held that the top level mattered most: "trying to understand perception by studying only neurons is like trying to understand bird flight by studying only feathers: It just cannot be done. In order to understand bird flight, we have to understand aerodynamics;" Marr was just as critical of programs: "For far too long, a heuristic program for carrying out some task was held to be a theory of that task, and the distinction between what a program did and how it did it was not taken seriously."

        **From image to shape.** Marr's own theory of vision goes through a row of representations. An image is a brightness for each point. The **primal sketch** makes explicit where that brightness changes, "primarily the intensity changes there", such as edges and blobs. The 2½-D sketch adds "the orientation and rough depth of the visible surfaces", as seen by the viewer. The 3-D model representation describes "shapes and their spatial organization in an object-centered coordinate frame": the shape of the object itself, from whichever side you look. Each stage makes explicit what the stage before left in the background.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Marr's levels** | MARZ LEV-ulz | Marr's three levels for explaining any system that processes information: what problem it solves and why (computational), how it represents and processes the information (algorithmic), and how that is built in hardware or brain tissue (implementation) | — |
        | **computational theory** | kom-pyoo-TAY-shun-ul THEER-ee | the top level: what a system computes, and why that is the right thing to compute | `sum` |
        | **hardware implementation** | HARD-wair im-pluh-men-TAY-shun | the bottom level: what the representation and algorithm run in, such as transistors or neurons | — |
        | **carry** | KAIR-ee | the 1 that a column passes on to the next when its sum exceeds 9 | `carry` |
        | **binary** | BY-nuh-ree | writing numbers with only 0 and 1, in powers of 2: 37 is 100101 | `format(37, "b")` |
        | **primal sketch** | PRY-mul SKETCH | Marr's first stage of vision: where the brightness of an image changes, such as at edges | — |
        """),
        L.watch_out("The three levels are not three parts of a machine. They are three questions about the same machine, and each needs its own answer."),
        L.watch_out("The same answers do not mean the same algorithm. Two systems that agree on every test agree at the top level; whether they get there with the same steps is a separate question."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To explain a system that processes information at Marr's three levels:

    1. Computational theory: say what the system computes, and why that is the right thing; write down the rules a correct answer must follow.
    2. Representation: say how input and output are written down, and what that makes easy to see.
    3. Algorithm: give the steps that turn the input into the output in that representation.
    4. Hardware implementation: say what the steps run in, such as transistors or neurons.
    5. Keep the levels apart: the same computation can have other algorithms, and the same algorithm other hardware.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Start at the top level: Marr's rules for a cash register, checked with Python's `sum`, which adds up the numbers of a list. Three prices give a total; the same prices in another order should give the same total; buying nothing should cost nothing; and an item of 4 bought and returned should change nothing. Run the cell.
    """)
    return


@app.cell
def example_theory():
    prices = [3, 5, 2]
    print(sum(prices))
    print(sum([2, 5, 3]))
    print(sum([]))
    print(sum([3, 5, 2, 4, -4]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    10, 10, 0 and 10: `sum` follows all three rules. That is the computational theory of the cash register: what is computed, and why it is the right thing. It says nothing about how `sum` does it. In Exercise 1, you write the how: the algorithm of Marr's child and cash register.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_columns():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Adding with a carry

        `add_columns(a, b)` adds two numbers column by column. Each number is a list of digits stored from the right: `[7, 3]` is 37, first the ones and then the tens, in the order in which you add them. Both lists have as many digits; a shorter number gets zeros, so 995 + 5 is `add_columns([5, 9, 9], [5, 0, 0])`. `digits` collects the digits of the sum and `carry` holds the carry, 0 at the start. The `for` loop goes over the columns with `i` in `range(len(a))`, and `total = a[i] + b[i] + carry` adds a column with the carry of the column before. When the condition holds, `digits.append(total - 10)` writes the ones of the sum and `carry = 1` carries 1 to the next column; otherwise, `digits.append(total)` writes the sum and `carry` goes back to 0. After the loop, `digits.append(carry)` adds the last carry, and `return digits` gives the list back. Replace the `...` with the condition for a carry: the sum of the column is too large for one digit.

        The check calls `add_columns([6, 4], [4, 6])`, 46 + 64, which should give `[0, 1, 1]`, 110, and `add_columns([5, 4], [4, 5])`, 45 + 54, which should give `[9, 9, 0]`: 99, with a last carry of 0. Then other sums, such as 995 + 5. The picture writes three sums the usual way round, with your digits at the bottom.
        """),
        L.task("Carry 1 when the sum of a column is too large for one digit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_columns():
    box_columns = L.code_box("columns", lines=14)
    box_columns
    return (box_columns,)


@app.cell(hide_code=True)
def check_columns(box_columns):
    result_columns = L.check("columns", box_columns.value)
    result_columns
    return (result_columns,)


@app.cell(hide_code=True)
def hints_columns():
    L.hints(
        "columns",
        [
            "The `if` decides when a column needs a carry. `total` is the sum of the column, with the carry of the column before. Which comparison is true when `total` no longer fits in one digit, in Marr's words when the sum exceeds 9?",
            "Check by hand for 46 + 64: the ones give 6 + 4 = 10, too large for one digit, so write 0 and carry 1. The tens give 4 + 6 + 1 = 11: write 1 and carry 1. The list is `[0, 1, 1]`, 110.",
            "`        if ___:`",
        ],
        why="`total > 9` carries as soon as the sum of a column is too large for one digit, 10 too, with the carry of the column before counted in. That is the algorithm Marr describes: the ones first, and a carry when the sum exceeds 9.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zeros():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The same function in two representations

        `one_and_zeros(text)` gives back `True` when `text` is a 1 with only zeros after it, such as `"1000"`, and `False` otherwise. In decimal, such a text is a power of 10; in binary, a power of 2. The first `if` gives back `False` when `text` does not begin with a 1: `text[0]` is its first character. The `for` loop goes over every `digit` after the first, in `text[1:]`, and the second `if` gives back `False` as soon as one `digit` breaks the pattern. A text that gets through the whole loop is a 1 with zeros, and `return True` says so. Replace the `...` with the condition for a `digit` that breaks the pattern: a digit that is not a zero.

        `format(n, "b")` writes a whole number `n` in binary, as `str(n)` writes it in decimal: `format(37, "b")` gives `"100101"`, Marr's own example. The check calls `one_and_zeros("1000")`, which should give `True`, and `one_and_zeros("100101")`, 37 in binary, which should give `False`. Then other texts, in decimal and in binary. The picture gives your function ten numbers, each in both representations.
        """),
        L.task("Give False as soon as a digit after the first breaks the pattern."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zeros():
    box_zeros = L.code_box("zeros", lines=8)
    box_zeros
    return (box_zeros,)


@app.cell(hide_code=True)
def check_zeros(box_zeros):
    result_zeros = L.check("zeros", box_zeros.value)
    result_zeros
    return (result_zeros,)


@app.cell(hide_code=True)
def hints_zeros():
    L.hints(
        "zeros",
        [
            "The loop looks at each `digit` after the first. A 1 with zeros has only zeros there, so the function can give back `False` as soon as one `digit` is something else. Which comparison is true for a `digit` that is not the text `\"0\"`?",
            "Check by hand for \"1024\": it begins with 1, the next digit is 0, and then comes 2, which is not a zero: `False`. In binary, 1024 is \"10000000000\": `True`.",
            "`        if ___:`",
        ],
        why="`digit != \"0\"` stops at the first digit that is not a zero. The same function finds powers of 10 in decimal text and powers of 2 in binary text: what it can see depends on the representation, as Marr said.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_levels():
    mo.md(r"""
    ### Exercise 3. At which level the same?

    Two systems give the same answers. What does that tell you, at Marr's levels?
    """)
    return


@app.cell(hide_code=True)
def choice_levels_cell():
    choice_levels = L.choice(
        "levels",
        question="A neural network on a GPU and a program of rules on a laptop give the same answer to every sum you try. At which of Marr's levels do you know they are the same?",
        options={
            "all": "At all three levels, since the same answers need the same steps",
            "right": "At the computational level: both compute the same thing, while how and in what can differ",
            "hardware": "At the implementation level, since both run on chips",
            "none": "At none of the levels, since a neural network and a program of rules are too different to compare, so Marr's levels do not apply to them at all",
        },
        correct="right",
        why={
            "right": "Right: the same answers show the same computation. Whether the steps are the same is a question for the algorithmic level, and the hardware differs anyway.",
            "all": "The same answers can come from different steps: Marr's child and cash register could use different algorithms and still agree. Which level do the answers alone tell you about?",
            "hardware": "A GPU and a laptop's processor are both chips, but very different ones, and the answers say nothing about the chips. Which level do the same answers tell you about?",
            "none": "Marr's levels apply to any system that processes information, a network or a program of rules. Which level do the same answers tell you about?",
        },
    )
    choice_levels
    return (choice_levels,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Cognitive science: the mind as information processing](/course/open/cog-cognitive-science?lang=en), cognitive science opened the box between stimulus and response; Marr says what it takes to explain what happens inside: what is computed and why, how, and in what. With [Functions](/course/open/py-functions?lang=en), you wrote two algorithms: your `add_columns` is the column addition of Marr's child and cash register, and your `one_and_zeros` showed that the same steps find powers of 10 or powers of 2, depending on the representation. In *Measuring a mind: reaction times and brain scans*, you see how psychologists test ideas about the algorithm of a mind from outside, and how brain scans look at its implementation.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_levels, result_columns, result_zeros):
    L.wrap_up(result_columns, result_zeros, choice_levels)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
