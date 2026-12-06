# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson math-euler-steps. Route: course/route/lessen/robotica.yaml. Checks, figures and the slider: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("math-euler-steps", "en")
    C = L.checks   # the coffee, the course's cooling and euler, its figures and the slider over the time step


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Three short questions about [The derivative as a slope](/course/open/math-slope?lang=en) and [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slope():
    quick_slope = L.choice(
        "quick-slope",
        question="The temperature of a cup drops from 60 °C to 56 °C in 2 minutes. What is the slope over those 2 minutes, in °C per minute?",
        options={
            "right": "−2",
            "drop": "−4, the whole drop in temperature",
            "positive": "2, since a slope says how much something changes",
        },
        correct="right",
        why={
            "right": "The change is 56 − 60 = −4 °C, divided by the 2 minutes it took: −2 °C per minute. The slope is negative because the temperature falls.",
            "drop": "−4 °C is the whole change, and a slope divides the change by how long it took: over how many minutes did it fall? See [The derivative as a slope](/course/open/math-slope?lang=en).",
            "positive": "The temperature falls, and a slope keeps that sign: is the change 56 − 60 positive or negative? See [The derivative as a slope](/course/open/math-slope?lang=en).",
        },
    )
    quick_slope
    return (quick_slope,)


@app.cell(hide_code=True)
def quick_check_derivative():
    quick_derivative = L.choice(
        "quick-derivative",
        question="What does the derivative of a curve at one point say?",
        options={
            "right": "How steep the curve is there",
            "value": "How high the curve is there",
            "total": "How much the curve has risen in all, from the start up to that point",
        },
        correct="right",
        why={
            "right": "The derivative is the slope of the curve at that point: how fast it rises or falls there, per step along the axis.",
            "value": "How high the curve is, is the value of the function itself; the derivative says how it changes there. How fast does it rise or fall? See [The derivative as a slope](/course/open/math-slope?lang=en).",
            "total": "The rise from the start is the difference of two values, and the derivative looks at one point and its close neighbors: what does it measure there? See [The derivative as a slope](/course/open/math-slope?lang=en).",
        },
    )
    quick_derivative
    return (quick_derivative,)


@app.cell(hide_code=True)
def quick_check_exp():
    quick_exp = L.choice(
        "quick-exp",
        question="What does `np.exp(-0.1 * np.arange(3))` give, rounded to three decimals?",
        options={
            "right": "`[1, 0.905, 0.819]`",
            "powers": "`[0, -0.1, -0.2]`",
            "tenth": "`[1, 0.9, 0.8]`, a tenth less every time",
        },
        correct="right",
        why={
            "right": "`np.arange(3)` is 0, 1 and 2, so it gives e to the power 0, −0.1 and −0.2: 1, 0.905 and 0.819, every value 0.905 times the one before.",
            "powers": "Those are the powers themselves, and `np.exp` raises e to each power: what is e to the power 0? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "tenth": "Close, but e to the power −0.1 is 0.905, a little more than 0.9, and each next value is 0.905 times the one before: what does a power of e do? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_exp
    return (quick_exp,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A cup of coffee that cools, bacteria that grow, a robot that drives, a spring that pulls back: often you know how fast something changes, and not where it will be. The speed of a car says where it is a moment later; how fast the coffee cools depends on how hot it is now. Physics simulators, weather forecasts, game engines and the software of every moving robot compute the future from such a rule, one small step at a time, many times a second. The method is a loop: from what you know now, take a small step in the direction the rule gives, and look again.

    **An everyday example.** Your car drives at 72 km/h, which is 20 m per second. Where are you 3 seconds from now? About 60 m further: the speed now times a short time. That is one step of the method in this lesson.
    """)
    return


@app.cell(hide_code=True)
def predict_cooling():
    guess_cooling = L.guess(
        "how-warm",
        question="A cup of coffee at 90 °C stands in a room at 20 °C. Right now, it cools by 7 °C per minute. How warm is it after 10 minutes?",
        options={
            "line": "20 °C: 7 °C per minute for 10 minutes takes off 70 °C",
            "right": "About 46 °C",
            "warm": "About 83 °C",
        },
        reveal="**About 46 °C.** The 7 °C per minute holds at 90 °C. The coffee cools by 0.1 times its difference with the room: at 60 °C that is 4 °C per minute, at 30 °C 1 °C per minute. The closer to the room, the slower it cools: after 10 minutes the cup is at 45.75 °C, and it never quite gets down to 20 °C. A rule that says how fast something changes, from what it is now, is a differential equation.",
    )
    guess_cooling
    return (guess_cooling,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A **differential equation** says how fast a quantity changes, from what it is now. For the coffee, with T the temperature in °C and t the time in minutes:

        ```
        dT/dt = −0.1 · (T − 20)
        ```

        dT/dt is the derivative of T over time, as in [The derivative as a slope](/course/open/math-slope?lang=en): the slope of the curve of the temperature, in °C per minute. The equation does not give T itself, only the slope at every temperature: at 90 °C it is −7, at 20 °C it is 0, and below 20 °C it is positive, so a cold drink warms up. Solving the equation means finding the curve T(t) with that slope everywhere, starting at 90 °C at t = 0.

        For this equation, the curve is known exactly: T(t) = 20 + 70 · e^(−0.1 · t), with e to a power from [Exponents and logarithms](/course/open/math-exp-log?lang=en). At t = 0 it gives 20 + 70 = 90; it falls fast at first, then slower and slower, and gets as close to 20 as you like without reaching it. Most differential equations, such as those of a robot that drives and turns, have no formula like this. A computer then solves them in steps.

        **Euler's method** solves a differential equation in steps. Choose a small **time step** dt, here in minutes. From the value now, compute the slope with the equation, and go dt along that slope as if it stayed the same:

        ```
        T_new = T + slope · dt
        ```

        Then do the same from the new value. Each step follows a straight line with the slope at its start, and then looks at the slope again. In the figure, steps of 5 minutes: the first goes from 90 °C at −7 °C per minute for 5 minutes, to 55 °C. At 55 °C the slope is −3.5, so the next step goes to 37.5 °C.
        """),
        L.watch_out("The time step and the rate need the same unit of time. The coffee cools by 0.1 times its difference per minute, so `dt` is in minutes: a step of 30 seconds is `dt = 0.5`, not `dt = 30`."),
    ])
    return


@app.cell(hide_code=True)
def figure_steps():
    mo.Html(C.steps_html(L.lang))
    return


@app.cell(hide_code=True)
def text_sizes():
    mo.md(r"""
    **Small steps and large steps.** Every step goes along a straight line while the real curve bends, so the steps end a little off, here below the curve. Smaller steps make that error smaller: after 10 minutes, steps of 1 minute give 44.41 °C, steps of half a minute 45.09 °C, and steps of a tenth of a minute 45.62 °C, against 45.75 °C exact. Half the step, about half the error, and ten times as many steps for a tenth of the error: more work. Steps that are too large overshoot. With dt = 15 minutes, the first step goes from 90 °C at −7 °C per minute to 90 − 105 = −15 °C, colder than the room, and the next step heats the coffee up again.

    Slide to choose the time step dt, from half a minute to 25 minutes. The chart shows the coffee for an hour: dashed the exact curve, solid the Euler steps, with the room at 20 °C as a thin line. Under it: what the steps do.
    """)
    return


@app.cell(hide_code=True)
def explore_dt_cell():
    explore_dt = L.explore("dt", "dt in minutes", lambda v: C.steps_frame(v, L.lang), start=2, values=list(C.DTS),
                           role="", task="Slide from 0.5 to 25 minutes. At which time step do the steps first go below 20 °C, and at which do they run off?")
    explore_dt
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Up to 10 minutes, the steps fall toward 20 °C as the coffee does, further below the curve the larger the step. At exactly 10 minutes, the first step lands on 20 °C: −7 °C per minute for 10 minutes. Between 10 and 20 minutes, the steps overshoot and swing back, a little less every time; at 20 minutes they swing between 90 °C and −50 °C forever, and beyond that every swing is larger than the one before. Each step multiplies the difference with the room by 1 − 0.1 · dt: for dt = 15 that is −0.5, for dt = 25 it is −1.5, and a factor below −1 makes the steps run off. Real solvers keep the step small enough, or halve dt and see whether the answer still changes.
    """)
    return


@app.cell(hide_code=True)
def text_kinds():
    mo.md(r"""
    **One loop for every equation.** The steps do not care what the equation says. Bacteria that grow by half their number per hour follow dP/dt = 0.5 · P: the more there are, the faster they grow. A medicine leaves the blood at 0.2 times the amount per hour, dM/dt = −0.2 · M: the less is left, the slower it goes. The coffee is pulled toward a target, the room. In code, each is a function that gives the rate of change at a value, and one loop takes the steps for all three: `value = value + rate(value) * dt`. A function is a value too: `euler(cooling, 90.0, 2.0, 5)` hands the function `cooling` itself to `euler`, without parentheses, and `euler` calls it as `rate(value)`. Below, each in Euler steps beside its exact curve: with growth, too, the steps stay below the curve, since every step keeps the rate of its start while the real rate rises during the step.
    """)
    return


@app.cell(hide_code=True)
def figure_kinds():
    mo.Html(C.kinds_html(L.lang))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word or symbol | What it means | In code |
    |---|---|---|
    | **differential equation** | a rule that says how fast a quantity changes, from what it is now, such as dT/dt = −0.1 · (T − 20) | `cooling(T)` |
    | **Euler's method** | solving a differential equation in steps: from the value now, go one time step along the slope, then look again | `value = value + rate(value) * dt` |
    | **time step** | how long one step of Euler's method lasts, in the unit of time of the rate | `dt` |
    | dT/dt | the derivative of T over time: how fast T changes, per unit of time | `cooling(T)` |
    | e^(−0.1 · t) | e to the power −0.1 times t: shrinks toward 0 as t grows | `np.exp(-0.1 * t)` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Solving a differential equation with Euler's method:

    1. Write the equation as a function `rate(value)` that gives the rate of change at that value.
    2. Choose a start value and a time step `dt`, in the same unit of time as the rate.
    3. Repeat: `value = value + rate(value) * dt`, and keep every value in a list. After n steps, the time is n · dt.
    4. Halve `dt` and solve again: if the answer hardly changes, the step is small enough.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The coffee in steps of 2 minutes, five of them: 10 minutes. The cell keeps every value in a list, then computes the exact curve at the same times all at once, with `np.arange` and `np.exp` on a whole array. Run the cell.
    """)
    return


