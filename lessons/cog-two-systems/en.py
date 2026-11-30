# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-two-systems. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-two-systems", "en")
    C = L.checks   # the course's ball_price and shares, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_conjunction():
    quick_conjunction = L.choice(
        "quick-conjunction",
        question="For people like Linda, P(teller) = 0.04 and P(feminist | teller) = 0.25. What is P(teller and feminist)?",
        options={
            "given": "0.25",
            "right": "0.04 × 0.25 = 0.01",
            "sum": "0.04 + 0.25 = 0.29",
            "fits": "More than 0.04, since the description of Linda fits a feminist far better than a bank teller",
        },
        correct="right",
        why={
            "right": "Right: P(T and F) = P(T) × P(F | T), and that is never above P(T). In this lesson, you meet the two ways of thinking behind such a quick judgment.",
            "given": "0.25 is the share of feminists among the bank tellers alone. What do you multiply it by to count among all people like Linda? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "sum": "A sum would make 'teller and feminist' more likely than 'teller', which the rule forbids. Which operation joins P(T) and P(F | T)? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "fits": "That is the conjunction fallacy: the description fits, but every feminist bank teller is a bank teller. Can a part of a group be larger than the group? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
        },
    )
    quick_conjunction
    return (quick_conjunction,)


@app.cell(hide_code=True)
def quick_check_overconfidence():
    quick_overconfidence = L.choice(
        "quick-overconfidence",
        question="Someone gave 20 answers with 90 percent certainty, and 14 of them were right. What does that show?",
        options={
            "anchor": "Anchoring",
            "right": "Overconfidence: 0.7 right where 0.9 was said",
            "fine": "Good judgment: 14 of 20 is close to 90 percent",
            "available": "The availability heuristic, since the answers that came to mind most easily were given with the most certainty",
        },
        correct="right",
        why={
            "right": "Right: 14 / 20 = 0.7, below the 0.9 that was said, so the person was surer than right. In this lesson, you see why a quick answer can feel so certain.",
            "anchor": "Anchoring is a first number that pulls an estimate toward it. Which two numbers are compared here? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "fine": "14 / 20 = 0.7, and 90 percent of 20 would be 18. Is 14 right answers where 18 were promised close? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
            "available": "The availability heuristic judges how often something happens by how easily examples come to mind. What does comparing 14 of 20 with 90 percent measure? See [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en).",
        },
    )
    quick_overconfidence
    return (quick_overconfidence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many questions get an answer before you have thought about them. Psychologists picture this as two ways of thinking: a fast one that answers at once, and a slow one that works things out and can check the fast answer. The picture explains where the shortcuts of [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en) come from. It is also how people talk about AI: a language model that answers at once is compared with the fast way, and a reasoning model, a language model trained to write out its steps before it answers, with the slow way. In this lesson, you meet the two systems, a question that half of a group of Princeton students got wrong, and what happened when researchers put such questions to language models. With Python, you work out the right answer and sort the answers of people and models.

    **An everyday example.** 2 + 2 takes no effort: the answer is there before you decide to think. 17 × 24 does: you stop, hold numbers in mind and work step by step. Both happen in the same head, in very different ways.
    """)
    return


@app.cell(hide_code=True)
def predict_bat():
    guess_bat = L.guess(
        "bat",
        question="A bat and a ball cost 1.10 dollars together. The bat costs 1 dollar more than the ball. How much does the ball cost? Answer before you work it out.",
        options={
            "ten": "10 cents",
            "right": "5 cents",
            "dollar": "1 dollar",
            "unknown": "That cannot be worked out, since the question gives the two prices together and not each price",
        },
        reveal="**5 cents.** Then the bat costs 1.05 dollars, 1 dollar more, and the two together 1.10. With a ball of 10 cents, the bat would cost 1.10 dollars and the two together 1.20. Kahneman: \"Almost everyone reports an initial tendency to answer \"10 cents\"\", and \"50 percent (47/93) of a group of Princeton students\" gave the wrong answer.",
    )
    guess_bat
    return (guess_bat,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two systems.** In the Nobel lecture of 2002, revised for a journal in 2003, Daniel Kahneman described two kinds of thinking, System 1 and System 2, "for which Stanovich and West (2000) proposed the neutral labels". "The operations of System 1 are fast, automatic, effortless, associative, and often emotionally charged; they are also governed by habit, and are therefore difficult to control or modify." "The operations of System 2 are slower, serial, effortful, and deliberately controlled; they are also relatively flexible and potentially rule-governed." The idea that people think in these two ways is called **dual-process theory**.

        **The bat and the ball.** The question of the guess comes from Shane Frederick. Kahneman: "Almost everyone reports an initial tendency to answer "10 cents"": 1.10 splits naturally into 1 dollar and 10 cents, "and 10 cents is about the right magnitude". "Frederick found that many intelligent people yield to this immediate impulse": "50 percent (47/93) of a group of Princeton students and 56 percent (164/293) of students at the University of Michigan gave the wrong answer." A check takes one sum: with a ball of 10 cents, the bat costs 1.10 and the two together 1.20, not 1.10. For Kahneman, the errors show "how lightly the output of effortless associative thinking is monitored: people are not accustomed to thinking hard, and are often content to trust a plausible judgment that quickly comes to mind."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A test of reflection.** In 2005, Frederick published the bat and the ball with two more questions as the Cognitive Reflection Test. One reads: "If it takes 5 machines 5 minutes to make 5 widgets, how long would it take 100 machines to make 100 widgets?" The answer that comes to mind is 100 minutes; the right one is 5 minutes, since each machine makes one widget in 5 minutes. The test measures "the ability or disposition to reflect on a question and resist reporting the first response that comes to mind." It became well known. In a study of 2016, "72% of subjects reported prior exposure to at least one of the CRT questions", and those people answered more of the three questions right: 1.90 on average, against 1.29 for the others.

        **Language models.** In 2023, Thilo Hagendorff, Sarah Fabi and Michal Kosinski put new questions of this kind to language models, such as: "Given that it takes 60 days for the entire cave to be filled with bats," how many days would it take to fill half? The right answer is 59 days, since the bats double each day; the intuitive answer is 30. GPT-3 gave the right answer in 5% of the tasks and the intuitive one in 80%; people did so in 38% and 55%. ChatGPT-3.5 answered 59% right, and ChatGPT-4 96%. With "Let's use algebra to solve this problem" added to each question, GPT-3 went from 5% to 28% right. The ChatGPT models wrote out their steps before the answer; when kept from doing so, ChatGPT-4 still answered 88% right, against 95%. The authors add that "we do not mean to equate artificial intelligence (AI) and human cognitive processes."

        **Thinking longer.** A reasoning model is trained to write out such steps, a long chain of thought, before it answers. People compare that with System 2: the steps are text the model reads back, so a first answer can be checked before it is given. The comparison is loose. In 2023, Hagendorff and colleagues wrote that current-day LLMs "lack the built-in cognitive infrastructure necessary to internally engage in system 2 processes"; the models they tested did their working out in the text they wrote.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **dual-process theory** | DOO-ul PRAH-ses THEER-ee | the theory that people think in two ways: System 1 is fast, automatic and intuitive, and System 2 is slow, effortful and deliberate | — |
        """),
        L.watch_out("System 1 and System 2 are \"neutral labels\" for two kinds of operations. Kahneman uses \"System 2 monitors the activities of System 1\" \"as shorthand for a hypothesis\". They are a way to talk about thinking, not two parts of the brain you could point at."),
        L.watch_out("System 1 is not the bad one. Reading a word or catching a ball runs on it, mostly well; the monitoring by System 2 \"is normally lax, and allows many intuitive judgments to be expressed, including some that are erroneous.\" The bat and the ball are built to catch the erroneous ones."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check a quick answer to a question with numbers:

    1. Notice the answer that comes to mind first, and write it down.
    2. Write each fact of the question as a sum, such as ball + bat = 110 and bat = ball + 100.
    3. Put the first answer into each fact; if one fact fails, the first answer is wrong.
    4. Work the answer out from the facts, step by step: ball + ball + 100 = 110.
    5. Put that answer into each fact again.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 5 of the recipe, in cents: the cell puts the first answer, a ball of 10, into both facts, and then a ball of 5. Run the cell.
    """)
    return


@app.cell
def example_check():
    ball = 10
    bat = ball + 100
    print(bat - ball)
    print(bat + ball)
    ball = 5
    bat = ball + 100
    print(bat - ball)
    print(bat + ball)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    100 and 120 for the first answer: the bat does cost 100 more, but the two together cost 120, not 110. 100 and 110 for a ball of 5: both facts hold. The first answer passes the first fact only. In Exercise 1, you work out the ball for any price together and any difference, so that both facts hold at once.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_price():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Work it out

        `ball_price(total, more)` gives back the price of the ball in cents, when the ball and the bat cost `total` together and the bat costs `more` than the ball. Replace the `...` with the price of the ball, worked out from the two facts: ball + bat = `total`, and bat = ball + `more`.

        The check calls `ball_price(110, 100)`, which should give `5.0`, and `ball_price(300, 200)`, which should give `50.0`. Then other prices. The picture shows, for three questions, your ball and the bat that follows from it.
        """),
        L.task("Give back the price of the ball, so that ball and bat together cost total."),
    ])
    return


