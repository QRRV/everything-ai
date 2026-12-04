# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-sharing-the-gains. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-sharing-the-gains", "en")
    C = L.checks   # part, owed and months, the schedule of the windfall clause, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_acqui_hire():
    quick_acqui_hire = L.choice(
        "quick-acqui-hire",
        question="Microsoft hired the two founders and almost the whole team of Inflection, and paid for a license, but did not buy the company. What is such a deal called?",
        options={
            "merger": "A merger: two companies become one",
            "right": "An acqui-hire: a large firm hires the team of a startup instead of buying it",
            "cartel": "A cartel: rivals secretly agree on prices",
            "license": "A plain license: one firm pays to use the technology of another, and the people who built it stay where they were",
        },
        correct="right",
        why={
            "right": "Right: the startup stays a company of its own, so formally the deal is not a merger, and the usual review may never start. If a few firms end up with most of the gains of AI, how could those gains be shared?",
            "merger": "Inflection stayed a company of its own: Microsoft took the team, not the company. What do you call that? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
            "cartel": "A cartel is an agreement on prices between rivals, and here nobody agreed on prices. What do you call hiring the team of a startup? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
            "license": "There was a license, but the founders and almost the whole team moved to Microsoft. What do you call that? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
        },
    )
    quick_acqui_hire
    return (quick_acqui_hire,)


