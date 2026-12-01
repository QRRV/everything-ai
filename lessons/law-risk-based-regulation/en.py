# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-risk-based-regulation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-risk-based-regulation", "en")
    C = L.checks   # expected_harm, risk_class and liability_cost, the uses, limits and companies, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en) and [Expected value and variance](/course/open/prob-expectation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_soft():
    quick_soft = L.choice(
        "quick-soft",
        question="The General-Purpose AI Code of Practice was written by independent experts with input from the field, and a company that follows it can show that it meets the AI Act. Which form of regulation is that?",
        options={
            "self": "Self-regulation by the AI companies",
            "right": "Co-regulation, with goals set by the law",
            "hard": "Hard law, written and enforced by the state alone, with a fine for every company that does not sign it",
            "court": "A court ruling",
        },
        correct="right",
        why={
            "right": "Right: the AI Act sets the goals, and the code says how to meet them. Does such a code act before a system reaches people, or after a harm?",
            "self": "Self-regulation is when a sector sets its own rules without a law requiring them, and this code is tied to the AI Act. Which form joins a law and the field? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
            "hard": "Signing the code is a choice, and the experts who wrote it are not the state. Which form leaves the details to the field? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
            "court": "No court wrote the code: experts did, with input from the field. Which form joins a law and the field? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
        },
    )
    quick_soft
    return (quick_soft,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="A bet pays 10 euros with probability 0.5, and nothing otherwise. What does it give on average?",
        options={
            "right": "5 euros, half of the 10",
            "ten": "10 euros",
            "half": "0.5 euros",
            "luck": "Nothing can be said about it, since each time it depends on luck alone",
        },
        correct="right",
        why={
            "right": "Right: 10 × 0.5 + 0 × 0.5 = 5, each value times its probability, added up. What happens to the average when the bet pays 10 only once in a hundred?",
            "ten": "10 euros is what the bet pays when it wins, and it wins half of the time. What does it give on average? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "half": "0.5 is the probability, not the amount. What is each value times its probability, added up? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "luck": "One bet depends on luck, but its average over many tries does not. What is each value times its probability, added up? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A rule for AI can try to stop a harm before it happens, or make someone pay after it has happened. Which of the two a law picks, and for which uses, decides what a maker must do before a system reaches people, and what happens when something goes wrong. Strict checks on every system would bury harmless ones, such as a spam filter, in paperwork; no checks at all would leave harmful ones to the courts, after the damage is done. This lesson shows how a law can weigh the two: by the risk of each use.

    **An everyday example.** You need a driving license before you may drive a car: a test before the harm, since a car can kill. A bicycle needs no license; if you damage a parked car with it, you pay for the damage afterward. The bigger the harm a vehicle can do, the more the rules ask before you start.
    """)
    return


@app.cell(hide_code=True)
def predict_matrix():
    guess_matrix = L.guess(
        "matrix",
        question="A risk matrix is a table that sorts hazards into a few boxes, such as low, medium and high, by rough classes of their probability and their severity. Louis Anthony Cox (2008) compared such tables with the exact numbers. For two hazards picked at random, how often could a typical matrix tell correctly, and without doubt, which of the two is the larger risk? Answer before you read on.",
        options={
            "most": "Almost always",
            "half": "About half of the time",
            "right": "Less than 10% of the time",
            "never": "Never, since a matrix shows boxes and words, and no numbers at all",
        },
        reveal="**Less than 10% of the time.** Cox writes: \"Typical risk matrices can correctly and unambiguously compare only a small fraction (e.g., less than 10%) of randomly selected pairs of hazards.\" A matrix puts very different risks in the same box, and where the borders between the boxes lie is a choice: \"different users may obtain opposite ratings of the same quantitative risks.\" In Exercise 2, you see the same with limits: move them, and uses change class while nothing about the uses changes.",
    )
    guess_matrix
    return (guess_matrix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Risk.** **Risk** is the chance that something causes harm, combined with how bad that harm would be; the AI Act defines risk the same way. Article 3(2) of the Act: "'risk' means the combination of the probability of an occurrence of harm and the severity of that harm". The Act does not say how to combine the two. One way is the one from [Expected value and variance](/course/open/prob-expectation?lang=en): multiply the severity of each harm by its probability, and add the products up. The result is the expected harm, the harm that a use does on average each time it runs. In this lesson, the probability is the chance of a harm each time a system is used, and the severity runs from 1, a small nuisance, to 100, the worst harm. A rare harm that is very bad can weigh as much as a common one that is small: 0.01 × 100 = 1, and 0.5 × 2 = 1 too. In Exercise 1, `expected_harm(harms)` adds up probability times severity over the harms of one use.
        """),
        mo.md(r"""
        **Regulating by risk.** A **risk-based approach** is regulating AI according to how much harm a use can cause; strict rules for high-risk uses, light or no rules for low-risk ones, instead of the same rules for all AI. Recital 26 of the AI Act: "In order to introduce a proportionate and effective set of binding rules for AI systems, a clearly defined risk-based approach should be followed." In the course's words, the rest of the recital says that the kind and content of the rules follow how intense and how wide the risks are: a ban for some practices, requirements for high-risk uses, and duties of transparency for others. The Act does not compute a number for each system: it lists kinds of use, such as hiring and credit, and a maker looks the use up. The score in this lesson only shows the idea behind those lists. Whoever draws up a list or sets the limits makes a choice, and another choice moves uses to another class without anything about the uses changing. Cox found the same for risk matrices: they "can assign identical ratings to quantitatively very different risks". In Exercise 2, `risk_class(score, limits)` puts a score in its class, with two sets of limits. The course chose its numbers and limits so that the spam filter, the customer chatbot, CV screening, credit scoring and social scoring land on the levels that the AI Act gives such uses.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Before or after the harm.** Rules can act at two moments. **Ex ante regulation** is rules that act before harm happens, such as checks and approval before a product may reach the market; the AI Act's requirements for high-risk uses work this way. **Ex post regulation** is rules that act after harm has happened, such as liability for the damage and fines; they deter only when those who cause harm expect to pay for it. Liability is the legal duty to pay for damage you caused. Steven Shavell (1984) asked when each works better, and named "Four general determinants of the relative social desirability of liability and regulation": "differences in knowledge about risky activities as between a social authority and private parties", "the possibility that parties would not be able to pay fully for harm done", "the chance that they would not face suit for harm done", and "administrative costs". A company that cannot pay the full damage, or that is seldom taken to court, expects to pay less than the harm it causes, and liability alone then deters too little. Shavell found the choices made in practice broadly sensible: liability for the usual risks of accidents, rules in advance for activities with large risks to health or the environment.

        The EU uses both for AI. The AI Act acts before the market for high-risk uses, and after the fact with fines: breaking a ban can cost a company up to 35 million euros or 7% of its turnover in a year, whichever is higher. And the EU's new directive on liability for defective products (2024/2853) holds for products placed on the market from 9 December 2026: a producer then answers for the damage that a defective product causes without anyone having to prove fault, and a product includes "digital manufacturing files and software". In Exercise 3, `liability_cost(probability, damage, chance_sued, assets)` gives what a company expects to pay when only liability acts; `min` gives the smaller of two numbers, and `max` the larger.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **risk** | RISK | the chance that something causes harm, combined with how bad that harm would be; the AI Act defines risk the same way | `expected_harm(harms)` |
        | **risk-based approach** | RISK-bayst uh-PROHCH | regulating AI according to how much harm a use can cause; strict rules for high-risk uses, light or no rules for low-risk ones, instead of the same rules for all AI | `risk_class(score, limits)` |
        | **ex ante regulation** | eks AN-tee reg-yuh-LAY-shun | rules that act before harm happens, such as checks and approval before a product may reach the market; the AI Act's requirements for high-risk uses work this way | `"high"` |
        | **ex post regulation** | eks POHST reg-yuh-LAY-shun | rules that act after harm has happened, such as liability for the damage and fines; they deter only when those who cause harm expect to pay for it | `liability_cost(probability, damage, chance_sued, assets)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 1 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. Laws like these change, so check the text that applies on the day you need it. The eight uses, their harms, the two sets of limits and the three companies are made up by the course, and the AI Act does not compute a score: it lists kinds of use."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To weigh the rules for a use of AI:

    1. List the harms that the use can do, each with its probability and its severity.
    2. Multiply each probability by its severity, and add the products up: that is the expected harm.
    3. Find the highest class whose lowest score the expected harm reaches, and ask who set the limits, and why there.
    4. Ask whether liability alone would make the maker pay: can the maker pay the full damage, and will the people harmed go to court? If not, rules before the market do what liability cannot.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.LIMITS` is the course's list of limits: each class with the lowest expected harm that puts a use in it, from low to high. `C.USES` is a dict with the harms of eight uses, and each harm is a pair `(probability, severity)`. Run the cell.
    """)
    return


@app.cell
def example_rules():
    for name, lowest in C.LIMITS:
        print(name, lowest)
    print(C.USES["customer chatbot"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The customer chatbot has two harms: one with probability 0.05 and severity 3, and a rarer, worse one with probability 0.01 and severity 10. Its expected harm is 0.05 × 3 + 0.01 × 10 = 0.15 + 0.1 = 0.25. That reaches 0.2, the lowest score of limited, but not 1, the lowest score of high, so the chatbot is limited. In Exercise 1, you compute the expected harm of each use, in Exercise 2, you put each use in its class, and in Exercise 3, you see what liability alone makes a company pay.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_harm():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The expected harm

        `expected_harm(harms)` gives the expected harm of one use. `harms` is a list of pairs, one for each harm that the use can do: `(probability, severity)`, such as `(0.05, 3)`. The loop goes through the pairs with `for probability, severity in harms:`, so `probability` and `severity` are the two numbers of one harm. `total` starts at 0 and grows with each harm. Replace the `...` with what one harm adds to `total`.

        The check calls `expected_harm([(0.5, 10)])`, which should give `5`. Then `expected_harm([])`, which should give `0`, and `expected_harm([(0.25, 8)])`, which should give `2`. Then more cases, with the eight uses of the picture and uses with two harms among them.
        """),
        L.task("Let each harm add its probability times its severity."),
    ])
    return


@app.cell(hide_code=True)
def exercise_harm():
    box_harm = L.code_box("expected_harm", lines=6)
    box_harm
    return (box_harm,)


@app.cell(hide_code=True)
def check_harm(box_harm):
    result_harm = L.check("expected_harm", box_harm.value)
    result_harm
    return (result_harm,)


@app.cell(hide_code=True)
def hints_harm():
    L.hints(
        "expected_harm",
        [
            "`probability` and `severity` are the two numbers of one harm, and `total` adds up what each harm brings. How does an expected value weigh a value by its probability?",
            "Check by hand with `expected_harm([(0.5, 2), (0.25, 4)])`: 0.5 × 2 = 1 and 0.25 × 4 = 1, together 2. So the check expects `2`.",
            "`        total = total + ___ * ___`",
        ],
        why="`probability * severity` weighs each harm by its chance, as an expected value does, and `total = total + ...` keeps the harms that came before. In the cases that the check shows first, each use has one harm, so a function that keeps only the last harm only shows up as wrong in the other cases, such as the customer chatbot with its two harms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_class():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The class of a score

        `risk_class(score, limits)` gives the class of a score. `limits` is a list like `C.LIMITS`: pairs `[name, lowest]`, from the lowest class to the highest, where `lowest` is the lowest score that puts a use in the class `name`. `found` starts as the name of the first class, `limits[0][0]`. The loop goes through the classes with `for name, lowest in limits:`, and when the condition holds, `found = name` keeps that class. Since the classes go from low to high, the last class kept is the highest that the score reaches. Replace the `...` with a condition: the score reaches the lowest score of the class.

        The check calls `risk_class(0.02, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])`, which should give `"minimal"`. Then `risk_class(3.2, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])`, which should give `"high"`, and `risk_class(30, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])`, which should give `"unacceptable"`. Then more cases, with the eight uses under both sets of limits and scores exactly on a limit among them.
        """),
        L.task("Keep each class whose lowest score the score reaches."),
    ])
    return


