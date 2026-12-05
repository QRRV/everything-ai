# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson fuzzy-sets. Route: course/route/lessen/onzekerheid.yaml. Checks, the forecasts and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-sets", "en")
    C = L.checks   # warm, sharp and fuzzy, the forecasts for tomorrow, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en) and [Calculating without loops](/course/open/np-vectorization?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_epistemic():
    quick_epistemic = L.choice(
        "quick-epistemic",
        question="You drop a thumbtack 1,000 times instead of 100. Which uncertainty gets smaller?",
        options={
            "right": "Not knowing its share of point-up drops",
            "next": "Not knowing how the next drop lands",
            "both": "Both kinds",
            "neither": "Neither, because the thumbtack and its share stay the same, however often you drop it",
        },
        correct="right",
        why={
            "right": "Not knowing the share is epistemic uncertainty, and it shrinks with every drop you see. The next drop stays a matter of chance. This lesson adds a third kind of not knowing, where nothing is unknown at all.",
            "next": "Even when you know the share exactly, the next drop can still land either way. Which of the two does data take away? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
            "both": "With a share of 0.6 that you know exactly, how sure are you of the next drop? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
            "neither": "The share stays the same, but your estimate of it gets better. What happens to the spread of the estimate with more drops? See [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en).",
        },
    )
    quick_epistemic
    return (quick_epistemic,)


@app.cell(hide_code=True)
def quick_check_arrays():
    quick_arrays = L.choice(
        "quick-arrays",
        question="`temps = np.array([18, 23, 28])`. What does `(temps - 18) / 10` give?",
        options={
            "right": "`array([0. , 0.5, 1. ])`",
            "error": "An error: you cannot take a number away from a whole array",
            "middle": "0.5, the middle value",
            "tens": "`array([0, 5, 10])`",
        },
        correct="right",
        why={
            "right": "NumPy takes 18 away from every value and divides every value by 10, without a loop. This lesson works out how warm a whole array of temperatures is in the same way.",
            "error": "Arithmetic with an array and one number works on every value. What is 23 − 18, divided by 10? See [Calculating without loops](/course/open/np-vectorization?lang=en).",
            "middle": "The calculation gives one result for every temperature, not one for all. How many values come out? See [Calculating without loops](/course/open/np-vectorization?lang=en).",
            "tens": "That is `temps - 18`, before the division. What does `/ 10` do to every value? See [Calculating without loops](/course/open/np-vectorization?lang=en).",
        },
    )
    quick_arrays
    return (quick_arrays,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many words have no sharp edge: warm, tall, close, fast, cheap. People act on such words all the time, and a machine that has to act on them, such as a heater that should make a room pleasant or a train that should brake gently, needs a way to compute with them. A sharp edge, warm from 25 °C, makes 24.9 °C cool and 25.0 °C warm, a difference that nobody feels. A fuzzy set gives every temperature a degree between 0 and 1 instead. That degree looks like a probability, but it is not one, and mixing the two up leads to wrong conclusions: a probability says how likely something is, a degree says how well a word fits.

    **An everyday example.** Someone asks you whether it is warm outside. The thermometer says exactly 22 °C. You know the temperature to the tenth of a degree, and still you hesitate: "a bit warm". Your doubt is not about the weather, which you know. It is about the word.
    """)
    return


@app.cell(hide_code=True)
def predict_edge():
    guess_edge = L.guess(
        "edge",
        question="A shop calls a day warm from 25 °C on. Monday is 24.9 °C and Tuesday 25.0 °C. How different were the two days, do you think?",
        options={
            "right": "Hardly different, yet only Tuesday counts as warm",
            "far": "Very different: a cool Monday and a warm Tuesday",
            "both": "Both were warm",
            "neither": "Neither was warm, because a day has to go over the edge of 25 °C to count as warm at all",
        },
        reveal="**Hardly different, yet only Tuesday counts as warm.** A sharp edge puts 24.9 °C and 25.0 °C on two sides, as if a tenth of a degree changed everything. The fuzzy set of this lesson gives the two days 0.69 and 0.70: both warm to about the same degree.",
    )
    guess_edge
    return (guess_edge,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Sharp and fuzzy.** An ordinary set has a sharp edge: a temperature belongs to it or not, 1 or 0. "Warm from 25 °C" is such a crisp set. A **fuzzy set** gives every value a degree of membership between 0 and 1. For warm: 0 at 18 °C or colder, 1 at 28 °C or warmer, and a straight line in between, so 22 °C is warm to degree (22 − 18) / 10 = 0.4. Computing with such degrees, where a statement can be partly true, is **fuzzy logic**; Lotfi Zadeh proposed fuzzy sets in 1965.

    **Vague is not uncertain.** **Vagueness** is not knowing where the edge of a word lies, while nothing about the thing itself is unknown. That is not chance: a degree of 0.4 does not mean that 22 °C is warm 4 times in 10. The temperature is known, and measuring it again gives 0.4 again. A probability is about something you do not know yet, such as the temperature tomorrow. You can put the two side by side: simulate many temperatures for tomorrow from a forecast, and the share of them that reaches 25 °C is the chance that tomorrow is warm by the sharp edge.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("en"))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **fuzzy set** | a set that values can belong to partly, with a degree of membership between 0 and 1 | warm: 22 °C to degree 0.4 |
    | crisp set | an ordinary set with a sharp edge: every value belongs to it for 1 or 0 | warm from 25 °C |
    | **fuzzy logic** | computing with degrees between 0 and 1, where a statement can be partly true | "22 °C is warm" is true to degree 0.4 |
    | **vagueness** | not knowing where the edge of a word lies, while nothing about the thing itself is unknown | warm, tall, close |
    | `degrees[degrees < 0] = 0` | a boolean mask on the left of `=`: every value of `degrees` below 0 becomes 0, the others stay | `[-0.4, 0.1]` becomes `[0, 0.1]` |
    | `(forecast >= 25).mean()` | the share of `True`: the part of the forecasts that reaches 25 | 0.176 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To give a vague word a fuzzy set, and to put a probability beside it:

    1. Choose where the word starts to fit (degree 0) and where it fits fully (degree 1): for warm, 18 °C and 28 °C.
    2. Below the first, the degree is 0; above the second, it is 1.
    3. In between, the degree climbs in a straight line: how far the value lies above the start, divided by the distance between start and end, (t − 18) / 10.
    4. With NumPy, work out the straight line for a whole array at once, then use boolean masks to set everything below 0 to 0 and everything above 1 to 1.
    5. For a probability, count: the share of simulated outcomes that falls in a crisp set is the chance of that set.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 4 of the recipe for the word cold, which fits fully at 5 °C or colder and not at all at 15 °C or warmer, for five temperatures. Below it, a sharp edge: cold below 10 °C. Run the cell.
    """)
    return