@app.cell(hide_code=True)
def quick_check_punish():
    quick_punish = L.choice(
        "quick-punish",
        question="Two shops both use the rule `punish`: the high price of 10 after a round with equal prices, the cost of 4 after a round without. Shop A starts at 9 and shop B at 10. What are the prices of the next two rounds?",
        options={
            "war": "`(4, 4)`, then `(4, 4)`: after a cut, the price war never ends",
            "cut": "`(9, 8)`, then `(7, 6)`: each shop cuts one euro below the other, round after round",
            "right": "`(4, 4)`, then `(10, 10)`: a round at the cost, then both go back up",
            "calm": "`(10, 10)`, then `(10, 10)`: a rule that punishes forgives a first cut at once, since a single cut of one euro does almost no harm",
        },
        correct="right",
        why={
            "right": "Right: the prices differed, so both rules ask the cost; then both prices are equal, and both ask 10 again. A threat like this keeps a price high without any agreement: who gets the extra profit?",
            "war": "After a round at the cost, both prices are equal, so `punish` asks 10 again. What does the rule ask after equal prices? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
            "cut": "Cutting one euro below the rival is the rule `undercut`, not `punish`. What does `punish` ask after a round with different prices? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
            "calm": "The prices 9 and 10 differ, and `punish` answers every difference with a round at the cost. What does the rule ask after a round with different prices? See [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en).",
        },
    )
    quick_punish
    return (quick_punish,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en), authorities asked whether a few large firms tie up labs, compute and people, and you saw how prices can stay high without any agreement. Suppose AI does make a few firms extremely rich, as it takes over work that people are paid for now. Who then gets the gains? Economists and AI labs have proposed ways to share them: taxes, a windfall clause, a basic income for everyone, and public stakes in AI firms. In this lesson, you look at each proposal and at what the first trials of a basic income found. Then you work out in code what the windfall clause of 2020 would ask of a very rich firm, and how far that money would go if everyone on Earth got a share.

    **An everyday example.** Income tax in many countries, the Netherlands among them, works in brackets: the first part of an income is taxed at a low rate, and only the part above a set amount at a higher rate. A raise never leaves anyone with less money, as only the extra part falls in the higher bracket. The windfall clause in this lesson works the same way, with brackets set by the size of a profit compared with the economy of the whole world.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_finland = L.guess(
        "finland",
        question="From 2017 to 2018, Finland gave 2,000 unemployed people, picked at random, 560 euros a month, with no conditions and whatever else they earned. Their work was compared with that of a control group. What did the trial find? Answer before you read on.",
        options={
            "less": "They worked much less, as they did not need a job anymore",
            "right": "They worked a little more, and felt better",
            "much": "They worked much more, as the money did not stop when they found work",
            "same": "Nothing changed: neither their work nor how they felt, since 560 euros a month was too little to make any difference to their lives",
        },
        reveal="**They worked a little more, and felt better.** From November 2017 to October 2018, the basic income \"increased the number of days of employment by 6 days\", to 78 days on average. In the words of the Finnish ministry of social affairs: \"The basic income recipients were more satisfied with their lives and experienced less mental strain than the control group.\" And Hämäläinen, a researcher at the institute VATT, summed up: \"All in all, the employment effects were small.\"",
    )
    guess_finland
    return (guess_finland,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Why share the gains?** If AI can do much of the work that people are paid for now, money that went to wages could go to the owners of the AI instead: a few firms and their shareholders. Nobody knows whether that will happen, or how fast. Several proposals try to make sure that, if it does, the gains reach everyone. They fall into four groups: taxes, a windfall clause, a basic income, and public ownership. What follows is the state in December 2026.

        **Taxes.** The plainest way to share gains is a tax. In February 2017, the European Parliament rejected a tax on the owners of robots, and in the same week, Bill Gates proposed taxing robots in an interview with Quartz: "If a robot comes in to do the same thing, you'd think that we'd tax the robot at a similar level." The money could pay for care of the elderly, smaller classes and help for children with special needs. A tax on robots or AI is hard to write down, though: what counts as a robot, and which work did it take over? Other proposals tax the profits of firms, or the value of what they own, as in the fund further on.

        **The windfall clause.** In 2020, Cullen O'Keefe and five colleagues proposed a **windfall clause**: "an ex ante commitment by AI firms to donate a significant amount of any eventual extremely large profits". Ex ante means in advance: a firm promises now, before anyone knows whether it will ever earn such profits. By windfall, they mean "profits that a firm could not earn without achieving fundamental, economically transformative breakthroughs" in what AI can do. The paper measures a profit against gross world product, the value of everything the world produces in a year, and as an example, it proposes a schedule that "would operate similar to an income tax":

        | Profit, as a share of gross world product | Share of that part the firm gives |
        |---|---|
        | up to 0.1% | 0% |
        | from 0.1% to 1% | 1% |
        | from 1% to 10% | 20% |
        | above 10% | 50% |

        Each rate applies only to the part of the profit inside its bracket. The paper works out an example: in 2060, gross world product is 268 trillion dollars, in dollars of 2010, and one firm makes a profit of 5 trillion, 1.87% of it. The first 268 billion gives nothing, the next 2,412 billion gives 1%, which is 24.12 billion, and the last 2,320 billion gives 20%, which is 464 billion. In all, the firm gives 488.12 billion, 9.8% of its profit.

        Why would a firm sign? The authors argue that "the expected cost of the commitment should be quite low": a firm pays only if it earns such a profit, which is unlikely and far away. With a chance of 1% that the firm of the example ever earns it, they put the expected cost today at 649.34 million dollars, against the 488.12 billion if it comes true. And unlike a tax, "it depends only on convincing individual firms, not political majorities". They name the weak points themselves: "Crafting a Clause with meaningful monitoring and enforcement mechanisms is a significant task", and "We do worry that the Clause could be circumvented".

        **Basic income.** A **universal basic income** is an amount of money that every person gets regularly, with no conditions: whether they work or not, and whatever else they earn. Some see it as the way to share the gains of AI with the people whose work AI takes over. Two large trials looked at what such money does. In Finland, from 2017 to 2018, 2,000 unemployed people got 560 euros a month, and the guess above showed what happened. In the US, the study of OpenResearch followed 3,000 people aged 21 to 40 in Illinois and Texas from 2020 to 2023: 1,000 of them got 1,000 dollars a month for three years, the others 50 dollars a month. Sam Altman and OpenAI gave more than 24 million dollars for it. Those with 1,000 dollars spent more on food, rent and transport, 67, 52 and 50 dollars a month more, and worked about 1.3 hours a week less. In the words of Luke Shaefer: "It's hard to find the employment impacts as anything but modest". And Elizabeth Rhodes: "We are learning that cash is an imprecise instrument if you want to move the same outcome for everyone". Neither trial was universal: both gave money to a chosen group, for a limited time.

        **Public ownership.** A fourth idea is to let the public own a part of AI, so that its profits flow to everyone. In 2021, Sam Altman proposed in the essay *Moore's Law for Everything* an American Equity Fund: large companies would pay 2.5% of their market value into it each year, and owners of land 2.5% of its value, and the fund would, by Altman's estimate, pay every American adult 13,500 dollars a year. In October 2025, OpenAI turned its for-profit part into a public benefit corporation, OpenAI Group PBC. The nonprofit, now the OpenAI Foundation, holds equity in it worth about 130 billion dollars, and starts with a commitment of 25 billion dollars to health and to AI resilience. In the words of OpenAI: "The nonprofit remains in control of the for-profit, and now has a direct path to major resources before AGI arrives." What the foundation pays for, its board decides, not voters. In 2026, ideas for a public stake in OpenAI came up in the US. An analysis in MIT Technology Review worked out a stake of 5%: at OpenAI's value of 852 billion dollars, that would be about 42.6 billion, or about 320 dollars for each of the roughly 133 million households in the US, and for now, it found, such plans work more as a story than as a policy.

        **What it means.** Each proposal answers three questions: who pays, who receives, and who decides. A tax lets voters decide, but needs a majority and has to say what it taxes. A windfall clause needs only the promise of a firm, and so depends on the firm keeping it. A basic income reaches everyone, but costs a lot, and the trials so far were small and short. A public stake gives everyone a share, but only of the firms the public owns a part of. And all four prepare for a future that may never come: none of them knows how large the gains of AI will be.

        **From research to code.** The course turns the windfall clause into three functions. `part(profit, low, high)` gives the slice of a profit that falls inside one bracket, from `low` to `high`. `owed(profit, gwp)` adds up, bracket by bracket, what a firm gives under the schedule of the paper, with gross world product `gwp`. And `months(fund, people, amount)` counts how many whole months a fund can pay every person a fixed amount. As in the paper, all amounts are in billions of dollars of 2010.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Above, the rates of the four brackets, over the profit as a share of gross world product. The scale grows tenfold at each mark, so each bracket takes the same room, though it is ten times as wide as the one before. The dashed line marks the paper's example at 1.87%. Below, the example's profit of 5,000 billion, cut at 268 and 2,680 billion: the first slice gives nothing, the second 24.12 billion and the third 464 billion. What the firm gives in all, 488.12 billion, is the short bar: 9.8% of the profit.

        **The data in code.** `C.BRACKETS` is the schedule as a list of four tuples `(low, high, rate)`, with `low` and `high` as shares of gross world product: `(0.0, 0.001, 0.0)`, `(0.001, 0.01, 0.01)`, `(0.01, 0.1, 0.2)` and `(0.1, 1.0, 0.5)`. `C.GWP` is `268000` and `C.PROFIT` is `5000`, both in billions of dollars of 2010. `C.PEOPLE` is `8`: by the estimate of the United Nations, the world reached 8 billion people in November 2022. `C.part`, `C.owed` and `C.months` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **windfall clause** | WIND-fawl klawz | a promise made in advance by an AI firm to give away a large part of any extremely large profits, at higher rates for larger profits | `C.owed(C.PROFIT, C.GWP)` |
        | **universal basic income** | yoo-nuh-VUR-sul BAY-sik IN-kum | an amount of money that every person gets regularly, with no conditions, whatever else they earn | |
        """),
        L.watch_out("The windfall clause is a proposal, and its schedule an example: the paper calls its function preliminary. Gross world product in 2060 and a profit of 5 trillion are assumptions of the paper, in dollars of 2010."),
        L.watch_out("The trials of a basic income were not universal: they gave money to a chosen group, for two or three years, and the people knew it would end. A basic income for everyone, for good, could work out differently, and someone has to pay for it."),
        L.watch_out("Nobody knows whether AI will put wealth in a few hands. The proposals prepare for a possible future; they do not show that it will come."),
        L.watch_out("Plans and structures change: what OpenAI and others say they will do are stated plans. This lesson gives the state in December 2026, and gives no legal or financial advice."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh a proposal to share the gains of AI:

        1. Ask who pays: all firms, the largest firms, or the owners of land and shares.
        2. Ask who receives: everyone, the people who lost work, or a fund.
        3. Ask who decides what happens to the money: voters, a board, or the firm itself.
        4. Work out how much it pays per person, per month.
        5. Ask what makes the promise hold: a law, a contract, or goodwill.
        6. Give every fact its date and its source, as plans change.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How much would the paper's example pay per person? The cell shows the slice of the example's profit in the second bracket, from 268 to 2,680 billion. Then what the firm gives in all. Then that amount shared among 8 billion people. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.part(C.PROFIT, 268, 2680))
    print(C.owed(C.PROFIT, C.GWP))
    print(C.owed(C.PROFIT, C.GWP) / C.PEOPLE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `2412` is the slice of the profit between 268 and 2,680 billion. `488.12` is what the firm of the example gives, in billions of dollars. Shared among 8 billion people, that is `61.015` dollars each, once: billions divided by billions gives dollars. As a basic income of 5 dollars a month, it lasts a year; at the 560 euros a month of the trial in Finland, it would not last a single month. In Exercise 1, you write `part`; in Exercise 2, `owed`; and in Exercise 3, `months`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_part():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A slice of the profit

        `part(profit, low, high)` gives the slice of `profit` that falls inside one bracket, from `low` to `high`. A profit above the bracket fills the whole bracket, a profit inside it fills the bracket up to the profit, and a profit below it leaves the bracket empty. `min(x, y)` gives the smaller of two numbers, and `max(..., 0)` in the box makes a slice below zero `0`. Replace the `...` with the part of `profit` between `low` and `high`, before it is cut off at zero.

        The check calls `part(5000, 268, 2680)`, which should give `2412`. Then `part(5000, 2680, 26800)`, which should give `2320`. Then more cases, with a profit below the bracket among them.
        """),
        L.task("Make `part` give the slice of `profit` between `low` and `high`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_part():
    box_part = L.code_box("part", lines=3)
    box_part
    return (box_part,)


@app.cell(hide_code=True)
def check_part(box_part):
    result_part = L.check("part", box_part.value)
    result_part
    return (result_part,)


@app.cell(hide_code=True)
def hints_part():
    L.hints(
        "part",
        [
            "`profit` is the profit, and `low` and `high` are the bottom and the top of the bracket. `min(x, y)` gives the smaller of `x` and `y`, and `max(x, 0)` gives `x`, or `0` when `x` is below zero. Which number is the profit, cut off at the top of the bracket?",
            "Check by hand: in `part(5000, 268, 2680)`, the profit runs past the top, so the slice runs from 268 to 2,680, which is 2,412. A hidden case is `part(1000, 268, 2680)`: the profit ends inside the bracket, so the slice runs from 268 to 1,000, and it should give `732`.",
            "`    return max(min(profit, ___) - low, 0)`",
        ],
        why="`min(profit, high) - low` is the profit cut off at the top of the bracket, minus its bottom, so the slice is the whole bracket for a large profit and the part up to the profit for a profit inside it, and with `max(..., 0)` nothing for a profit below it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_owed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What the firm gives

        `owed(profit, gwp)` gives what a firm with a profit of `profit` gives under the windfall clause, when gross world product is `gwp`. `total` starts at `0`. `for low, high, rate in BRACKETS:` goes through the four brackets, and `low * gwp` and `high * gwp` turn their edges from shares into billions. `amount` is the slice of the profit inside the bracket, which the box works out with the course's `part`. Each bracket adds what its slice owes at the rate `rate`, and `return total` gives the sum. Replace the `...` with what the slice owes.

        The check calls `owed(5000, 268000)`, which should give `488.12`. Then `owed(1000, 268000)`, which should give `7.32`. Then more cases, with a profit of 0 among them.
        """),
        L.task("Make `owed` add for each bracket what its slice owes at its rate."),
    ])
    return


@app.cell(hide_code=True)
def exercise_owed():
    box_owed = L.code_box("owed", lines=7)
    box_owed
    return (box_owed,)


@app.cell(hide_code=True)
def check_owed(box_owed):
    result_owed = L.check("owed", box_owed.value)
    result_owed
    return (result_owed,)


@app.cell(hide_code=True)
def hints_owed():
    L.hints(
        "owed",
        [
            "`amount` is the slice of the profit in one bracket, and `rate` the share of that slice the firm gives, such as `0.2` for 20%. `total = total + x` adds `x` to `total`. What does a slice of 2,320 billion owe at a rate of `0.2`?",
            "Check by hand: in `owed(5000, 268000)`, the slices are 268, 2,412 and 2,320, at rates of 0%, 1% and 20%, so 0 + 24.12 + 464 = 488.12. A hidden case is `owed(26800, 268000)`: the slices are 268, 2,412 and 24,120, so it should give `4848.12`.",
            "`        total = total + amount * ___`",
        ],
        why="`amount * rate` is what the slice of one bracket owes at the rate of that bracket, so the loop adds up 0% of the first slice, 1% of the second, 20% of the third and 50% of the fourth, the way an income tax works with brackets.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long the money lasts

        `months(fund, people, amount)` counts how many whole months a fund of `fund` billion dollars can pay `people` billion people `amount` dollars each. One month costs `people * amount` billion. `count` starts at `0`, and as long as the fund can pay a full month, the `while` loop takes one month out of `fund` and adds one to `count`. Replace the `...` with a condition that is true while the fund holds enough for one more month.

        The check calls `months(488.12, 8, 5)`, which should give `12`. Then `months(488.12, 8, 50)`, which should give `1`. Then more cases, with a fund of exactly one month among them.
        """),
        L.task("Make `months` count the whole months the fund can pay everyone `amount`."),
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
            "`fund` is the money that is left, and one month for everyone costs `people * amount`. The loop may pay one more month as long as the fund holds at least that much. Should a fund of exactly one month pay that month?",
            "Check by hand: in `months(80, 8, 5)`, a month costs 40, so the fund goes from 80 to 40 to 0: two months, and then 0 is not enough. A hidden case is `months(40, 8, 5)`: the fund holds exactly one month, so it should give `1`.",
            "`    while fund ___ people * amount:`",
        ],
        why="`fund >= people * amount` is true as long as the fund holds at least one full month for everyone, so the loop pays the last full month too, and stops before a month the fund cannot pay in full.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Which proposal is it?

    A large AI lab signs a contract today: if its profit in any year is more than 1% of gross world product, it gives 20% of the part above that to a fund for everyone. Today, its profit is far below that line.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which proposal is this?",
        options={
            "right": "A windfall clause: a promise in advance to share extremely large profits, should they come",
            "tax": "A robot tax: a state taxes machines that do the work of people",
            "income": "A basic income: every person gets money each month",
            "stake": "A public stake: the state owns a part of the lab and gets a share of every dividend, whatever the size of the profit",
        },
        correct="right",
        why={
            "right": "Right: the lab promises before anyone knows whether it will ever earn that much, and pays only if it does. What makes such a promise hold when the day comes?",
            "tax": "A tax is set by a state, and here the lab itself signs a promise. What do you call a promise to share extremely large profits?",
            "income": "The fund might pay a basic income one day, but the contract is about the profits of the lab. What does the lab promise?",
            "stake": "Nobody gets a share of the lab: the lab only promises a part of a very large profit. What do you call that?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Competition law and AI: partnerships, acqui-hires and colluding algorithms](/course/open/soc-competition?lang=en), authorities asked whether a few large firms tie up labs, compute and people; here, you looked at what could happen if such firms do end up with the gains: a tax, a windfall clause, a basic income or a public stake. By your `part`, a profit falls apart into slices, one per bracket; by your `owed`, the windfall clause of the paper asks 488.12 billion of a profit of 5 trillion; and by your `months`, that money pays 8 billion people 5 dollars a month for a year. Next on the route of this domain comes *The AI race and the race metaphor*: why countries and firms race to lead in AI, and what the word race does to them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_months, result_owed, result_part):
    L.wrap_up(result_part, result_owed, result_months, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
