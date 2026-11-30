# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-prospect-theory. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-prospect-theory", "en")
    C = L.checks   # the course's value and present, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Expected value and variance](/course/open/prob-expectation?lang=en) and [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expectation():
    quick_expectation = L.choice(
        "quick-expectation",
        question="A bet pays 100 with probability 0.5 and takes 100 away with probability 0.5. What is its expected value?",
        options={
            "fifty": "50",
            "right": "0: the gain and the loss cancel out",
            "hundred": "100",
            "rounds": "It depends on how many times the bet is played, since an expected value only exists for many rounds",
        },
        correct="right",
        why={
            "right": "Right: 0.5 × 100 + 0.5 × (−100) = 0. In this lesson, you see that most people still turn this bet down.",
            "fifty": "50 is half of the gain alone. What does the loss add, with its probability of 0.5? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "hundred": "100 is what the bet pays when it goes well. What does the expected value do with the outcome when it goes badly? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "rounds": "The expected value belongs to one bet: each outcome times its probability, added up. What does that give here? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_expectation
    return (quick_expectation,)


@app.cell(hide_code=True)
def quick_check_power():
    quick_power = L.choice(
        "quick-power",
        question="What does `100 ** 0.5` give in Python?",
        options={
            "fifty": "`50.0`",
            "hundred": "`100.0`",
            "right": "`10.0`, the square root of 100",
            "error": "An error, since Python only takes powers with a whole number as the exponent",
        },
        correct="right",
        why={
            "right": "Right: a power of 0.5 is the square root. In this lesson, a power of 0.88 makes each extra bit of a gain count a little less.",
            "fifty": "That is 100 times 0.5. What does `**` do with its exponent? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "hundred": "A power of 1 leaves 100 as it is, and 0.5 is less than 1. Which number times itself gives 100? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "error": "An exponent may be any number, 0.5 as well. Which number times itself gives 100? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_power
    return (quick_power,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many choices weigh a chance of more against a chance of less: insurance, a job offer, an investment, a treatment with side effects. The expected value says how a fully rational chooser would weigh them, and people often choose otherwise, in ways that can be measured and predicted. A system that predicts or advises on human choices needs such a description, and language models, trained on text that people wrote, show some of the same patterns. In this lesson, you meet prospect theory, the extra weight of losses and the steep discount of rewards that come later. With Python, you write the value function of prospect theory, and the hyperbolic discount that makes choices turn around.

    **An everyday example.** Losing a 20-euro note on the street feels worse than finding one feels good, even though the amount is the same.
    """)
    return


@app.cell(hide_code=True)
def predict_bet():
    guess_bet = L.guess(
        "bet",
        question="A coin is tossed. Tails: you lose 100. Heads: you win an amount that is set in advance. How much must heads pay before most people accept this bet? Answer before you think it through.",
        options={
            "little": "A little more than 100",
            "right": "About 200",
            "thousand": "About 1,000",
            "any": "Anything above 100, since the bet then has a positive expected value and people take such bets",
        },
        reveal="**About 200.** Amos Tversky and Daniel Kahneman found that \"for even chances to win and lose, a prospect will only be acceptable if the gain is at least twice as large as the loss.\" Above 100, the expected value is positive, yet most people still say no.",
    )
    guess_bet
    return (guess_bet,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Gains and losses.** In 1979, the psychologists Daniel Kahneman and Amos Tversky described how people choose between risky options, or prospects. Their starting point: "An essential feature of the present theory is that the carriers of value are changes in wealth or welfare, rather than final states." People judge an outcome as a gain or a loss from a reference point, usually what they have now. Two of their questions show it. In problem 11, 70 people who had been given 1,000 chose between a 50% chance of another 1,000 and a sure 500: 84% took the sure 500. In problem 12, 68 people who had been given 2,000 chose between a 50% chance of losing 1,000 and a sure loss of 500: 69% took the gamble. Both questions end in the same final amounts, 1,500 for sure or 1,000 and 2,000 with even chances, yet most people choose the other way round.

        **Losses loom larger.** Kahneman and Tversky wrote: "A salient characteristic of attitudes to changes in welfare is that losses loom larger than gains." And: "Indeed, most people find symmetric bets of the form (x,.50; -x,.50) distinctly unattractive." In 1992, Tversky and Kahneman measured it with 25 graduate students: "The median exponent of the value function was 0.88 for both gains and losses, in accord with diminishing sensitivity." And: "The median λ was 2.25, indicating pronounced loss aversion." So a gain x is worth `x ** 0.88`, and a loss counts 2.25 times as heavily; that extra weight of losses is called **loss aversion**. A gain of 100 is then worth about 57.54 and a loss of 100 about −129.47, so an even bet of winning or losing 100, with an expected value of 0, is worth about −35.96. The whole description is **prospect theory**. In the words of the paper of 1979: "The value function is normally concave for gains, commonly convex for losses, and is generally steeper for losses than for gains."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Certainty.** In problem 1, 72 people chose between a sure 2,400 and a gamble with 2,500 at 33%, 2,400 at 66% and nothing at 1%: 82% took the sure 2,400. In problem 2, the choice was 2,500 at 33% against 2,400 at 34%: 83% took the 2,500. Problem 2 is problem 1 with a 66% chance of 2,400 taken out of both options, so expected utility, the theory of how a fully rational person chooses, says the choice should stay the same. The example "was introduced by the French economist Maurice Allais in 1953", and Kahneman and Tversky explain it with the certainty effect: "people overweight outcomes that are considered certain, relative to outcomes which are merely probable".

        **Unknown odds.** In 1961, Daniel Ellsberg described bets on an urn with 90 balls: 30 are red, and the other 60 are yellow or a third color, in a mix nobody knows. Many people would rather bet on red, with its known chance of 1 in 3, than on yellow, whose chance could be anything from 0 to 2 in 3. Ellsberg wrote that such behavior "seems to occur in situations that can be described as highly ambiguous."

        **What you own.** Owning something moves the reference point too. In experiment 6 of Daniel Kahneman, Jack Knetsch and Richard Thaler (1990), with 77 students, some were given a mug and said for how much they would sell it, choosers said when they would rather have money than the mug, and buyers said what they would pay for it. The median values were 7.12 dollars for sellers, 3.12 for choosers and 2.87 for buyers. "Thaler (1980) labeled the increased value of a good to an individual when the good becomes part of the individual's endowment the "endowment effect."" The authors call it "a manifestation of "loss aversion,"": for the seller, giving up the mug is a loss.

        **Now or later.** A reward that comes later is worth less now, and valuing it lower is called discounting. "Exponential discounting assumes that the subjective value of a delayed reward decreases by a constant proportion" with each step of time. The value that people and animals give a delayed reward "is well described by a simple hyperbolic function (Mazur, 1987)": value = amount / (1 + k × delay). It falls steeply over short delays and slowly over long ones, and that is **hyperbolic discounting**. It predicts that choices turn around: with a made-up k of 0.375 per day, 100 today beats 110 tomorrow, but 110 in 31 days beats 100 in 30 days. Amanda Calvert, Leonard Green and Joel Myerson (2011) write that "both humans and non-human animals show the preference reversals predicted by" such a function.

        **Language models.** In 2024, Jingru Jia and colleagues measured the choices under risk of the language models ChatGPT-4.0-Turbo, Claude-3-Opus and Gemini-1.0-pro. They found that "LLMs generally exhibit patterns similar to humans, such as risk aversion and loss aversion", "with a tendency to overweight small probabilities", and that "there are significant variations in the degree to which these behaviors are expressed across different LLMs".

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **prospect theory** | PROS-pekt THEER-ee | kahneman and Tversky's description of how people choose under risk: they judge outcomes as gains or losses compared with a reference point, and a loss weighs about twice as heavily as a gain of the same size | — |
        | **loss aversion** | LOS uh-VUR-zhun | the tendency to weigh a loss more heavily than a gain of the same size; in prospect theory, the factor by which losses count more, about 2.25 in the estimate of Tversky and Kahneman (1992) | — |
        | **hyperbolic discounting** | hy-per-BOL-ik DIS-kown-ting | valuing a reward that comes later less, by a factor that falls steeply over short delays and slowly over long ones, as amount / (1 + k × delay); it makes people choose the smaller, sooner reward when both are near, and the larger, later one when both are far away | — |
        """),
        L.watch_out("Discounting is not a price cut. Here it means that a reward that comes later is worth less now, so 110 next month can be worth less to someone than 100 today."),
        L.watch_out("The value function of prospect theory says what a gain or a loss is worth to a person. Reinforcement learning, a later domain of this course, has a value function too, with another meaning: the reward an agent can expect from where it is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To predict a choice with prospect theory:

    1. Pick the reference point: what the person has now, or expects to have.
    2. Write each outcome as a gain or a loss from that point.
    3. Give a gain x the value `x ** 0.88`, and a loss of size x the value `-2.25 * x ** 0.88`.
    4. Multiply each value by its probability and add them up, as for an expected value.
    5. Compare the totals of the options; for an amount that comes later, divide it by 1 + k × delay first.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 4 of the recipe for an even bet of winning or losing 100: the gain is 100, and the loss has size 100. The last line is the expected value, for comparison. Run the cell.
    """)
    return


@app.cell
def example_bet():
    gain = 100 ** 0.88
    loss = -2.25 * 100 ** 0.88
    print(round(gain, 2))
    print(round(loss, 2))
    print(round(0.5 * gain + 0.5 * loss, 2))
    print(0.5 * 100 + 0.5 * -100)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The gain is worth `57.54`, the loss `-129.47`, and the bet together `-35.96`, while its expected value is `0.0`: prospect theory predicts that the bet is turned down. In Exercise 1, you write the value of any amount, gain or loss, as a function.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_value():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The value function

        `value(x)` gives back the value of a gain or a loss `x` in prospect theory. `ALPHA` is the exponent 0.88 and `LAMBDA` the loss aversion 2.25 of Tversky and Kahneman. For a gain, the `if` already gives back `x ** ALPHA`. Replace the `...` with the value of a loss; there, `x` itself is negative.

        The check calls `value(100)`, which should give about `57.54`, and `value(-100)`, which should give about `-129.47`. Then other amounts. The picture shows your value function from −200 to 200, and what it says about an even bet of winning or losing 100.
        """),
        L.task("Give back the value of a loss: negative, and LAMBDA times as heavy."),
    ])
    return


@app.cell(hide_code=True)
def exercise_value():
    box_value = L.code_box("value", lines=9)
    box_value
    return (box_value,)


@app.cell(hide_code=True)
def check_value(box_value):
    result_value = L.check("value", box_value.value)
    result_value
    return (result_value,)


@app.cell(hide_code=True)
def hints_value():
    L.hints(
        "value",
        [
            "For a loss, `x` is negative, and in Python a negative number to the power `ALPHA` gives no ordinary number. Which positive number is the size of the loss? Take its power `ALPHA`, multiply by `LAMBDA`, and make the result negative.",
            "Check by hand with the second call: the size of the loss is 100, `100 ** 0.88` is about 57.54, and 2.25 times that is about 129.47; as a loss, that is −129.47.",
            "`    return ___`",
        ],
        why="`-LAMBDA * (-x) ** ALPHA` takes the power of the size of the loss, `-x`, which is positive, makes it `LAMBDA` times as heavy, and makes it negative.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_present():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Now or later

        `present(amount, days)` gives back what an `amount` that comes after `days` days is worth now, with hyperbolic discounting. `K` is the made-up rate of 0.375 per day. Replace the `...` with the formula of the idea, with `K` for k and `days` for the delay.

        The check calls `present(100, 0)`, which should give `100.0`, `present(110, 1)`, which should give `80.0`, and `present(100, 8)`, which should give `25.0`. Then other amounts and waits. The picture shows, for 100 after a wait or 110 a day later, which one your `present` chooses.
        """),
        L.task("Give back what the amount is worth now."),
    ])
    return


@app.cell(hide_code=True)
def exercise_present():
    box_present = L.code_box("present", lines=6)
    box_present
    return (box_present,)


@app.cell(hide_code=True)
def check_present(box_present):
    result_present = L.check("present", box_present.value)
    result_present
    return (result_present,)


@app.cell(hide_code=True)
def hints_present():
    L.hints(
        "present",
        [
            "In the formula of the idea, the value is the amount divided by 1 plus k times the delay. Here k is `K`, the delay is `days`, and the amount is `amount`. Mind the parentheses: Python divides before it adds.",
            "Check by hand with the second call: 110 divided by (1 + 0.375 × 1) is 80.",
            "`    return ___`",
        ],
        why="`amount / (1 + K * days)` divides the amount by 1 plus `K` times the wait: after 0 days, it stays the same, and the longer the wait, the less it is worth now.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_keep():
    mo.md(r"""
    ### Exercise 3. Keeping what you bought

    Use the ideas of this lesson on a choice in a shop.
    """)
    return


@app.cell(hide_code=True)
def choice_keep_cell():
    choice_keep = L.choice(
        "keep",
        question="A shop lets customers return a product within 30 days for their money back. Fewer customers return it than the shop expected, even those who were unsure when they bought it. Which idea of this lesson fits best?",
        options={
            "later": "Hyperbolic discounting: the refund comes later",
            "right": "Loss aversion: once the product is theirs, giving it back feels like a loss",
            "certain": "The certainty effect: a sure product beats an unsure refund",
            "average": "Expected value: on average, every customer values the product more than the money they paid for it, so nobody has a reason to return it",
        },
        correct="right",
        why={
            "right": "Right: this is the endowment effect. Owning the product moves the reference point, so returning it counts as a loss, and losses weigh about twice as much. For the same reason, the sellers of the mugs asked more than twice what the buyers offered.",
            "later": "The refund comes within days, and the product leaves just as soon. What changes for customers once the product is theirs?",
            "certain": "Both the product and the refund are sure here; nothing is left to chance. What changes for customers once the product is theirs?",
            "average": "Those who were unsure did not value the product more than its price, and they kept it anyway. Which idea makes giving back something you own feel worse than not buying it?",
        },
    )
    choice_keep
    return (choice_keep,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en), the first answer came to mind without a check; the extra weight of a loss works the same way, quickly and without a sum. [Expected value and variance](/course/open/prob-expectation?lang=en) gave the rule a fully rational chooser follows, and prospect theory shows where people depart from it. With [Exponents and logarithms](/course/open/math-exp-log?lang=en), you wrote the power 0.88 that makes each extra bit of a gain count a little less. In *Fast and frugal: simple heuristics that work*, you see simple rules of thumb that leave out most of the information and still choose well.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_keep, result_present, result_value):
    L.wrap_up(result_value, result_present, choice_keep)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