@app.cell(hide_code=True)
def exercise_class():
    box_class = L.code_box("risk_class", lines=7)
    box_class
    return (box_class,)


@app.cell(hide_code=True)
def check_class(box_class):
    result_class = L.check("risk_class", box_class.value)
    result_class
    return (result_class,)


@app.cell(hide_code=True)
def hints_class():
    L.hints(
        "risk_class",
        [
            "`score` is the expected harm of a use, and `lowest` the lowest score of the class `name`. A class counts when the score is at least its lowest score: which of the two goes on the left?",
            "Check by hand with `risk_class(1, [[\"minimal\", 0], [\"limited\", 0.2], [\"high\", 1], [\"unacceptable\", 20]])`: a score of exactly 1 reaches the lowest score of high. So the check expects `\"high\"`.",
            "`        if ___ >= ___:`",
        ],
        why="`score >= lowest` keeps a class as soon as the score reaches its lowest score, a score exactly on the limit too. In the cases that the check shows first, no score is exactly on a limit, so `score > lowest` only shows up as wrong in the other cases, such as a score of exactly 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. What liability makes a company pay

        `liability_cost(probability, damage, chance_sued, assets)` gives what a company expects to pay for one use of its system when only liability acts. `probability` is the chance of the harm, `damage` the harm in euros, `chance_sued` the chance that the company is taken to court for it, and `assets` what the company owns. A court can make a company pay the damage, and a company cannot pay more than it owns. `paid` is what the company pays when it is sued, and the `return` line multiplies it by the two chances. Replace the `...` with what the company pays: the damage, but never more than it owns.

        The check calls `liability_cost(0.5, 100, 1, 1000)`, which should give `50`. Then `liability_cost(0.5, 100, 0.5, 1000)`, which should give `25`, and `liability_cost(0.25, 400, 0.5, 1000)`, which should give `50`. Then more cases, with the three companies of the picture and companies that own less than the damage among them.
        """),
        L.task("Let a company pay the damage, but never more than it owns."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("liability_cost", lines=4)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("liability_cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "liability_cost",
        [
            "`paid` is what the company pays when it is sued. `damage` is the harm in euros, and `assets` what the company owns: a court can make it pay the damage, but not more than it owns. Which of `min` and `max` keeps the smaller of two numbers?",
            "Check by hand with `liability_cost(0.5, 100, 1, 40)`: the damage is 100 euros, but the company owns 40, so it pays 40, and 0.5 × 1 × 40 = 20. So the check expects `20`.",
            "`    paid = ___(damage, assets)`",
        ],
        why="`min(damage, assets)` is the damage, unless the company owns less: then all it owns. In the cases that the check shows first, every company owns more than the damage, so `paid = damage` only shows up as wrong in the other cases, such as the small start-up.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_regime():
    mo.md(r"""
    ### Exercise 4. Before or after?

    Use the four determinants of Shavell.
    """)
    return


@app.cell(hide_code=True)
def choice_regime_cell():
    choice_regime = L.choice(
        "regime",
        question="A made-up payment app is used a million times a day. Each time, with probability 0.01, it charges the user 2 euros too much. Few users would go to court over 2 euros. Which rule fits best?",
        options={
            "liability": "Liability alone, so that each user can sue",
            "right": "Checks on the app before it reaches the market",
            "insurance": "Ask users to insure themselves",
            "nothing": "No rules at all, since a loss of 2 euros is too small for any law to care about",
        },
        correct="right",
        why={
            "right": "Right: the harm adds up to 20,000 euros a day, yet each user loses too little to go to court, the \"chance that they would not face suit for harm done\" that Shavell names. What should a check before the market look at?",
            "liability": "Liability only deters when the company expects to pay. How many users go to court over 2 euros, and what does the company then expect to pay?",
            "insurance": "Insurance pays the users back, but the company still causes the harm and pays nothing for it. Which rule makes the company change the app?",
            "nothing": "Each loss is small, but there are 10,000 of them a day, 20,000 euros together. Who pays for that harm now?",
        },
    )
    choice_regime
    return (choice_regime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en), you placed a rule by whether it binds and who writes it; here you saw when it acts, before or after the harm, and how strict it should be for each use. In [Expected value and variance](/course/open/prob-expectation?lang=en), you weighed values by their probability; here the values were harms. By your `expected_harm`, the eight uses run from 0.001 for the game opponent to 30 for social scoring, a factor of 30,000. By your `risk_class`, 3 uses are minimal, 1 is limited, 3 are high and 1 is unacceptable, and with the lower limits 3 of the 8 move up a class. By your `liability_cost`, the large company expects to pay 90% of the harm it causes, the small start-up 9%, and a harm spread thin costs its maker 1%. In *CE marking: how EU product law works*, you see how the AI Act's checks before the market work in practice.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_regime, result_class, result_cost, result_harm):
    L.wrap_up(result_harm, result_class, result_cost, choice_regime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
