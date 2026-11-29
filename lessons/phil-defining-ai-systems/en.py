# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-defining-ai-systems. Route: course/route/lessen/mens.yaml. Checks, the table of systems, the log of mornings and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-defining-ai-systems", "en")
    C = L.checks   # the lesson's table of systems, the log of mornings and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en), and one about [Functions](/course/open/py-functions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tribes():
    quick_tribes = L.choice(
        "quick-tribes",
        question="A program for tax returns follows if-then rules that tax experts wrote down. Which of the three tribes does it belong to?",
        options={
            "statistics": "Statistical AI, since tax returns are full of numbers",
            "right": "Symbolic AI, since its knowledge is rules that people can read",
            "networks": "Connectionism, since its rules are linked to each other",
            "none": "None of the three: rules that people wrote down do not belong to AI at all",
        },
        correct="right",
        why={
            "right": "Rules and facts that people can read are the bet of symbolic AI. Whether the law also counts such a program as an AI system is another question: the question of this lesson.",
            "statistics": "Numbers in the data do not make a tribe; what matters is where the knowledge comes from, and here it comes from rules that experts wrote. Which tribe works with such rules? See [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en).",
            "networks": "Connectionism learns weights from examples, and nobody writes its knowledge down as rules. Which tribe works with rules that people can read? See [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en).",
            "none": "In the history of AI, rules that people wrote down are the heart of one of the three tribes. Which one? See [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en).",
        },
    )
    quick_tribes
    return (quick_tribes,)


