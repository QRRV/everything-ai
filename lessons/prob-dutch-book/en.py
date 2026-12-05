# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson prob-dutch-book. Route: course/route/lessen/onzekerheid.yaml. Checks, the prices and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-dutch-book", "en")
    C = L.checks   # the prices, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en) and [Expected value and variance](/course/open/prob-expectation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_brier():
    quick_brier = L.choice(
        "quick-brier",
        question="A forecaster says 50% every day, for a whole year. What is its Brier score?",
        options={
            "right": "0.25, whatever the weather does",
            "zero": "0: 50% is never far off",
            "half": "0.5: half of its forecasts are wrong",
            "depends": "It depends on how many days it rained, so you cannot say yet",
        },
        correct="right",
        why={
            "right": "Every day the difference is 0.5, rain or dry, and 0.5 squared is 0.25. In this lesson a degree of belief becomes a price.",
            "zero": "On a rainy day, (0.5 − 1)² is not 0. What is it? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
            "half": "The Brier score squares the difference of every day; it does not count wrong days. What is 0.5 squared? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
            "depends": "On a rainy day the difference is 0.5, and on a dry day too. Does the number of rainy days still matter? See [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en).",
        },
    )
    quick_brier
    return (quick_brier,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="A ticket costs 2 euro and pays 10 euro with probability 0.1, and nothing otherwise. What do you gain on average?",
        options={
            "right": "−1 euro",
            "prize": "8 euro: the prize minus the price",
            "one": "1 euro",
            "fair": "0 euro: every game of chance is fair on average",
        },
        correct="right",
        why={
            "right": "On average the prize is worth 0.1 × 10 = 1 euro, and the ticket costs 2: −1 euro. Exercise 1 does this for any price.",
            "prize": "You win the 10 euro only with probability 0.1. What is the prize worth on average? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "one": "1 euro is what the prize is worth on average. Have you paid for the ticket yet? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "fair": "A game is fair when its price equals what it pays on average. What does this ticket pay on average? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A degree of belief is a number from 0 to 1, like the 70% of a weather app. So far nothing says that your degrees of belief have to fit together: you could believe 0.6 that it rains tomorrow, and 0.5 that it stays dry. This lesson shows what goes wrong then. When you buy and sell bets at the prices your beliefs give, someone can put together a set of bets that you lose whatever happens: a **Dutch book**.

    Bookmakers use the same sums from the other side. Turn the prices of a bookmaker for one match into probabilities, and they add up to more than 100%: the extra is what the bookmaker keeps, whoever wins. The way out is the rules of probability: beliefs that follow them cannot be beaten for sure. So a degree of belief has to follow the same rules as a frequency.

    **An everyday example.** You would pay 1 euro to swap your bike for a cargo bike, 1 euro to swap the cargo bike for a tandem, and 1 euro to swap the tandem for your bike. A trader swaps you round the circle: you end with your own bike and 3 euro less, and the trader can go round again. Beliefs that do not add up can be used the same way.
    """)
    return


@app.cell(hide_code=True)
def predict_tomorrow():
    guess_tomorrow = L.guess(
        "tomorrow",
        question="You believe 0.6 that it rains tomorrow, and 0.5 that it stays dry. A bookmaker sells you two tickets at your own prices: one for 0.60 euro that pays 1 euro if it rains, and one for 0.50 euro that pays 1 euro if it stays dry. What happens tomorrow, do you think?",
        options={
            "rain": "You gain 0.40 euro if it rains, and lose 0.50 euro if it stays dry",
            "even": "Nothing on average: each ticket is fair at your own price",
            "right": "You lose 0.10 euro, whatever the weather",
            "win": "You gain, because one of the tickets always pays",
        },
        reveal="**You lose 0.10 euro, whatever the weather.** The two tickets cost 1.10 euro together, and tomorrow exactly one of them pays 1 euro: rain or dry, you get 1 euro back. Each ticket looks fair on its own, at your own price; together they are a sure loss. A set of bets like this is a Dutch book against you.",
    )
    guess_tomorrow
    return (guess_tomorrow,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **A belief as a price.** Think of a ticket that pays 1 euro if something happens, and nothing if it does not. How much would you pay for it? If you believe 0.6 that it rains tomorrow, the rain ticket is worth 0.60 euro to you on average: 1 euro with probability 0.6. Below 0.60 euro you would buy it; above, you would rather sell it. That price, where the expected gain is 0, is the **fair price**: your degree of belief, written as money. Frank Ramsey wrote this down in 1926, and Bruno de Finetti built a theory of probability on it in the 1930s.

    **A Dutch book.** A bookmaker who may buy and sell tickets at your fair prices looks at all of them together. Of rain and dry, exactly one happens. If your prices add up to more than 1, the bookmaker sells you every ticket: you pay more than 1 euro, and exactly one ticket pays 1 euro back. If they add up to less than 1, the bookmaker buys every ticket from you: you get less than 1 euro now, and pay out 1 euro tomorrow. Either way you lose the difference, whatever happens. Such a set of bets is a **Dutch book**.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_idea_rules():
    mo.md(r"""
    **The rules of probability as protection.** Only prices that add up to exactly 1 leave no Dutch book, and the same holds for the other rules of probability: every belief that breaks one can be beaten for sure. Frequencies follow the rules by themselves, because the shares of rainy days and dry days always add up to 1. Degrees of belief have to follow them on purpose. Prices that add up to 1.10 are easy to fix: divide each by 1.10. Then 0.60 becomes about 0.545 and 0.50 about 0.455; rain stays more likely than dry, and the total is 1.

    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | ticket | a bet that pays 1 euro if something happens, and nothing otherwise | 1 euro if it rains tomorrow |
    | **fair price** | the price at which a ticket's expected gain is 0: your degree of belief, as money | 0.60 euro for a belief of 0.6 |
    | bookmaker | someone who buys or sells tickets at your prices | sells you both tickets |
    | **Dutch book** | a set of bets at your own prices that you lose whatever happens | rain 0.60 and dry 0.50 |
    | `for event in prices:` | goes over every key of the dict `prices`, one after the other | `"rain"`, then `"dry"` |
    | `prices[event] / total` | one price divided by the total of all the prices | `0.6 / 1.1` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find a Dutch book against a set of beliefs, and to fix the beliefs:

    1. Write every belief as the fair price of a ticket that pays 1 euro: `prices = {"rain": 0.6, "dry": 0.5}`.
    2. Add up the prices of all the outcomes of which exactly one happens.
    3. Above 1, the bookmaker sells you every ticket; below 1, the bookmaker buys every ticket from you. The difference from 1 is a sure win for the bookmaker.
    4. To fix the beliefs, divide every price by the total.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 3 of the recipe, with three outcomes. Run the cell.
    """)
    return


@app.cell
def example_three_outcomes():
    prices = {"sun": 0.5, "clouds": 0.3, "rain": 0.35}   # your three beliefs
    total = 0
    for event in prices:
        total = total + prices[event]
    print(round(total, 2))       # what the three tickets cost together
    print(round(total - 1, 2))   # what you lose: one ticket pays 1 euro
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The three tickets cost 1.15 euro together. Tomorrow it is sunny, cloudy or rainy, and exactly one ticket pays 1 euro back: you lose 0.15 euro, whatever the weather. The bookmaker does not need to know anything about the weather; your prices are enough. The `round` is there because `total - 1` comes out as `0.1499999999999999` in Python: computers store most decimal numbers with a tiny error.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected_gain():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The expected gain of one ticket

        `expected_gain(belief, price)` gives what a ticket that pays 1 euro gains you on average, when you buy it for `price` and believe with `belief` that it pays. `win` is what you gain when it pays, and `lose` what you gain when it does not. Replace the `...`: each gain times its probability, added up, as for any expected value.

        The check calls `expected_gain(0.6, 0.5)`: about 0.1 should come back. Then five more: your own price, a price that is too high, a belief of 0, a belief of 1, and a low belief at a lower price.
        """),
        L.task("Weigh each gain with its probability, and add them up."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_gain():
    box_expected_gain = L.code_box("expected_gain", lines=4)
    box_expected_gain
    return (box_expected_gain,)


@app.cell(hide_code=True)
def check_expected_gain(box_expected_gain):
    result_expected_gain = L.check("expected_gain", box_expected_gain.value)
    result_expected_gain
    return (result_expected_gain,)


@app.cell(hide_code=True)
def hints_expected_gain():
    L.hints(
        "expected_gain",
        [
            "As for any expected value: each value times its probability, added up. Here there are two values, `win` and `lose`.",
            "The ticket pays with probability `belief`, and does not pay with probability `1 - belief`.",
            "`    return belief * ___ + (1 - belief) * ___`",
        ],
        why="`belief * win + (1 - belief) * lose` is the expected gain: 0.6 × 0.5 + 0.4 × (−0.5) = 0.1 at the price 0.50. Worked out, it is `belief - price`: 0 exactly when the price is your belief.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_buy_all():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Buy every ticket

        `buy_all(prices, outcome)` gives what you gain when you buy every ticket in `prices` at its own price, and `outcome` happens. `prices` is a dict from every outcome to your price for it, such as `{"rain": 0.6, "dry": 0.5}`. `gain` starts at 0, and the `for` line goes over every `event` in `prices`. Replace the two `...`: every ticket costs its price, and only the ticket of `outcome` pays 1 euro.

        The check calls `buy_all(prices, "rain")`, where `prices` holds the lesson's prices: about −0.1 should come back. Then four more: the same prices when it stays dry, three outcomes, prices that add up to 0.80, and prices that add up to 1.
        """),
        L.task("Pay the price of every ticket, and add 1 for the ticket of what happened."),
    ])
    return


@app.cell(hide_code=True)
def exercise_buy_all():
    box_buy_all = L.code_box("buy_all", lines=7)
    box_buy_all
    return (box_buy_all,)


@app.cell(hide_code=True)
def check_buy_all(box_buy_all):
    result_buy_all = L.check("buy_all", box_buy_all.value)
    result_buy_all
    return (result_buy_all,)


@app.cell(hide_code=True)
def hints_buy_all():
    L.hints(
        "buy_all",
        [
            "In the worked example, `prices[event]` was the price of the ticket of `event`. Here every price comes off `gain`.",
            "The ticket of `event` pays only when `event` is the outcome that happened: compare the two with `==`.",
            "`        gain = gain - prices[___]` and `        if event == ___:`",
        ],
        why="`gain - prices[event]` pays for every ticket, and `if event == outcome:` adds 1 for the one ticket that pays: 1 − 1.10 = −0.10 euro, when it rains and when it stays dry.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fix():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Fix the prices

        `fix(prices)` gives new prices that add up to 1: every price divided by the total of all the prices. The first `for` line adds up `total`, and the second fills the dict `fixed` with a new price for every `event`. Replace the `...`.

        The check calls `fix(prices)`: about `{'rain': 0.545455, 'dry': 0.454545}` should come back. Then four more: three outcomes, prices that add up to 0.80, prices that already add up to 1, and one outcome alone.
        """),
        L.task("Divide the price of every outcome by the total."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fix():
    box_fix = L.code_box("fix", lines=8)
    box_fix
    return (box_fix,)


@app.cell(hide_code=True)
def check_fix(box_fix):
    result_fix = L.check("fix", box_fix.value)
    result_fix
    return (result_fix,)


@app.cell(hide_code=True)
def hints_fix():
    L.hints(
        "fix",
        [
            "Step 4 of the recipe: divide every price by the total.",
            "`prices[event]` is the old price of `event`, and `total` is already worked out by the first `for` line.",
            "`        fixed[event] = prices[___] / ___`",
        ],
        why="`prices[event] / total` gives every outcome its share of the total: 0.6 / 1.1 ≈ 0.545 and 0.5 / 1.1 ≈ 0.455. The order stays the same, and the new prices add up to 1.",
    )
    return


@app.cell(hide_code=True)
def text_low():
    mo.md(r"""
    ### Exercise 4. Prices that add up to less than 1
    """)
    return


@app.cell(hide_code=True)
def choice_low_cell():
    choice_low = L.choice(
        "low",
        question="Your prices are 0.30 euro for rain and 0.50 euro for dry: together 0.80. What does a bookmaker do to win from you for sure?",
        options={
            "right": "Buy both tickets from you, for 0.80 euro",
            "sell": "Sell you both tickets, for 0.80 euro",
            "nothing": "Nothing: prices below 1 are safe",
            "one": "Buy only the rain ticket, the one you price lowest, and hope for rain",
        },
        correct="right",
        why={
            "right": "You get 0.80 euro now, and tomorrow you pay 1 euro for the ticket of what happened: you lose 0.20 euro, whatever the weather. A total above 1 and a total below 1 both lose for sure; only exactly 1 is safe.",
            "sell": "If the bookmaker sells you both for 0.80 euro, you pay 0.80 and get 1 euro back for sure. Who wins then?",
            "nothing": "Your `buy_all` gave 0.20 euro for every outcome with these prices. Who pays that 0.20 when the bookmaker takes the other side of every ticket?",
            "one": "With one ticket, what the bookmaker wins depends on the weather. Which bets win whatever the weather does?",
        },
    )
    choice_low
    return (choice_low,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Set your own prices

    Set your price for rain and your price for dry. The picture shows what the bookmaker does and what you have tomorrow, when it rains and when it stays dry. Once your `buy_all` passes its check, the picture uses it, and once your `fix` passes, it also shows the fixed prices.
    """)
    return


@app.cell(hide_code=True)
def explore_prices():
    explore_rain = mo.ui.slider(C.SLIDER[0], C.SLIDER[1], step=C.SLIDER[2], value=0.6, show_value=True, label="Rain")
    explore_dry = mo.ui.slider(C.SLIDER[0], C.SLIDER[1], step=C.SLIDER[2], value=0.5, show_value=True, label="Dry")
    mo.hstack([explore_rain, explore_dry], justify="start")
    return explore_dry, explore_rain


@app.cell(hide_code=True)
def explore_picture(box_buy_all, box_fix, explore_dry, explore_rain):
    mo.Html(C.explore_html(explore_rain.value, explore_dry.value, L.lang, C.learner_fn("buy_all", box_buy_all.value),
                           C.learner_fn("fix", box_fix.value)))
    return


@app.cell(hide_code=True)
def text_markets():
    mo.md(r"""
    ### Prices that add up, in practice

    On a prediction market, people trade tickets that pay 1 when something happens, such as the result of an election. When the yes ticket and the no ticket together cost less than 1, traders buy both and win for sure; when they cost more, traders sell both. That pushes the prices back to a total of 1, and the prices read as probabilities. Models that choose one of several answers give probabilities that add up to 1 as well: a model whose probabilities for the ten digits added up to 1.2 would lose against a bookmaker for sure. Most models divide by the total, like your `fix`; a later lesson shows how.

    ### Exercise 5. Rain, and rain with wind
    """)
    return


@app.cell(hide_code=True)
def choice_wind_cell():
    choice_wind = L.choice(
        "wind",
        question="You believe 0.5 that it rains tomorrow, and 0.6 that it rains and is windy. Why can a bookmaker win from you for sure?",
        options={
            "right": "Rain and wind cannot be likelier than rain",
            "sum": "The two beliefs add up to more than 1",
            "wind": "You never said how likely wind is on its own",
            "fine": "It cannot: rain and wind can happen together, so the rule that prices add up to 1 says nothing here",
        },
        correct="right",
        why={
            "right": "Every day with rain and wind is a day with rain, so rain with wind is at most as likely as rain. The bookmaker sells you the rain-and-wind ticket for 0.60 euro and buys your rain ticket for 0.50: you pay 0.10 now. With rain and wind the two tickets cancel, with rain alone you pay 1 euro more, and without rain nothing else happens. You lose at least 0.10 euro, whatever the weather.",
            "sum": "Rain and rain with wind can happen on the same day, so nothing says that they add up to 1: 0.5 and 0.4 would be fine. What is wrong with 0.6 being more than 0.5?",
            "wind": "A belief about wind alone does not change these two tickets. Can a day have rain and wind without rain?",
            "fine": "Adding up to 1 is one rule of probability; there are more. Which rule says how likely A and B together can be, compared with A alone?",
        },
    )
    choice_wind
    return (choice_wind,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A degree of belief from [How sure are you? Probability as a degree of belief](/course/open/prob-degrees-of-belief?lang=en) is now a fair price: the price at which the expected gain of a ticket is 0, worked out as in [Expected value and variance](/course/open/prob-expectation?lang=en). Prices for outcomes of which exactly one happens must add up to 1, or a bookmaker wins from you whatever happens; your `fix` divides by the total to repair them, and rain with wind can never be likelier than rain. Frequencies follow the rules of probability by themselves, and degrees of belief that follow them cannot be beaten for sure. The next lesson, *Two kinds of not knowing: chance and ignorance*, splits uncertainty into what more data can take away and what it cannot.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_low, choice_wind, result_buy_all, result_expected_gain, result_fix):
    L.wrap_up(result_expected_gain, result_buy_all, result_fix, choice_low, choice_wind)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