@app.cell
def example_cold():
    import numpy as np

    temps = np.array([2.0, 8.0, 11.0, 15.0, 20.0])
    cold = (15 - temps) / 10   # 1 at 5 °C, 0 at 15 °C, a straight line in between
    cold[cold > 1] = 1         # colder than 5 °C: fully cold
    cold[cold < 0] = 0         # warmer than 15 °C: not cold at all
    print(cold)
    print(temps < 10)          # a sharp edge: cold below 10 °C, True or False
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    2 °C is fully cold, 8 °C cold to degree 0.7, 11 °C to 0.4, and 15 °C and 20 °C not at all. The sharp edge calls 8 °C cold and 11 °C not; the fuzzy set says that 11 °C is still a little cold. Cold goes down as the temperature goes up, so this line starts at 15 and takes the temperature away; for warm, it is the other way around.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_warm():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How warm is one temperature?

        `warm(t)` gives how warm the temperature `t` is, from 0 to 1. The first `if` already handles 18 °C or colder. Replace the two `...`: the test for 28 °C or warmer, and the straight line in between, step 3 of the recipe.

        The check calls `warm(22)`: 0.4 should come back. Then eight more: 10 °C, 18 °C, 19 °C, 24.9 °C, 25 °C, 28 °C, 31 °C and 23.5 °C.
        """),
        L.task("Make warm 1 from 28 °C on, and a straight line from 18 °C to 28 °C."),
    ])
    return


@app.cell(hide_code=True)
def exercise_warm():
    box_warm = L.code_box("warm", lines=6)
    box_warm
    return (box_warm,)


@app.cell(hide_code=True)
def check_warm(box_warm):
    result_warm = L.check("warm", box_warm.value)
    result_warm
    return (result_warm,)


@app.cell(hide_code=True)
def hints_warm():
    L.hints(
        "warm",
        [
            "The first `if` tests `t <= 18`; the second tests the other end, 28 °C or warmer.",
            "The straight line is 0 at 18 °C and 1 at 28 °C: take 18 away from `t`, and divide by the 10 degrees between the two.",
            "`    if t >= ___:` and `    return (t - ___) / 10`",
        ],
        why="`if t >= 28:` makes everything from 28 °C on fully warm, and `(t - 18) / 10` climbs from 0 at 18 °C to 1 at 28 °C: 22 °C gives 0.4, and 24.9 °C and 25 °C give 0.69 and 0.7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_warm_all():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A whole array at once

        `warm_all(temps)` does the same for an array `temps` of temperatures, without a loop. `degrees` is the straight line for every temperature, also outside 18 to 28 °C, where it goes below 0 or above 1. Replace the `...` inside each `degrees[...]` with a boolean mask, as in the worked example: every value of `degrees` below 0 becomes 0, and every value above 1 becomes 1. The masks pick values the way [Selecting parts of an array](/course/open/np-indexing?lang=en) showed.

        The check calls `warm_all(np.array([14, 19, 22, 24.9, 25, 27, 31]))`: an array with 0, 0.1, 0.4, 0.69, 0.7, 0.9 and 1 should come back. Then five more: one value, whole numbers, 18 and 28 °C, a table of two rows, and `np.arange(16, 33, 4)`.
        """),
        L.task("Set every degree below 0 to 0 and every degree above 1 to 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_warm_all():
    box_warm_all = L.code_box("warm_all", lines=5)
    box_warm_all
    return (box_warm_all,)


@app.cell(hide_code=True)
def check_warm_all(box_warm_all):
    result_warm_all = L.check("warm_all", box_warm_all.value)
    result_warm_all
    return (result_warm_all,)


@app.cell(hide_code=True)
def hints_warm_all():
    L.hints(
        "warm_all",
        [
            "In the worked example, `cold[cold < 0] = 0` set every value of `cold` below 0 to 0.",
            "Inside the square brackets goes a comparison with `degrees` itself: `degrees < 0` is `True` exactly where the line went below 0.",
            "`    degrees[degrees < ___] = 0` and `    degrees[degrees > ___] = 1`",
        ],
        why="`degrees[degrees < 0] = 0` and `degrees[degrees > 1] = 1` change only the values outside 0 to 1, wherever they are in the array and whatever its shape: 14 °C becomes 0 and 31 °C becomes 1, and the rest keeps its straight line.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance_of_warm():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The chance that tomorrow is warm

        Tomorrow's temperature is not known yet. The course simulated a forecast: `forecast` is an array of 1,000 temperatures for tomorrow, around 22 °C with a spread of 3 °C, rounded to half a degree. `chance_of_warm(forecast, edge)` gives the chance that tomorrow is warm by a sharp edge `edge`. Replace the two `...`: `reached` is `True` for every forecast at or above `edge`, and the function gives the share of `True`, step 5 of the recipe.

        The check calls `chance_of_warm(forecast, 25)`: 0.176 should come back. Then five more: the edges 22 °C and 30 °C, and three short arrays, one with forecasts of exactly 25 °C.
        """),
        L.task("Give the share of forecasts at or above the edge."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance_of_warm():
    box_chance_of_warm = L.code_box("chance_of_warm", lines=3)
    box_chance_of_warm
    return (box_chance_of_warm,)


@app.cell(hide_code=True)
def check_chance_of_warm(box_chance_of_warm):
    result_chance_of_warm = L.check("chance_of_warm", box_chance_of_warm.value)
    result_chance_of_warm
    return (result_chance_of_warm,)


@app.cell(hide_code=True)
def hints_chance_of_warm():
    L.hints(
        "chance_of_warm",
        [
            "In the worked example, `temps < 10` gave `True` or `False` for every temperature. Here you need at or above `edge`.",
            "The mean of an array of `True` and `False` is its share of `True`, as in the table of new words.",
            "`    reached = forecast ___ edge` and `    return reached.___()`",
        ],
        why="`forecast >= edge` is `True` for the 176 forecasts that reach 25 °C, and `reached.mean()` turns that into a share: 0.176. A forecast of exactly 25 °C counts, so the comparison is `>=`.",
    )
    return


@app.cell(hide_code=True)
def text_degree():
    mo.md(r"""
    The two numbers in this lesson look alike: both lie between 0 and 1. Yet 0.4 for 22 °C and 0.176 for tomorrow say different things. The 0.176 shrinks or grows as you learn more about tomorrow, and tomorrow evening it is 0 or 1. The 0.4 stays 0.4: it says how well the word fits a temperature that is known.

    ### Exercise 4. What does 0.4 say?
    """)
    return


@app.cell(hide_code=True)
def choice_degree_cell():
    choice_degree = L.choice(
        "degree",
        question="The thermometer in a room shows exactly 22 °C, and `warm(22)` gives 0.4. What does that 0.4 say?",
        options={
            "right": "The room is partly warm, and nothing is unknown",
            "chance": "There is a 40% chance that the room is warm",
            "error": "The thermometer can be off by 0.4 degrees, up or down",
            "later": "In 4 of 10 measurements later today, the room will be warm, and in the other 6 it will not",
        },
        correct="right",
        why={
            "right": "A degree of membership says how well 22 °C fits the word warm. The temperature is known, so there is nothing left to learn: measuring again gives 0.4 again. That is vagueness, not chance.",
            "chance": "A chance is about something you do not know yet. What about this room at 22 °C is still unknown?",
            "error": "The thermometer shows exactly 22 °C, and `warm` gets that number. Where in the function is anything about measuring?",
            "later": "If the room stays at 22 °C, what does `warm(22)` give at every measurement?",
        },
    )
    choice_degree
    return (choice_degree,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### A surer or a vaguer forecast

    Set the spread of the forecast for tomorrow, from 0 °C (tomorrow will be exactly 22 °C) to 5 °C. The picture shows how often each temperature comes up in 1,000 forecasts, and below it the chance that tomorrow reaches the sharp edge of 25 °C beside the degree to which 22 °C is warm. Once your `warm_all` and `chance_of_warm` pass their checks, the picture uses them.
    """)
    return


@app.cell(hide_code=True)
def explore_spread():
    explore_spread_slider = mo.ui.slider(steps=list(C.SPREADS), value=C.SPREADS[0], show_value=True,
                                         label="Spread of the forecast (°C)")
    explore_spread_slider
    return (explore_spread_slider,)


@app.cell(hide_code=True)
def explore_picture(box_chance_of_warm, box_warm_all, explore_spread_slider):
    mo.Html(C.explore_html(explore_spread_slider.value, L.lang, C.learner_fn("warm_all", box_warm_all.value),
                           C.learner_fn("chance_of_warm", box_chance_of_warm.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With a spread of 0, tomorrow is exactly 22 °C: the chance that it reaches 25 °C is 0, and 22 °C is still warm to degree 0.40. With a spread of 3 °C the chance is 0.18, and with 5 °C it is 0.29, while the degree of 22 °C stays 0.40. A surer or less sure forecast changes the chance, never the meaning of the word. The two kinds can also meet: with a spread, tomorrow's own degree of warm is unknown too, between 0.20 and 0.60 for the middle half of the forecasts at a spread of 3 °C. That doubt comes from the forecast, the degree of each temperature stays fixed.

    ### Fuzzy logic in practice

    Fuzzy logic turns up where a machine has to act on vague words. The metro of Sendai in Japan opened on 15 July 1987 with a fuzzy controller from Hitachi that drives the trains, and a later lesson builds a small controller of its own. In machine learning, a probability and a degree are both numbers between 0 and 1, so it pays to ask of every such number which one it is.

    ### Exercise 5. Vague or uncertain?
    """)
    return


@app.cell(hide_code=True)
def choice_vague_cell():
    choice_vague = L.choice(
        "vague",
        question="Which of these questions is vague, rather than uncertain?",
        options={
            "right": "Is a cup of tea at 55 °C hot?",
            "dice": "Will the next throw of a die be a six?",
            "rain": "Will it rain in Utrecht tomorrow?",
            "tack": "What share of drops does this thumbtack land point up, after only five drops?",
        },
        correct="right",
        why={
            "right": "The temperature of the tea is known: 55 °C. What is unclear is where hot begins, and that is vagueness. A fuzzy set for hot would give 55 °C a degree between 0 and 1.",
            "dice": "A six either comes up or not, and you find out after the throw. Is the doubt about a word, or about what will happen?",
            "rain": "Tomorrow it rains or it does not, and the day after you know which. Is that the edge of a word, or chance?",
            "tack": "The share is a fixed number that more drops will reveal. Is that vagueness, or a lack of data?",
        },
    )
    choice_vague
    return (choice_vague,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Two kinds of not knowing: chance and ignorance](/course/open/prob-kinds-of-uncertainty?lang=en) split uncertainty into chance and ignorance; vagueness is a third kind of not knowing, where nothing about the thing itself is unknown. A fuzzy set gives every temperature a degree of warm, and with the arithmetic on whole arrays from [Calculating without loops](/course/open/np-vectorization?lang=en) and two boolean masks you worked out the degrees of a week, a month and a table at once. Beside it you put a probability, the share of forecasts that reach a sharp edge, and saw that a surer forecast changes the chance but not the degree. The next lesson, *Very warm and not cold: membership functions and hedges*, gives fuzzy sets other shapes, and combines them with and, or and not.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_degree, choice_vague, result_chance_of_warm, result_warm, result_warm_all):
    L.wrap_up(result_warm, result_warm_all, result_chance_of_warm, choice_degree, choice_vague)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