@app.cell(hide_code=True)
def quick_check_function():
    quick_function = L.choice(
        "quick-function",
        question="The function `cold(temp)` has one line in its body: `return temp < 19`. What does `cold(21)` give?",
        options={
            "true": "`True`, since the function runs without an error",
            "number": "`21`, the number it got",
            "right": "`False`, since 21 is not below 19",
            "nothing": "Nothing, since the function has no `print`, so nothing at all comes back",
        },
        correct="right",
        why={
            "right": "`temp < 19` is a comparison, which gives `True` or `False`, and `return` hands it back. In this lesson, the rule of a thermostat is such a comparison.",
            "true": "Running without an error says nothing about the value that comes back. Is 21 below 19? See [Functions](/course/open/py-functions?lang=en).",
            "number": "The function gives back what comes after `return`: not `temp` itself, but `temp < 19`. What is that for 21? See [Functions](/course/open/py-functions?lang=en).",
            "nothing": "`return` hands a value back, also without `print`. What is `21 < 19`? See [Functions](/course/open/py-functions?lang=en).",
        },
    )
    quick_function
    return (quick_function,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Washing machines, toothbrushes and photo apps are sold as "AI-powered". For a law, such a word is not enough. The EU's AI Act gives duties to whoever builds or uses an AI system, so its definition decides who has those duties and who does not. In this lesson, you read the definition the way a lawyer or an engineer does, part by part, and you turn it into a function.

    **An everyday example.** Two thermostats switch the heating on below 19 °C. For one of them, a person typed in the 19; the other found the 19 in a log of past days. They do exactly the same, and yet, under the definition, only the second one could be an AI system.
    """)
    return


@app.cell(hide_code=True)
def predict_thermostat():
    guess_thermostat = L.guess(
        "thermostat",
        question="A thermostat switches the heating on when the room is below 19 °C; a person set the 19. Under the definition in the EU's AI Act, is this thermostat an AI system?",
        options={
            "sensor": "Yes, since it measures the room and acts by itself",
            "right": "No, since it follows a rule that a person set",
            "online": "Only when it is connected to the internet",
            "every": "Yes, since every machine that makes a decision counts as AI",
        },
        reveal="**No, since it follows a rule that a person set.** The AI Act leaves out systems that follow rules defined solely by people. The thermostat compares the temperature with a number that a person chose: it infers nothing. In this lesson, you see why that one word, infers, decides so much.",
    )
    guess_thermostat
    return (guess_thermostat,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The OECD's definition.** In 2019, the OECD, an organization in which the governments of many countries work together to make better policy, adopted principles for AI with a definition of an AI system. In 2023, it updated the wording. It added that a system infers, from the input it receives, how to generate outputs; it added content to the outputs, for generative AI; it wrote physical instead of real; it allowed objectives to be explicit or implicit; and it added that systems vary in how much they adapt after deployment.

        **The AI Act's definition.** The EU's AI Act, Regulation (EU) 2024/1689, has been in force since 1 August 2024. Its definition, in Article 3(1), follows the OECD's updated wording almost word for word:

        > "‘AI system’ means a machine-based system that is designed to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments;"

        **Part by part.** A definition like this is a list of conditions. Some must hold; one only may:

        | Part | What it asks |
        |---|---|
        | machine-based | a machine, not a person |
        | varying levels of autonomy | it works with some independence from people; a small amount is enough |
        | may exhibit adaptiveness | it may go on learning while in use, but it does not have to |
        | explicit or implicit objectives | it works toward a goal, written down or not |
        | infers how to generate outputs | it works out from its input how to produce its output, instead of only following steps a person wrote |
        | outputs that can influence environments | predictions, content, recommendations or decisions that reach the physical or the virtual world |

        The course made up six systems to try the definition on. Every machine among them works with some autonomy and has outputs that reach the world, so three parts tell them apart:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Where the line runs.** Recital 12 of the AI Act explains the definition. It should not cover "systems that are based on the rules defined solely by natural persons to automatically execute operations", and "A key characteristic of AI systems is their capability to infer." The recital names two kinds of technique that infer: machine learning, which learns from data how to reach an objective, and logic- and knowledge-based approaches, which infer from encoded knowledge. So the line of the law runs right through the tribes of [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en): a thermostat with a rule a person set falls outside, while an expert system that reasons from rules and facts can count.

        **The gray zone.** In February 2025, the European Commission published guidelines on the definition. They name groups of systems that may fall outside although some of them infer a little, because they can analyze patterns and adjust their output only to a limited degree: basic data processing, such as adding up a column of numbers; classical heuristics; mathematical optimization; and simple prediction systems. Where the line lies for one particular product is, in the end, for the courts to decide. This lesson is not legal advice.

        **Standards.** Next to laws, there are standards: agreements that engineers and companies can follow, and that a law can point to. The international standard ISO/IEC 22989 (2022) fixes the basic concepts and words of AI, such as the stages in the life of an AI system and the roles of the parties involved, so that a provider and a customer mean the same thing by the same word. A standard is an agreement; a law is binding.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI system** | A-I SIS-tum | a machine-based system that, with some degree of autonomy, works out from the input it receives how to produce outputs such as predictions, content, recommendations or decisions; in short, the definition of the OECD and the AI Act | `C.counts(C.SYSTEMS["spam_filter"])` |
        """),
        L.watch_out("In machine learning, inference often means running a trained model on new input. The infers of the definition is wider: working out how to produce an output, by learning from data or by reasoning from encoded knowledge."),
        L.watch_out("The six systems and the 12 mornings of this lesson are made up by the course, as simple cases. Whether a real product counts depends on how it works inside, on the guidelines and, in the end, on the courts."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Check a system against a definition:

    1. Split the definition into parts.
    2. Mark which parts must hold and which only may: a may is not a must.
    3. For each system, check every part that must hold, and join them with `and`.
    4. Look at how the system gets its output: from steps a person wrote, or worked out from its input?
    5. Where a part is unclear, such as how much inferring is enough, say so: that is the gray zone.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SYSTEMS` is a dictionary with a key for each of the six systems, such as `"spam_filter"`. The value is another dictionary with three parts of the definition, each `True` or `False`: `"machine"`, `"infers"` and `"adapts"`. The cell shows each system with its parts. Run the cell.
    """)
    return


@app.cell
def example_systems():
    for _name in C.SYSTEMS:
        print(_name, C.SYSTEMS[_name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The thermostat and the spreadsheet only follow steps that a person wrote. The spam filter learned from labeled mail which mail is spam, and the chatbot generates text; once in use, neither of them changes. The music app keeps learning from the songs you skip. The radiologist infers too, but is a person. In Exercise 1, you turn the definition into a function; in Exercise 2, you build a thermostat that infers.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_counts():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The definition as a function

        `counts(system)` gets a dictionary `system` with the three parts `"machine"`, `"infers"` and `"adapts"`, each `True` or `False`. Replace the `...` so that the function gives `True` when the system is an AI system under the definition, and `False` otherwise.

        The check calls `counts({"machine": True, "infers": True, "adapts": False})`, a spam filter that does not change once in use, which should give `True`, and `counts({"machine": False, "infers": True, "adapts": True})`, a radiologist, which should give `False`. Then the other systems. The picture puts your function on the six systems of the table.
        """),
        L.task("Write the definition as a condition."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counts():
    box_counts = L.code_box("counts", lines=3)
    box_counts
    return (box_counts,)


@app.cell(hide_code=True)
def check_counts(box_counts):
    result_counts = L.check("counts", box_counts.value)
    result_counts
    return (result_counts,)


@app.cell(hide_code=True)
def hints_counts():
    L.hints(
        "counts",
        [
            '`system["machine"]` is `True` for a machine, and `system["infers"]` is `True` for a system that works out from its input how to produce its output. `and` joins two conditions and gives `True` only when both are `True`; `return` hands the result back.',
            'The definition says a system *may* adapt after it is put into use. A may is not a must: does `system["adapts"]` belong in your condition?',
            "`    return ___`",
        ],
        why='`system["machine"] and system["infers"]` is `True` only for a machine that infers. The spam filter and the chatbot count without adapting, since adapting is only a may; the radiologist infers but is a person, and the thermostat and the spreadsheet are machines that infer nothing.',
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A thermostat that infers

        One thermostat switches the heating on below 19 °C because a person set the 19. A second thermostat finds its own threshold in a log of 12 mornings: `temps` has the temperature of each morning, and `ons` has `True` when a person switched the heating on by hand that day, and `False` when it stayed off. For each threshold from 13 to 24 °C, the thermostat counts on how many days the rule "on below the threshold" does what the person did, and it keeps the threshold with the most days.

        `agree(temps, ons, threshold)` does the counting. `right` counts the days, `for i in range(len(temps))` goes through the days, and `on` is what the rule would do on day `i`. Replace the `...` with the condition for a day on which the rule agrees with the log.

        The check calls `agree([16, 18, 20], [True, True, False], 19)`, which should give `3`, and the same days with the threshold `17`, which should give `2`. Then longer logs. The picture lets the thermostat try every threshold on the log of 12 mornings, with your function.
        """),
        L.task("Count the days on which the rule agrees with the log."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=8)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`on` is `True` when `temps[i]` is below `threshold`: then the rule would switch the heating on, on day `i`. `ons[i]` is what the person did that day. The rule agrees with the log when the two are the same: compare them with `==` after `if`.",
            "Work out one day: 18 °C, with the heating switched on by hand, and the threshold 17. `on` is `18 < 17`, which is `False`, and `ons[i]` is `True`: the rule and the person differ, so this day does not count.",
            "`        if ___:`",
        ],
        why="`on == ons[i]` is `True` on the days on which the rule does what the person did. On the log of 12 mornings, the threshold 19 agrees on 11 days, more than any other threshold: the thermostat infers the 19 that the other thermostat got from a person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loan():
    mo.md(r"""
    ### Exercise 3. Does it count?

    Your two thermostats switch at the same 19 °C, yet only the second one worked the 19 out from data. The definition looks at how a system gets its output, not only at the output itself. Whether a learner as small as this thermostat already counts is the gray zone: the guidelines put simple prediction systems outside. Now a case that is clearer.
    """)
    return


@app.cell(hide_code=True)
def choice_loan_cell():
    choice_loan = L.choice(
        "loan",
        question="A bank uses a program that learned from 10,000 past loans which applicants paid back their loan. Since the bank put it into use, the program has not changed, and a clerk reads its advice and decides. Does the program count as an AI system under the AI Act's definition?",
        options={
            "right": "Yes: it infers its advice from the input, and adapting is not required",
            "adapts": "No: it stopped learning when it was put into use, so it does not adapt",
            "person": "No: a clerk makes the decision, so the program has no autonomy at all",
            "network": "Only if it is a neural network, since other methods do not infer anything at all",
        },
        correct="right",
        why={
            "right": "The program works out its advice from the data of each applicant, after learning from past loans: it infers. That it no longer changes does not matter, since the definition says may adapt.",
            "adapts": "The definition says that a system may adapt after it is put into use: a may, not a must. Which part does the program have?",
            "person": "Varying levels of autonomy include small ones: the program works out its advice by itself, even if a person decides. Which part of the definition does the program clearly have?",
            "network": "Recital 12 names machine learning in general, and logic- and knowledge-based approaches too, not only neural networks. Does the program infer?",
        },
    )
    choice_loan
    return (choice_loan,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Three tribes: symbols, statistics and networks](/course/open/phil-tribes?lang=en), knowledge came from rules, counts or weights. Here, you saw that the law draws its line at the word infers, a line that runs right through the tribe of symbols; with what you learned in [Functions](/course/open/py-functions?lang=en), you turned the definition into `counts`. In *Can machines think? Turing's imitation game*, you meet an older way to decide what counts as thinking: not a definition, but a test.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_loan, result_agree, result_counts):
    L.wrap_up(result_counts, result_agree, choice_loan)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