@app.cell
def example_coffee():
    import numpy as np


    # the coffee: how fast it cools at temperature T, in degrees per minute
    def _cooling(T):
        return -0.1 * (T - 20.0)


    # 1. Euler steps of 2 minutes from 90 degrees, five of them: 10 minutes
    _dt = 2.0
    _T = 90.0
    _steps = [_T]
    for _i in range(5):
        _T = _T + _cooling(_T) * _dt
        _steps.append(_T)

    # 2. the exact curve at the same times, for the whole array at once
    _t = np.arange(0, 11, 2)
    _exact = 20 + 70 * np.exp(-0.1 * _t)

    print(_t)
    print(np.round(_steps, 2))
    print(np.round(_exact, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The steps go 90, 76, 64.8, 55.84, 48.67 and 42.94: every step keeps 0.8 times the difference with the room, 70, then 56, then 44.8, and so on. The exact curve is at 77.31 after 2 minutes and at 45.75 after 10. The steps stay below it, 2.81 °C after 10 minutes, since every step keeps the slope of its start while the real cooling slows down during the step.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cooling():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The coffee as a function

        `cooling(T)` should give how fast the coffee cools at temperature `T`, in degrees per minute: the differential equation dT/dt = −0.1 · (T − 20) in Python. Replace the `...`. The check calls `cooling(90.0)`, which should give −7, and tries five other temperatures, among them the room and a drink colder than the room.
        """),
        L.task("Make `cooling` give −0.1 times how much warmer `T` is than 20 °C."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cooling():
    box_cooling = L.code_box("cooling", lines=4)
    box_cooling
    return (box_cooling,)


@app.cell(hide_code=True)
def check_cooling(box_cooling):
    result_cooling = L.check("cooling", box_cooling.value)
    result_cooling
    return (result_cooling,)


@app.cell(hide_code=True)
def hints_cooling():
    L.hints(
        "cooling",
        [
            "The equation says it: −0.1 times (T − 20). Which part needs brackets?",
            "At 90 °C the difference with the room is 70, and −0.1 times 70 is −7. At 20 °C the difference is 0.",
            "`return -0.1 * (T - ___)`",
        ],
        why="`-0.1 * (T - 20.0)` is the differential equation itself: the brackets make Python subtract first, and the minus sign makes coffee warmer than the room cool down.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_euler():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Euler's method

        `euler(rate, start, dt, steps)` should take `steps` Euler steps of `dt` from `start`, and give back a list with `start` and the value after every step: `steps + 1` values. `rate` is a function, such as `cooling`. Replace the two `...`: the new `value`, and what `values` keeps. The course's `cooling`, `growth` and `decay` are there for you to try. The check calls `euler(cooling, 90.0, 2.0, 5)`, the worked example, and tries six other cases, among them `growth`, `decay`, steps that overshoot and no steps at all.
        """),
        L.task("Make every step add `rate(value) * dt` to `value`, and keep the new value."),
    ])
    return


