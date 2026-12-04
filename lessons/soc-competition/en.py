# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-competition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-competition", "en")
    C = L.checks   # undercut, punish and play, the course's market of two shops, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en) and [Repeating until something happens: while](/course/open/py-while?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_circular():
    quick_circular = L.choice(
        "quick-circular",
        question="Nvidia invests in OpenAI, and OpenAI uses the money to buy chips from Nvidia. What kind of deal is that?",
        options={
            "fair": "A fair trade: each side gets what it pays for",
            "right": "A circular deal: Nvidia's money comes back to it as revenue",
            "merger": "A merger: the two companies become one",
            "loan": "A loan: OpenAI has to pay the money back with interest within a year, as the chips stay Nvidia's until then",
        },
        correct="right",
        why={
            "right": "Right: the money goes from Nvidia to OpenAI and comes back to Nvidia as revenue. When a large firm ties a lab to itself with money like this, what might a competition authority ask?",
            "fair": "Both sides get something, but the money Nvidia receives is its own money coming back. What do you call such a deal? See [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en).",
            "merger": "The two companies stay separate; only money flows between them. What happens to the money Nvidia invests? See [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en).",
            "loan": "An investment is not a loan: Nvidia gets a share in OpenAI, not a promise to be paid back. What happens to the money Nvidia invests? See [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en).",
        },
    )
    quick_circular
    return (quick_circular,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="`price = 10`, then `while price > 4: price = price - 2`, then `print(price)`. What does the code print?",
        options={
            "six": "`6`: the loop stops before it reaches 4",
            "right": "`4`: after 10, 8 and 6, the condition `price > 4` is `False`",
            "two": "`2`: the loop runs once more after it reaches 4",
            "ten": "`10`: a `while` loop checks its condition only once, at the start, and nothing in the loop can change that check",
        },
        correct="right",
        why={
            "right": "Right: the loop goes on while `price > 4` is `True`: 10, 8, 6, and at 4 it stops. In this lesson, which condition keeps a game of prices going?",
            "six": "At 6, `price > 4` is still `True`, so the loop runs once more. When does `price > 4` become `False`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "two": "At 4, `price > 4` is `False`, and the loop stops before it takes 2 off again. When does the loop check its condition? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "ten": "A `while` loop checks its condition before every round, and `price = price - 2` changes `price` each time. When does `price > 4` become `False`? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en), a few firms spent hundreds of billions of dollars on AI, and money went round in circular deals between chip makers, clouds and labs. Who keeps a market like that open? Competition law asks whether firms keep each other in check, or whether a few tie up the rest. In this lesson, you see how authorities look at stakes in AI labs and at hiring the whole team of a startup, how pricing algorithms can keep prices high without any agreement, and how a platform can put its own products first. With the while loop of [Repeating until something happens: while](/course/open/py-while?lang=en), you let two pricing rules play against each other, round after round.

    **An everyday example.** Two gas stations face each other across a road. If one lowers its price, the other follows the same day, so the first one wins nothing. Both know it, so neither starts. Nobody agreed on anything, and the price stays high.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_stations = L.guess(
        "stations",
        question="From 2017, gas stations in Germany could buy software that sets their prices. A study of 2024 compared the margins of the stations before and after. In towns with two stations, what happened to the margins? Answer before you read on.",
        options={
            "fell": "They fell, as the software competed harder than people",
            "right": "They rose, but only where both stations used the software",
            "one": "They rose wherever one station used it",
            "flat": "They stayed the same, since the price of fuel follows the price of oil and leaves a station almost no room to set its own price",
        },
        reveal="**They rose, but only where both stations used it.** In the words of the study by Stephanie Assad and three colleagues: \"Adoption increases margins but only for nonmonopoly stations.\" And in markets of two or three stations, \"margins increase only if all stations adopt.\"",
    )
    guess_stations
    return (guess_stations,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Competition law.** **Competition law** is the set of rules that keep markets open to competition: firms may not agree on prices or share out customers, a firm with a dominant position may not abuse it, and an authority can block a merger that harms competition. A secret agreement on prices is a **cartel**. In the EU, the European Commission enforces these rules, in the Netherlands the ACM, the Authority for Consumers and Markets, in the US the Federal Trade Commission (FTC) and the Department of Justice (DOJ), and in the UK the Competition and Markets Authority (CMA). AI brings them three questions: ties between big tech firms and AI labs, algorithms that set prices, and platforms that rank their own products. What follows is the state in December 2026; this lesson gives no legal advice.

        **Partnerships.** Microsoft invested in OpenAI from 2019 on, and Amazon and Alphabet invested in Anthropic. The labs get money and compute, often as credits for the cloud of the investor, and spend much of it there; the labs stay companies of their own. In January 2025, the staff of the FTC published a study of these three partnerships. It found that "the partnerships may impact access to certain inputs, such as computing resources and engineering talent", that "the partnerships may increase switching costs for the AI developer partners", and that the cloud firms get access to sensitive information about the labs.

        **Acqui-hires.** An **acqui-hire** is a deal in which a large firm hires the founders and most of the team of a startup, often with a license for its technology, instead of buying the company. The startup stays a company of its own, so formally the deal is not a merger, and the usual review of a merger may never start. Since 2024, the largest firms in AI have done several:

        | When | Firm | Startup | The deal |
        |---|---|---|---|
        | March 2024 | Microsoft | Inflection | hired the two founders and almost the whole team; about 650 million dollars for a license |
        | August 2024 | Google | Character.AI | a license, and hired the founders |
        | June 2025 | Meta | Scale AI | more than 14 billion dollars for 49% of the company; its CEO joined Meta |
        | July 2025 | Google | Windsurf | 2.4 billion dollars for a license; hired the CEO and a research team |
        | December 2025 | Nvidia | Groq | 20 billion dollars for a license; hired the founder and the president |

        In September 2024, the British CMA decided that Microsoft's hiring of the team of Inflection counted as a merger after all, and then cleared it, as Inflection was not a strong rival to Copilot or ChatGPT. Of its deal with Groq, Nvidia said: "this is not an acquisition of the company". In February 2026, three US senators asked the DOJ and the FTC to look hard at such deals, in which large firms are "swooping in to hire star talent and license technology [from smaller competitors], discarding the rest by the wayside." A few weeks before, the chair of the FTC had said that the FTC would examine acqui-hires.

        **Algorithms that collude.** More and more firms let software set their prices. **Algorithmic collusion** is when the pricing algorithms of competitors lead to higher prices, as if the firms had agreed on them. It can happen in two ways. In the first, many firms use the same software, which works like the hub of a wheel with the firms as its spokes. In January 2016, in the case Eturas, the Court of Justice of the European Union looked at a booking system for travel agencies in Lithuania: its administrator sent the agencies a message that capped their discounts at 3%, and then built the cap into the system. The Court ruled that agencies that knew of the message may be presumed to have taken part in the cartel, unless they distanced themselves from it publicly, reported it, or kept giving larger discounts. In the US, the DOJ said that the software of RealPage, which advises landlords on rents, "has relied on nonpublic, competitively sensitive information shared by landlords to set rental prices." In November 2025, RealPage agreed to a settlement, which a court still has to approve: its advice may no longer use the nonpublic data of competitors, its models may train only on data at least 12 months old, and features that held back price cuts have to go.

        In the second way, nobody shares anything: the algorithms learn by themselves not to compete. In 2020, Emilio Calvano and three colleagues let two programs that learn by reinforcement learning set the prices of two shops. The programs learned to keep both prices high, and to answer a price cut with a few rounds of low prices, without ever communicating. The study of German gas stations points the same way: margins rose only where every station in a small market used such software. Competition law forbids agreements, and these algorithms agreed on nothing, so whether this breaks the law is still unclear.

        **Why a price can stay high.** In each round, a shop could cut its price a little and win all the buyers. But if its rival answers every cut at once with a round at the cost, a cut wins one round and loses the next. When cutting does not pay, both keep the high price, without a word between them. Copying the price of a rival is allowed; agreeing on it is not.

        **Self-preferencing.** **Self-preferencing** is when a platform shows its own products or services more favorably than those of rivals. In June 2017, the European Commission fined Google 2.42 billion euros for favoring its own comparison shopping service in its search results: Google's own results stood at the top, in boxes with pictures, while rival comparison services were blue links that algorithms could push down, and were "only displayed on page four on average". In September 2024, the Court of Justice upheld the fine for good: "Google's conduct was discriminatory and did not fall within the scope of competition on the merits." The Digital Markets Act of the EU forbids the largest platforms, the gatekeepers, to prefer their own services at all, and in July 2026 the Commission fined Google 890 million euros under it, 460 million of them because "Google displays its own services more prominently in search results", such as shopping, hotels and transport. The same question comes up for AI assistants that recommend products: whose products come first?

        **What it means.** Partnerships and acqui-hires let the largest firms tie labs, compute and people to themselves without a merger that an authority must review first. Shared and learning pricing algorithms can keep prices high without the agreement that the law looks for. And a platform that sells its own products can tilt the field it runs. Authorities adapt their tools case by case, so give every fact its date.

        **From research to code.** The course turns the price game into three functions, in a market of two shops. A unit costs 4 euros, a buyer pays at most 10, and the 100 buyers of a round all go to the cheaper shop, or split evenly at the same price. In each round, each shop picks its price from the prices of the round before. `undercut` is a rule that competes: one euro below the rival, never below the cost. `punish` is a rule that follows and punishes: the high price after a round with equal prices, the cost after a round without. And `play` lets two rules play against each other, round after round.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Two games of eight rounds. Above, both shops undercut: from 10 euros, each round one euro lower, until both reach the cost of 4 in round 7 and earn nothing; over the eight rounds, each shop earns 1,050 euros. Below, both shops punish, and shop A starts at 9 to win all buyers in round 1. In round 2, both ask the cost, and from round 3 on, both ask 10 again. Shop A earns 2,300 euros and shop B 1,800, while without the cut both would have earned 2,400. The cut did not pay.

        **The data in code.** `C.COST` is `4`, `C.HIGH` is `10` and `C.CUSTOMERS` is `100`. `C.profit(mine, theirs)` gives the profit of a shop in one round, from its own price and the rival's: `(mine - C.COST) * C.CUSTOMERS` for the cheaper shop, half of that at the same price, and `0` for the dearer shop. `C.totals(prices)` adds up the profits of shop A and shop B over a game.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **acqui-hire** | AK-wee-hy-er | a deal in which a large firm hires the founders and most of the team of a startup, often with a license, instead of buying the company | |
        | **algorithmic collusion** | al-guh-RITH-mik kuh-LOO-zhun | higher prices from the pricing algorithms of competitors, as if the firms had agreed on them: through shared software, or because the algorithms learn not to compete | `play(C.punish, C.punish, 9, 10, 8)` |
        | **self-preferencing** | self-PREF-er-en-sing | a platform that shows its own products or services more favorably than those of rivals | |
        """),
        L.watch_out("The course's market is a toy: two shops, one product, whole euros, and buyers who always pick the cheaper shop. Real markets have more sellers, buyers who stay with a shop, and costs that change, so a real price war or a real truce looks less clean."),
        L.watch_out("High prices alone do not prove collusion: costs, demand or a shortage can push prices up as well. And copying the price of a rival is allowed; agreeing on it is not."),
        L.watch_out("The deals in the table differ: a license and a team, or a stake of 49%. The amounts come from the press and from the letter of the senators, and the firms did not confirm all of them."),
        L.watch_out("Cases move on: the settlement with RealPage still needs a court, and Google can appeal the fine of July 2026. This lesson gives the state in December 2026 and gives no legal advice."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To look at a deal or a market the way a competition authority does:

        1. Ask who gets control: a merger, a stake, a team or a license.
        2. Ask what the large firm gains: compute, data, people, or one rival less.
        3. For prices, ask who sets them, with which data, and whether rivals share the same software.
        4. Ask what happens to a firm that cuts its price: does a rival punish it at once?
        5. For a platform, ask whether it ranks its own products above those of rivals.
        6. Give every legal fact its date, as cases and laws change.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Why would a shop not cut its price? The cell works out the profit of one round for three pairs of prices: both at 10, shop A at 9 against 10, and the other way round. Then the profit when both ask the cost. Then it compares a cut followed by a round of punishment with two calm rounds. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.profit(10, 10), C.profit(9, 10), C.profit(10, 9))
    print(C.profit(4, 4))
    print(C.profit(9, 10) + C.profit(4, 4), 2 * C.profit(10, 10))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `300` is the profit of each shop when both ask 10: 50 buyers at 6 euros above the cost. A cut to 9 wins all 100 buyers at 5 euros above the cost, `500`, and leaves the rival `0`. At the cost, both earn `0`. So a cut followed by one round of punishment gives `500`, against `600` for two rounds at 10: against a rival that punishes, cutting does not pay. In Exercise 1, `undercut` is a rule that cuts anyway; in Exercise 2, `punish` answers a cut; in Exercise 3, `play` lets the rules meet.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_undercut():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A rule that competes

        `undercut(mine, theirs)` is a rule that competes. It gives the price a shop asks in the next round, from `mine`, its own price in the last round, and `theirs`, the rival's price in the last round. It asks one euro less than `theirs`, to win all buyers, but never less than the cost of a unit, which the box knows as `COST`: below it, each sale loses money. `max(x, y)` gives the larger of two numbers, so `max(..., COST)` is never below `COST`. Replace the `...` with the price one euro below the rival's.

        The check calls `undercut(10, 10)`, which should give `9`. Then `undercut(10, 4)`, which should give `4`. Then more cases, with a rival below the cost among them.
        """),
        L.task("Make `undercut` ask one euro less than the rival, and never less than `COST`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_undercut():
    box_undercut = L.code_box("undercut", lines=3)
    box_undercut
    return (box_undercut,)


@app.cell(hide_code=True)
def check_undercut(box_undercut):
    result_undercut = L.check("undercut", box_undercut.value)
    result_undercut
    return (result_undercut,)


@app.cell(hide_code=True)
def hints_undercut():
    L.hints(
        "undercut",
        [
            "`theirs` is the rival's last price, and the rule should ask one euro less. `max(x, y)` gives the larger of `x` and `y`: `max(3, COST)` is `4`. Which number is one euro below `theirs`?",
            "Check by hand: the rival asked 10, so one euro less is 9, above the cost of 4. A hidden case is `undercut(10, 3)`: the rival is below the cost, and one euro less would be 2, so it should give `4`.",
            "`    return max(theirs ___ 1, COST)`",
        ],
        why="`theirs - 1` is one euro below the rival, and `max(theirs - 1, COST)` keeps that at the cost or above, so two shops with this rule cut each other round after round until both reach the cost.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_punish():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A rule that follows and punishes

        `punish(mine, theirs)` is a rule that follows and punishes. When both shops asked the same price in the last round, it asks `HIGH`, the most a buyer pays: 10 euros. When the prices differed, someone cut, and the rule punishes with one round at `COST`, where nobody earns anything. The shop that cut asks `COST` as well: that way, both prices are equal again after one round, and both rules go back to `HIGH` together. Replace the `...` with a condition that is true when `mine` and `theirs` are the same.

        The check calls `punish(10, 10)`, which should give `10`. Then `punish(10, 9)`, which should give `4`. Then more cases, with a round in which both shops asked the cost among them.
        """),
        L.task("Make `punish` ask `HIGH` after a round with equal prices, and `COST` after a round without."),
    ])
    return


@app.cell(hide_code=True)
def exercise_punish():
    box_punish = L.code_box("punish", lines=5)
    box_punish
    return (box_punish,)


@app.cell(hide_code=True)
def check_punish(box_punish):
    result_punish = L.check("punish", box_punish.value)
    result_punish
    return (result_punish,)


@app.cell(hide_code=True)
def hints_punish():
    L.hints(
        "punish",
        [
            "`mine` is your shop's last price and `theirs` the rival's. A comparison gives `True` or `False`, as in `price > 4`. Which comparison is `True` when both prices were the same?",
            "Check by hand: after a round at 10 and 10, the rule asks 10; after 10 and 9, someone cut, so it asks 4. A hidden case is `punish(4, 4)`: both shops asked the cost in the round of punishment, so it should give `10`, and both go back up.",
            "`    if mine ___ theirs:`",
        ],
        why="`mine == theirs` is true when both shops asked the same price, so the rule keeps the high price as long as nobody cuts, punishes a cut with one round at the cost, and goes back up when both prices are equal again.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_play():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Two rules play

        `play(rule_a, rule_b, a, b, rounds)` lets two rules play against each other. `rule_a` is the rule of shop A and `rule_b` that of shop B, such as `C.undercut` or `C.punish`. `a` and `b` are the prices of the two shops in round 1, and `rounds` is the number of rounds. `prices` starts as a list with the pair `(a, b)` of round 1, and `while len(prices) < rounds:` goes on while rounds are missing. In each round, both shops pick their new price at the same time, from the prices of the round before: `a, b = ..., ...` gives both names their new value at once, so shop B still sees the old `a`. Each rule takes its own last price first and the rival's second, so shop A asks `rule_a(a, b)`. `prices.append((a, b))` adds the new pair at the end. Replace the `...` with the price of shop B.

        The check calls `play(C.punish, C.punish, 9, 10, 4)`, which should give `[(9, 10), (4, 4), (10, 10), (10, 10)]`. Then `play(C.undercut, C.punish, 10, 10, 5)`, which should give `[(10, 10), (9, 10), (9, 4), (4, 4), (4, 10)]`. Then more cases, with a game of one round among them.
        """),
        L.task("Make `play` give shop B the price of its own rule, from its own last price and that of shop A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_play():
    box_play = L.code_box("play", lines=7)
    box_play
    return (box_play,)


@app.cell(hide_code=True)
def check_play(box_play):
    result_play = L.check("play", box_play.value)
    result_play
    return (result_play,)


@app.cell(hide_code=True)
def hints_play():
    L.hints(
        "play",
        [
            "`rule_b` is the rule of shop B, and a rule takes its own last price first: shop A asks `rule_a(a, b)`, with `a` first. For shop B, `b` is its own last price and `a` the rival's. How does shop B call its rule?",
            "Check by hand: in `play(C.punish, C.punish, 9, 10, 4)`, round 1 is `(9, 10)`; the prices differ, so both rules ask 4, and round 2 is `(4, 4)`; then both ask 10. A hidden case is `play(C.undercut, C.undercut, 10, 7, 5)`: shop B undercuts the 10 of shop A and asks 9, so round 2 should be `(6, 9)`.",
            "`        a, b = rule_a(a, b), rule_b(___, a)`",
        ],
        why="`rule_b(b, a)` gives shop B the price of its own rule, with its own last price first, so both shops answer the prices of the round before, and the while loop adds one round at a time until the list holds `rounds` pairs.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    Three hotels in a town let the same pricing software set their room prices. The software uses the bookings and prices of all three to advise each of them, and the hotels nearly always follow its advice. The owners of the hotels never talk to each other.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What would a competition authority want to know?",
        options={
            "right": "Whether the software passes on what the hotels keep secret from each other, and aligns their prices",
            "talks": "Nothing: without talks between the owners, a cartel is impossible",
            "price": "Only whether the prices are high",
            "quality": "Whether the software is good enough, as an authority only steps in when software makes mistakes that cost the hotels money and the hotels complain",
        },
        correct="right",
        why={
            "right": "Right: shared software that uses the private data of rivals can work as the hub of a cartel, as in Eturas and in the case of RealPage. Which data did RealPage agree to stop using?",
            "talks": "Talks are not needed: in Eturas, a message from the booking system was enough for a presumption, and the advice of RealPage used data that the landlords shared through the software. What does the software pass on between the hotels?",
            "price": "High prices alone prove little, as costs or demand can push them up. What matters is how the prices come about: which data does the software use?",
            "quality": "Authorities look at competition, not at the quality of the software or at complaints from the hotels. What does the software do with the data of the three rivals?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [An investment wave or a bubble?](/course/open/soc-ai-bubble?lang=en), money went round between chip makers, clouds and labs; here, authorities ask whether such ties and acqui-hires keep rivals out. In [Repeating until something happens: while](/course/open/py-while?lang=en), a while loop repeated until its condition became `False`; here, `while len(prices) < rounds:` plays a game round by round. By your `undercut`, two shops fall from 10 euros to the cost by round 7; by your `punish`, a cut costs both shops a round at the cost, and then the price is back at 10; and with your `play`, any two rules can meet. Next on the route of this domain comes *Sharing the gains: taxes, windfall clauses and basic income*: if AI puts wealth in a few hands, how could the gains be shared?
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_play, result_punish, result_undercut):
    L.wrap_up(result_undercut, result_punish, result_play, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