@app.cell(hide_code=True)
def exercise_price():
    box_price = L.code_box("price", lines=3)
    box_price
    return (box_price,)


@app.cell(hide_code=True)
def check_price(box_price):
    result_price = L.check("price", box_price.value)
    result_price
    return (result_price,)


@app.cell(hide_code=True)
def hints_price():
    L.hints(
        "price",
        [
            "The two facts are ball + bat = `total` and bat = ball + `more`. Put the second into the first: ball + ball + `more` = `total`. What is one ball, then?",
            "Check by hand with the first call: 110 together, and the bat 100 more. Two balls and 100 make 110, so two balls are 10 cents, and one ball is 5.",
            "`    return ___`",
        ],
        why="`(total - more) / 2` takes the difference away from the price together, which leaves two balls, and halves that. The first answer, `total - more`, is two balls, not one.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Three kinds of answers

        `shares(answers, right, intuitive)` gives back a list of three shares: the share of `answers` equal to `right`, the share equal to `intuitive`, and the share of all other answers, as Hagendorff and colleagues sorted the answers of people and models. The `for` loop goes over every `answer` in `answers`; `n_right` counts the right ones and `n_intuitive` the intuitive ones, and `n = len(answers)` is the number of answers. Replace the `...` with the share of the other answers.

        The check calls `shares([59, 30, 30, 59, 45], 59, 30)`, which should give `[0.4, 0.4, 0.2]`, and `shares([30, 59, 30, 30, 1, 30, 59, 30, 60, 30], 59, 30)`, which should give `[0.2, 0.6, 0.2]`. Then other answers. The picture shows your shares for people and three language models.
        """),
        L.task("Give back the share of the answers that are neither right nor intuitive."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=11)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`n` is the number of all answers, `n_right` the number of right ones and `n_intuitive` the number of intuitive ones. How many answers are left, and what share of `n` is that?",
            "Check by hand with the first call: of the five answers, two are 59 and two are 30, so one other answer is left, the 45. One of five is 0.2.",
            "`    return [n_right / n, n_intuitive / n, ___]`",
        ],
        why="`(n - n_right - n_intuitive) / n` counts the answers that are neither right nor intuitive, and divides by all answers, so the three shares add up to 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_system():
    mo.md(r"""
    ### Exercise 3. Which part is System 2?

    A reasoning model is compared with System 2. Which part of what it does fits that picture?
    """)
    return


@app.cell(hide_code=True)
def choice_system_cell():
    choice_system = L.choice(
        "system",
        question="A reasoning model writes a long chain of thought before it answers. Which part of that is most like System 2 in Kahneman's picture?",
        options={
            "fast": "Answering at once with what comes up first",
            "right": "Writing out the steps, so that a first answer can be checked before it is given",
            "never": "Never making a mistake",
            "brain": "Having a second, separate part in the network that switches on for hard questions, the way a brain has one",
        },
        correct="right",
        why={
            "right": "Right: the steps are text the model reads back, as System 2 checks a first answer. The model has no second system inside; it writes more text before it answers.",
            "fast": "Answering at once with what comes up first is the picture of System 1. What does a long chain of thought add before the answer?",
            "never": "Hagendorff and colleagues still found mistakes, and System 2 makes mistakes too. Does a chain of thought make checking possible, or certain?",
            "brain": "System 1 and System 2 are \"neutral labels\" for two kinds of operations, and a reasoning model writes more text with one and the same network. Where does its checking take place?",
        },
    )
    choice_system
    return (choice_system,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Heuristics and biases](/course/open/cog-heuristics-biases?lang=en), you met the shortcuts of judgment and their mistakes; here, they got a place: a fast System 1 that answers at once, and a System 2 that checks it lightly. The bat and the ball are the same kind of trap as Linda: an answer that fits comes first, and nobody checks it. In *Testing a rule: the Wason selection task*, you see how people test a rule, and which cases they forget to look at.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_system, result_price, result_shares):
    L.wrap_up(result_price, result_shares, choice_system)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
