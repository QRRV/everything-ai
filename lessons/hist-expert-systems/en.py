# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-expert-systems. Route: course/route/lessen/mens.yaml. Checks, the rules and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-expert-systems", "en")
    C = L.checks   # the rules of a computer order, the course's engine and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en) and [Repeating until something happens: while](/course/open/py-while?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_small():
    quick_small = L.choice(
        "quick-small",
        question="SHRDLU did well in its blocks world. Why did programs like it not grow into programs for the real world?",
        options={
            "screen": "The computers of the time could not draw a bigger world on a screen",
            "right": "The real world has far more things and exceptions than rules written by hand could cover",
            "lisp": "Lisp could only work with lists, and the real world is not made of lists, so every program had to start over in another language",
            "learned": "SHRDLU learned from examples, and the real world had too few",
        },
        correct="right",
        why={
            "right": "In a microworld, a program can know every thing and every rule; outside it, the rules ran out. In this lesson, researchers try another way: not a whole world, but the knowledge of one narrow field.",
            "screen": "Drawing the world was not the problem. What happened to the rules written by hand outside the blocks world? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
            "lisp": "Lisp was the main language of AI research for decades, and it could hold much more than blocks. What ran out when the world got bigger? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
            "learned": "SHRDLU learned nothing from examples: Winograd wrote its rules by hand. What happened to those rules outside its small world? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
        },
    )
    quick_small
    return (quick_small,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="What does this program show?\n\n```python\nn = 1\nrounds = 0\nwhile n < 20:\n    n = n * 3\n    rounds = rounds + 1\nprint(rounds, n)\n```",
        options={
            "two": "`2 9`: the loop stops before `n` goes past 20",
            "once": "`1 3`: the lines under `while` run once, as under `if`",
            "right": "`3 27`: the test is checked before each round, and 9 is still below 20",
            "forever": "Nothing: the loop never stops, since `n < 20` is checked only at the start and stays `True` from then on",
        },
        correct="right",
        why={
            "right": "Before each round, `while` checks `n < 20`: 1, 3 and 9 are below 20, so three rounds run, and `n` ends at 27. In this lesson, a `while` loop goes on round after round, until a round finds nothing new.",
            "two": "`while` checks the test before a round, not during it. When `n` is 9, is `n < 20` still `True`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "once": "Unlike `if`, `while` goes back to the test after each round. How many times is `n < 20` `True`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "forever": "`while` checks the test again before every round, and `n` grows each time. When does `n < 20` become `False`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    After the first AI winter, researchers changed course. Instead of a program that knows a little about everything, they built programs that know one narrow field well: the field of a specialist, such as which bacteria cause an infection, or which parts belong in a computer order. Such programs were the first AI that companies paid for, and in the 1980s they turned AI into a business. The same idea still runs in every program that applies rules written by people, such as the checks on a tax return or the rules of a game. In this lesson, you build the heart of such a program yourself: rules that make other rules fire.

    **An everyday example.** A good mechanic hears an engine and knows what is wrong. Ask how, and you get rules: "if it clicks when you turn the key, and the lights are dim, then the battery is flat." Write down enough of those rules, and could a computer do the mechanic's work?
    """)
    return


@app.cell(hide_code=True)
def predict_mycin():
    guess_mycin = L.guess(
        "mycin",
        question="MYCIN, a program from the 1970s, advised doctors on severe infections: which bacteria were the likely cause, and which antibiotic to give. In a test published in 1979, experts judged the advice of MYCIN and of five doctors from Stanford's medical school. How did MYCIN do?",
        options={
            "worse": "Worse than all five: rules on paper cannot match a doctor's experience",
            "middle": "In the middle: better than some of the doctors and worse than others",
            "right": "Better than all five doctors",
            "equal": "As good as the best of the five and no better, since its rules came from doctors like them",
        },
        reveal="**Better than all five doctors.** The experts found MYCIN's advice acceptable in 65 percent of the cases, and the advice of the five doctors in 42.5 to 62.5 percent. And yet MYCIN was never used in a hospital. In this lesson, you find out how such a program works, and why good advice was not enough.",
    )
    guess_mycin
    return (guess_mycin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Knowledge of one field.** In [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en), you saw that programs that shone in a small world did not grow into programs for the real world. Researchers at Stanford University tried another way. From the mid-1960s, Edward Feigenbaum, Bruce Buchanan, Joshua Lederberg and Carl Djerassi built DENDRAL, a program that worked out which molecule a chemist had, from the pattern of a mass spectrometer, a machine that weighs the pieces of a molecule. DENDRAL is often called the first expert system: its strength was not clever reasoning in general, but what it knew about chemistry.

        **MYCIN.** In the early 1970s, Edward Shortliffe wrote MYCIN at Stanford, as a doctoral dissertation. MYCIN asked about the patient, worked out which bacteria were the likely cause of a severe infection, and advised an antibiotic, with a dose by body weight. Its knowledge was in about 600 rules of the form "if ..., then ...", written down with doctors. Since medicine is seldom certain, each conclusion got a certainty factor: a number from −1 (surely false) to +1 (surely true).

        **Rules and an engine.** In MYCIN, the rules were kept apart from the program that applied them, and that split became the shape of every **expert system**: a program that gives advice in one narrow field, with rules written down with human experts on one side, and an **inference engine** on the other. The engine applies the rules to the facts of one case. When all the conditions of a rule are among the known facts, the rule fires, and its conclusion becomes a new fact. A new fact can make another rule fire, so the engine goes through the rules again, round after round, until a round finds nothing new. The engine itself knows nothing about medicine, so the same engine works with the rules of another field.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **XCON and the boom.** Expert systems became a business with XCON, which John McDermott of Carnegie Mellon University began in 1978 for the computer maker DEC. Customers ordered VAX computers to their own wishes, and XCON chose the parts of each system. From 1980, it was in use at DEC's plant in Salem, New Hampshire. By 1986, it had handled 80,000 orders, 95 to 98 percent of them right, and saved DEC about 25 million dollars a year. Companies everywhere started to build expert systems. In 1982, Japan began its Fifth Generation project, which ran until 1994 and cost about 57 billion yen, roughly 320 million dollars: computers that reason in logic, with many processors working at once. Britain answered with its Alvey research program (1984 to 1990), Europe with ESPRIT and the United States with the Strategic Computing Initiative.

        **The bottleneck.** The rules had to come out of the heads of experts, and that was slow. Experts often know what to do without being able to say why, and every rule had to be found, written down and tested by hand. This became known as the **knowledge acquisition bottleneck**. Thousands of rules were also hard to keep up to date: in 1987, XCON had about 6,200 rules and was difficult to maintain, and by 1989 it had more than 10,000. MYCIN, for all its good advice, was never used in practice: it stood on its own, a doctor had to type in every answer, and that was before personal computers. By the end of the 1980s the boom was over, and the Fifth Generation project ended without the commercial success Japan had hoped for.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **expert system** | | a program that gives advice in one narrow field, by applying rules written down with human experts | |
        | **inference engine** | IN-fer-ence EN-jin | the part of an expert system that applies the rules to the known facts: it fires each rule whose conditions are all known, round after round, until nothing new comes out | `chain` |
        | **knowledge acquisition bottleneck** | NOL-ij ak-wi-ZI-shun | the slow step of getting knowledge out of the heads of experts and into rules | |
        | `not in` | | `True` when an item is missing from a list, the opposite of `in` | `"wifi" not in ["antenna"]` gives `True` |
        """),
        L.watch_out("An inference engine has nothing to do with inference in machine learning, where the word means running a trained model to get an answer. Here, inference means drawing conclusions from rules and facts."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    A small expert system in Python, for a computer order like XCON's:

    1. Write each rule as a dictionary: under `"if"` a list of conditions, under `"then"` the conclusion.
    2. Keep the facts of one order in a list, such as `["graphics_card", "wifi"]`.
    3. A rule can fire when every condition is in the list of facts: one condition that is missing is enough to say no.
    4. Go through all the rules, and add the conclusion of each rule that can fire to the facts, unless it is there already.
    5. Do that again, round after round, until a round adds nothing new.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell has two rules about a printer: a printer needs a printer cable, and a printer cable needs a free port. The order has a printer. One `for` loop goes through the rules once, and adds the conclusion of each rule whose one condition is known. Run the cell.
    """)
    return


@app.cell
def example_printer():
    rules = [
        {"if": ["printer_cable"], "then": "free_port"},
        {"if": ["printer"], "then": "printer_cable"},
    ]
    facts = ["printer"]
    for rule in rules:
        condition = rule["if"][0]
        if condition in facts:
            facts.append(rule["then"])
    print(facts)
    return (facts,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The facts are `['printer', 'printer_cable']`. The first rule needs `printer_cable`, but when the loop looked at that rule, `printer_cable` was not there yet: it came from the second rule. So one round is not enough, and an engine has to go through the rules again, until a round adds nothing. In Exercise 1, you write the test for a rule with more than one condition; in Exercise 2, the rounds.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fire():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Can this rule fire?

        A rule can fire when all of its conditions are known. `can_fire(rule, facts)` goes through the conditions of `rule` with `for condition in rule["if"]:`, and gives back `False` as soon as one condition is missing from `facts`. When the loop finds none missing, it gives back `True`. Replace the `...` with that test.

        The check calls `can_fire({"if": ["big_case", "graphics_card"], "then": "extra_fan"}, ["graphics_card", "big_case"])`, which should give `True`: both conditions are known. With only `["graphics_card"]` as facts, the answer is `False`. Then the other rules of a computer order, with other facts.
        """),
        L.task("Write the test: is `condition` missing from `facts`?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_fire():
    box_fire = L.code_box("fire", lines=6)
    box_fire
    return (box_fire,)


@app.cell(hide_code=True)
def check_fire(box_fire):
    result_fire = L.check("fire", box_fire.value)
    result_fire
    return (result_fire,)


@app.cell(hide_code=True)
def hints_fire():
    L.hints(
        "fire",
        [
            "`condition` is one condition from the list `rule[\"if\"]`, such as `\"big_case\"`. The test should be `True` when that `condition` is missing from the list of facts.",
            "`in` checks whether an item is in a list, and gives `True` or `False`. Here you need the opposite, which is `in` with `not` in front of it, as in the table of new words.",
            "`        if condition ___:`",
        ],
        why="`if condition not in facts:` is `True` for a condition that is missing. The function stops with `False` at the first missing condition; only after the whole loop does it reach `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Round after round

        Now the inference engine. In each round, `chain(rules, facts)` goes through all the rules with `for rule in rules:`, and adds the conclusion of each rule that can fire, and is not known yet, to `facts`. `found` counts how many new facts a round adds. The `while` loop should go on as long as the last round found something; `found` starts at 1, so the first round always runs. Replace the `...` with that test. The function may use `can_fire`, the course's own version of your function from Exercise 1.

        The check calls `chain(rules, ["graphics_card", "wifi"])`, with the four rules from the picture of Exercise 1 as `rules`. It should give `["graphics_card", "wifi", "big_power_supply", "antenna", "big_case", "extra_fan"]`. Then other orders, and the rules in another order.
        """),
        L.task("Write the test of the `while` loop: did the last round find a new fact?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_chain():
    box_chain = L.code_box("chain", lines=10)
    box_chain
    return (box_chain,)


@app.cell(hide_code=True)
def check_chain(box_chain):
    result_chain = L.check("chain", box_chain.value)
    result_chain
    return (result_chain,)


@app.cell(hide_code=True)
def hints_chain():
    L.hints(
        "chain",
        [
            "`found` counts the new facts of the last round. The loop should go on as long as `found` is more than zero, and stop after a round that found nothing.",
            "At the start, `found` is 1, so the first round runs. After a round without new facts, `found` is 0. Which comparison is `True` for 1, 2 or 3, and `False` for 0?",
            "`    while found ___:`",
        ],
        why="`while found > 0:` goes on as long as the last round added a fact. In the order of the lesson, the rounds add two facts, then one, then one, then none: after the fourth round, the loop stops.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bottleneck():
    mo.md(r"""
    ### Exercise 3. Why the boom ended

    Good advice, and still hard to keep going.
    """)
    return


@app.cell(hide_code=True)
def choice_bottleneck_cell():
    choice_bottleneck = L.choice(
        "bottleneck",
        question="By 1989, XCON had more than 10,000 rules, and MYCIN needed about 600 rules for one field of medicine. What made expert systems so hard to build and to keep up to date?",
        options={
            "right": "Every rule had to come out of an expert's head and be written down and tested by hand",
            "slow": "The computers of the 1980s were too slow to go through more than a few hundred rules",
            "learned": "The rules learned from too few examples, so they kept making the same mistakes again and again in every new case they met",
            "lisp": "Rules could only be written in Lisp, and few people knew Lisp",
        },
        correct="right",
        why={
            "right": "Experts often know what to do without being able to say why, and each of thousands of rules had to be found, written down and checked against the others. That is the knowledge acquisition bottleneck, and systems that learn from data later found a way around it.",
            "slow": "XCON went through its thousands of rules for every order, and had handled 80,000 orders by 1986. Where did each of those rules come from?",
            "learned": "Expert systems learned nothing from examples: people wrote every rule. What did that cost when a field needed thousands of rules?",
            "lisp": "Expert systems were written in Lisp and in other languages: XCON was written in a language called OPS5. What had to happen before a rule could be written at all?",
        },
    )
    choice_bottleneck
    return (choice_bottleneck,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en), rules worked in a world small enough for the rules to cover it; in this lesson, rules left the microworld and went to work in one narrow field, and became a business. With what you learned in [Repeating until something happens: while](/course/open/py-while?lang=en), you wrote the rounds of an inference engine. In the next lesson, *Neural networks come back: Hopfield, PDP and the prizes decades later*, AI takes the other road again: networks that learn from examples, instead of rules that people write down.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bottleneck, result_chain, result_fire):
    L.wrap_up(result_fire, result_chain, choice_bottleneck)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