@app.cell(hide_code=True)
def exercise_euler():
    box_euler = L.code_box("euler", lines=9)
    box_euler
    return (box_euler,)


@app.cell(hide_code=True)
def check_euler(box_euler):
    result_euler = L.check("euler", box_euler.value)
    result_euler
    return (result_euler,)


@app.cell(hide_code=True)
def hints_euler():
    L.hints(
        "euler",
        [
            "Step 3 of the recipe. In the worked example, `_T = _T + _cooling(_T) * _dt`: what are `_T`, `_cooling` and `_dt` called here?",
            "`rate(value)` is the slope at the value now, and `dt` how long the step lasts. After the step, `value` holds the new value, and that goes into the list.",
            "`value = value + rate(value) * ___` and `values.append(___)`",
        ],
        why="`value + rate(value) * dt` goes one time step along the slope at the value now, and `values.append(value)` keeps the new value, so the list holds `start` and one value per step.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_error():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Smaller steps, smaller error

        `error_after(dt)` should give how far Euler steps of `dt` minutes end below the exact curve, after 10 minutes. The course's `euler` and `cooling` are there for you; they give the same as yours. Replace the two `...`: `steps` is how many steps of `dt` minutes make 10 minutes, as a whole number with `round`, and `exact_end` is 20 + 70 · e^(−0.1 · 10), with `np.exp`. `euler_end` is already there: the last value of the steps, with `[-1]`. The check calls `error_after(1.0)`, which should give about 1.34, and tries six other time steps, from 0.1 to 10 minutes.
        """),
        L.task("Count the steps in 10 minutes, compute the exact value after 10 minutes, and give back the difference."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error():
    box_error = L.code_box("error-after", lines=8)
    box_error
    return (box_error,)


@app.cell(hide_code=True)
def check_error(box_error):
    result_error = L.check("error-after", box_error.value)
    result_error
    return (result_error,)


@app.cell(hide_code=True)
def hints_error():
    L.hints(
        "error-after",
        [
            "10 minutes in steps of 2 minutes is 5 steps; in steps of half a minute, 20. How do you get those from 10 and `dt`?",
            "`10 / dt` gives a float, such as `20.0`, and `range` needs a whole number: `round(10 / dt)` gives `20`. The exact curve at t = 10 is `20 + 70 * np.exp(-0.1 * 10)`.",
            "`steps = round(10 / ___)` and `exact_end = 20 + 70 * np.exp(-0.1 * ___)`",
        ],
        why="`round(10 / dt)` steps of `dt` minutes make 10 minutes, and `20 + 70 * np.exp(-0.1 * 10)` is the exact 45.75 °C at that moment, so the difference is how far the steps end below the curve.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_big():
    mo.md(r"""
    ### Exercise 4. Too large a step
    """)
    return


@app.cell(hide_code=True)
def choice_big_cell():
    choice_big = L.choice(
        "too-big",
        question="The same coffee, from 90 °C, in Euler steps of 25 minutes. What do the steps do?",
        options={
            "right": "They swing around 20 °C, further away every step",
            "land": "They reach 20 °C in one step and stay there",
            "follow": "They follow the exact curve, only with fewer points along the way",
        },
        correct="right",
        why={
            "right": "Each step multiplies the difference with the room by 1 − 0.1 · 25 = −1.5: from 90 °C to −85 °C, then to 177.5 °C. Every swing is 1.5 times the one before, so the steps run off.",
            "land": "That happens with steps of exactly 10 minutes, where 1 − 0.1 · 10 = 0. With 25 minutes, the first step goes 25 minutes at −7 °C per minute: where does it end?",
            "follow": "A step keeps the slope of its start for the whole step, and at 90 °C that is −7 °C per minute: where is the coffee after 25 minutes of that?",
        },
    )
    choice_big
    return (choice_big,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1701, Isaac Newton published a short paper without a name in the *Philosophical Transactions* of the Royal Society, on how hot things cool: the heat they lose goes with how much warmer they are than the air around them. The coffee of this lesson follows that law of cooling. Leonhard Euler described the method of small steps in *Institutiones calculi integralis* (1768), a book on solving equations of change. Around 1900, Carl Runge and Martin Kutta found ways to look at the slope several times within one step, which follow the curve far better with the same number of steps; Runge–Kutta methods are still among the solvers simulators use.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The slope of [The derivative as a slope](/course/open/math-slope?lang=en) is now a rule: a differential equation gives the slope at every value, and Euler's method follows it step by step, along a straight line with the slope at its start. The exact curve of the coffee is e to a power, as in [Exponents and logarithms](/course/open/math-exp-log?lang=en). Steps of 1 minute keep 0.9 times the difference with the room every minute, where the exact curve keeps e^(−0.1) ≈ 0.905: that small gap is the whole error. In the domain *Robotics and embodied AI*, the position of a robot and the way it faces move forward with these steps, many times a second. In the next lesson, *How many ways can it move? Degrees of freedom*, you count in how many independent ways a robot can move.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_big, result_cooling, result_error, result_euler):
    L.wrap_up(result_cooling, result_euler, result_error, choice_big)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
