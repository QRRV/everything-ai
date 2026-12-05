# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson fuzzy-control. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-control", "en")
    C = L.checks   # the fan and the heater, the room, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cut():
    quick_cut = L.choice(
        "quick-cut",
        question="Medium is 1 at 50 %, and its rule fires with 0.5. In Mamdani inference, what is the cut set at 50 %?",
        options={
            "right": "0.5",
            "full": "1",
            "zero": "0",
            "sum": "1.5, the degree plus the strength, since a rule that fires adds to its output set",
        },
        correct="right",
        why={
            "right": "The rule cuts medium off at 0.5, so the degree 1 becomes 0.5. This lesson turns such a cut and joined shape into one number.",
            "full": "1 is medium before the cut. What happens to every degree above the height the rule fires with? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
            "zero": "A rule that fires with 0.5 keeps part of its set. Up to which height? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
            "sum": "A degree goes from 0 to 1, and a rule cuts its set off. Where would 1.5 fit? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
        },
    )
    quick_cut
    return (quick_cut,)


@app.cell(hide_code=True)
def quick_check_sugeno():
    quick_sugeno = L.choice(
        "quick-sugeno",
        question="Two rules fire with 0.6 and 0.2; the first gives 50 %, the second 90 %. What is Sugeno's answer?",
        options={
            "right": "60 %",
            "no-divide": "48 %",
            "plain": "70 %",
            "strongest": "50 %, the speed of the rule that fires hardest, since Sugeno only keeps the strongest rule",
        },
        correct="right",
        why={
            "right": "(0.6 × 50 + 0.2 × 90) / (0.6 + 0.2) = 48 / 0.8 = 60. In this lesson the centroid works the same way, with all 101 speeds of a shape.",
            "no-divide": "48 is the sum of the weighted speeds. What do you still divide it by? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
            "plain": "70 is the plain average of 50 and 90, as if both rules fired equally hard. Which rule fires harder? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
            "strongest": "Sugeno weighs the speeds of all rules by how strongly each fires. What does the rule with 0.2 add? See [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en).",
        },
    )
    quick_sugeno
    return (quick_sugeno,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Mamdani's rules end with a shape, and a machine needs one number: a fan speed, a heater power, a brake pressure. Defuzzification makes that number, and with it fuzzy rules become a controller that measures, decides and adjusts, again and again. Such controllers run trains, washing machines and climate systems, and in this lesson you build one for a simulated room.

    **An everyday example.** A good driver behind a slower car does not brake hard at the last moment and then speed up again, but eases off the gas a little, and a little more, until the gap is right. Rules such as "if the gap is small, slow down a bit" give a smooth ride; a driver who only knows full gas and full brake makes everyone in the car seasick.
    """)
    return


@app.cell(hide_code=True)
def predict_thermostat():
    guess_thermostat = L.guess(
        "thermostat",
        question="An on-off thermostat heats a cold room at full power below 20 °C and switches off at 20 °C or warmer. What happens to the temperature of the room?",
        options={
            "right": "It keeps swinging around 20 °C",
            "settles": "It settles at exactly 20 °C",
            "climbs": "It climbs far past 20 °C",
            "never": "It never reaches 20 °C, because the heater switches off before the room is warm enough",
        },
        reveal="**It keeps swinging around 20 °C.** Just below 20 °C the heater runs at full power and the room shoots past 20 °C; above 20 °C the heater is off, and the room cools below 20 °C again. In this lesson's room it swings between about 19.2 and 20.8 °C for ever. A fuzzy controller turns its power down smoothly as the room gets near 20 °C.",
    )
    guess_thermostat
    return (guess_thermostat,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **One number from a shape.** Turning the shape of Mamdani inference into one number is called **defuzzification**. At 22 °C the fan's shape has a flat top at 0.5 from 38 to 62 %, the cut top of medium, and a lower top at 0.4 from 70 to 100 %, the cut top of fast. Which single speed fits best?

    **The centroid.** The centroid is the center of mass of the shape: every speed weighted by its degree, divided by the sum of the degrees. It is Sugeno's weighted average, with all 101 speeds as the numbers and the shape's degrees as the weights. At 22 °C it gives 63.8 %: the top of medium pulls toward 50 %, and the long top of fast pulls toward the high speeds.

    **The mean of maximum.** The mean of maximum looks only at the highest part of the shape and takes the middle of its speeds. At 22 °C the highest part is medium's top from 38 to 62 %, so the answer is 50 %. It is quick, but it ignores everything below the top.

    **Fuzzy control.** In **fuzzy control**, a machine runs on fuzzy rules and defuzzification: measure, run the rules, defuzzify, set the machine, and measure again. A heater has three rules over its power from 0 to 100 %: if too cold, then high; if right, then medium; if too warm, then low. Too cold is 1 at 16 °C or colder and 0 at 20 °C, right is a triangle from 16 °C over 20 °C to 24 °C, and too warm is 0 at 20 °C and 1 at 24 °C or warmer. Low, medium and high have the shapes of slow, medium and fast. With the centroid, the power is 83.7 % at 16 °C, 65.7 % at 18 °C, 50 % at 20 °C, 34.3 % at 22 °C and 16.3 % at 24 °C: the warmer the room, the gentler the heater.

    **The room.** Every step the room loses a tenth of its difference with the outside, 5 °C, and the heater adds 0.03 °C per percent of power. At 20 °C the room loses 1.5 °C, and 50 % of power adds 1.5 °C back: the fuzzy heater holds the room there. An on-off thermostat gives 100 % below 20 °C and nothing from 20 °C on.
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
    | **defuzzification** | turning the shape of Mamdani inference into one number | the shape at 22 °C becomes 63.8 % |
    | centroid | the center of mass of a shape: every value weighted by its degree, divided by the sum of the degrees | 63.8 % at 22 °C |
    | mean of maximum | the average of the values where the shape is highest | 50 % at 22 °C |
    | **fuzzy control** | running a machine with fuzzy rules and defuzzification, measured and set again every step | a heater that keeps a room at 20 °C |
    | `a == a.max()` | a boolean mask that is `True` where the array `a` reaches its highest value | `np.array([0.2, 0.5, 0.5]) == 0.5` gives `[False, True, True]` |
    | `a[mask].mean()` | the average of the values of `a` where `mask` is `True` | `np.array([38, 50, 62]).mean()` is 50.0 |
    | a function as a value | a function can be handed to another function, like a number | `simulate(on_off, 15, 3)` hands `on_off` to `simulate` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how a fuzzy controller keeps a room warm:

    1. Measure the temperature and run the fuzzy rules: Mamdani's joined shape over the power from 0 to 100 %.
    2. Defuzzify. Centroid: multiply every value by its degree, add these up, and divide by the sum of the degrees. Mean of maximum: take the values where the shape is highest, and their average.
    3. Set the heater to that power.
    4. Let the room change: it loses a tenth of its difference with the outside and gains 0.03 °C per percent of power. Then start again at step 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe by hand: the centroid of the fan's shape at 22 °C, with only four speeds instead of all 101. The dictionary `shape` holds the degree of the joined shape at each of the four speeds, from the worked example of the lesson before. Run the cell.
    """)
    return


@app.cell
def example_centroid():
    shape = {30: 0.2, 50: 0.5, 70: 0.4, 90: 0.4}   # speed: degree, at 22 °C
    top = 0
    bottom = 0
    for speed, degree in shape.items():
        top = top + speed * degree   # every speed times its degree, added up
        bottom = bottom + degree     # the degrees, added up
        print(speed, degree, round(top, 2), round(bottom, 2))
    print(round(top / bottom, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each line shows the speed, its degree, and the two running sums: the weighted speeds on top and the degrees below. After the four speeds, 95 divided by 1.5 gives 63.33 %. With all 101 speeds the centroid is 63.8 %: four speeds are a rough sketch of the shape, and every speed between them counts too.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_centroid():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The centroid

        `centroid(shape)` takes an array `shape` with the degrees of a joined shape, one for every speed in `SPEEDS` (0 to 100 %), and gives its centroid. Replace the two `...`, step 2 of the recipe: `weighted`, every speed times its degree, and the sum of `weighted` divided by the sum of `shape`.

        The check calls `centroid(shape_22)`, the fan's joined shape at 22 °C: about 63.83 must come back. Then five more: the shapes at 24, 12 and 26 °C, `MEDIUM` alone, and a shape that is 1 everywhere.
        """),
        L.task("Weigh every speed by its degree, and divide by the sum of the degrees."),
    ])
    return


@app.cell(hide_code=True)
def exercise_centroid():
    box_centroid = L.code_box("centroid", lines=3)
    box_centroid
    return (box_centroid,)


@app.cell(hide_code=True)
def check_centroid(box_centroid):
    result_centroid = L.check("centroid", box_centroid.value)
    result_centroid
    return (result_centroid,)


@app.cell(hide_code=True)
def hints_centroid():
    L.hints(
        "centroid",
        [
            "In the worked example, `top` added up every speed times its degree, and `bottom` added up the degrees. With arrays, both go in one line each.",
            "`shape * SPEEDS` multiplies two arrays position by position, and `.sum()` adds up all values of an array.",
            "`    weighted = shape * ___` and `    return weighted.sum() / ___.sum()`",
        ],
        why="`weighted = shape * SPEEDS` gives every speed times its degree, and `weighted.sum() / shape.sum()` divides their sum by the total weight: about 63.83 at 22 °C. `np.average(SPEEDS, weights=shape)` does the same in one go.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_mean_of_max():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The mean of maximum

        `mean_of_max(shape)` takes the same kind of array and gives the average of the speeds where `shape` is highest. Replace the two `...`: `top`, a boolean mask that is `True` where `shape` equals its maximum `shape.max()`, and the average of the speeds in `SPEEDS` where `top` is `True`.

        The check calls `mean_of_max(shape_22)`: 50.0 must come back, the middle of the top from 38 to 62 %. Then the same five shapes as in exercise 1.
        """),
        L.task("Pick the speeds where the shape is highest, and take their average."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mean_of_max():
    box_mean_of_max = L.code_box("mean_of_max", lines=3)
    box_mean_of_max
    return (box_mean_of_max,)


@app.cell(hide_code=True)
def check_mean_of_max(box_mean_of_max):
    result_mean_of_max = L.check("mean_of_max", box_mean_of_max.value)
    result_mean_of_max
    return (result_mean_of_max,)


@app.cell(hide_code=True)
def hints_mean_of_max():
    L.hints(
        "mean_of_max",
        [
            "In *Warm is vague: fuzzy sets*, `degrees > 1` made a boolean mask. Here the comparison is with the highest degree, `shape.max()`.",
            "`SPEEDS[top]` keeps only the speeds where `top` is `True`, and `.mean()` gives their average.",
            "`    top = shape == ___` and `    return SPEEDS[___].mean()`",
        ],
        why="`top = shape == shape.max()` is `True` at every speed of the highest part, and `SPEEDS[top].mean()` gives the middle of those speeds: 50.0 at 22 °C, for the top from 38 to 62 %.",
    )
    return


@app.cell(hide_code=True)
def text_jump():
    mo.md(r"""
    Your two functions disagree at 22 °C: 63.8 % against 50 %. At 24 °C the centroid moves on to 71.9 %, and the mean of maximum jumps to 90 %. Between the two temperatures, rule mild fires less and less, and rule warm more and more.

    ### Exercise 3. Why the jump?
    """)
    return


@app.cell(hide_code=True)
def choice_jump_cell():
    choice_jump = L.choice(
        "jump",
        question="From 22 °C to 24 °C, the centroid moves from 63.8 % to 71.9 %, and the mean of maximum jumps from 50 % to 90 %. Why does the mean of maximum jump?",
        options={
            "right": "The highest part moves from medium to fast",
            "rounding": "Rounding errors in the shape",
            "faster": "Warm air needs a much faster fan",
            "sum": "The mean of maximum adds up all degrees of the shape, and at 24 °C there are many more of them",
        },
        correct="right",
        why={
            "right": "At 22 °C medium's cut top (0.5) is higher than fast's (0.4); at 24 °C fast's top (0.6) is higher than medium's (0.25). The mean of maximum only sees the highest part, so it jumps from one top to the other; the centroid weighs every speed and moves smoothly.",
            "rounding": "The shapes are worked out exactly. Which part of the shape is highest at 22 °C, and which at 24 °C?",
            "faster": "Both methods get the same shape from the same rules. What does the mean of maximum look at, and what does the centroid look at?",
            "sum": "Adding up all degrees is what the centroid does. Which speeds does the mean of maximum use?",
        },
    )
    choice_jump
    return (choice_jump,)


@app.cell(hide_code=True)
def text_exercise_simulate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Simulate the room

        `simulate(controller, start, steps)` runs the room for `steps` steps from the temperature `start`, and gives the list `temps` of all temperatures, the start included. `controller` is a function such as `on_off` or `fuzzy_heater`: it takes a temperature and gives the power of the heater, from 0 to 100 %. `fuzzy_heater` runs the three rules of the heater and takes the centroid. The `for` loop `for k in range(steps)` runs once per step, and `power` is what `controller` says at the last temperature, `temps[-1]`. Replace the `...` with one line, step 4 of the recipe: add the next temperature to `temps`, the last temperature plus `LEAK` (0.1) times `OUTSIDE - temps[-1]`, plus `HEAT` (0.03) times `power`. `OUTSIDE` is 5.

        The check calls `simulate(on_off, 15, 3)`: `[15, 17.0, 18.8, 20.42]` must come back. Then five more: on-off from 22 °C, the fuzzy heater at 20 °C, a heater that always gives half power from 5 °C, no steps at all, and the fuzzy heater from 15 °C for 10 steps.
        """),
        L.task("Add the last temperature, the loss to the outside and the heat of this step, and append it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_simulate():
    box_simulate = L.code_box("simulate", lines=6)
    box_simulate
    return (box_simulate,)


@app.cell(hide_code=True)
def check_simulate(box_simulate):
    result_simulate = L.check("simulate", box_simulate.value)
    result_simulate
    return (result_simulate,)


@app.cell(hide_code=True)
def hints_simulate():
    L.hints(
        "simulate",
        [
            "From 15 °C with full power: 15 + 0.1 × (5 − 15) + 0.03 × 100 = 15 − 1 + 3 = 17. The middle part is negative while the room is warmer than the outside.",
            "`temps.append(x)` adds `x` to the end of the list `temps`, and `temps[-1]` is the last temperature so far.",
            "`        temps.append(temps[-1] + LEAK * (___ - temps[-1]) + HEAT * ___)`",
        ],
        why="`temps.append(temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power)` takes the last temperature, takes off a tenth of its difference with the outside, and adds 0.03 °C per percent of power. From 15 °C, on-off gives 17.0, 18.8 and 20.42 °C.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### The room in every weather

    Set the temperature outside and watch both controllers for 60 steps from 15 °C. Once your `centroid` passes its check, the fuzzy heater uses your own function.
    """)
    return


@app.cell(hide_code=True)
def explore_outside():
    explore_outside_slider = mo.ui.slider(steps=list(C.OUTSIDES), value=C.OUTSIDE, show_value=True,
                                          label="Outside (°C)")
    explore_outside_slider
    return (explore_outside_slider,)


@app.cell(hide_code=True)
def explore_picture(box_centroid, explore_outside_slider):
    mo.Html(C.explore_html(explore_outside_slider.value, L.lang, C.learner_fn("centroid", box_centroid.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    At 5 °C outside, the fuzzy room creeps up to 20 °C and stays there. At 0 °C it settles at 18.5 °C, at −5 °C at 17.0 °C, and at 15 °C at 23.0 °C: the rules give 50 % at 20 °C in every weather, and only at 5 °C outside does 50 % make up for what the room loses. The on-off room stays near 20 °C in every weather, but keeps swinging, from 17.7 to 20.2 °C at −5 °C. Real fuzzy controllers often add a second input, how fast the temperature changes, so their rules can see the room drift and push back.

    ### Fuzzy control in practice

    Fuzzy control became famous in Japan at the end of the 1980s. Since 1987 the subway of Sendai has started and braked its trains with fuzzy rules, and soon after, washing machines, rice cookers and video cameras with fuzzy control came onto the market. The rules are easy to read and to adjust, and need no exact formula of the machine. Many controllers today use exact formulas or learned models instead; fuzzy rules stay where an engineer wants to write knowledge down in words.

    ### Exercise 5. Why does on-off swing?
    """)
    return


@app.cell(hide_code=True)
def choice_swing_cell():
    choice_swing = L.choice(
        "swing",
        question="With 5 °C outside, why does the on-off room keep swinging between about 19.2 and 20.8 °C, while the fuzzy room stays at 20 °C?",
        options={
            "right": "Its power only jumps between 0 and 100 %",
            "outside": "It is colder outside than inside",
            "model": "The room loses heat too slowly",
            "target": "The on-off thermostat aims for 21 °C, a degree above the target, to keep the room safe",
        },
        correct="right",
        why={
            "right": "Just below 20 °C, full power shoots the room past 20 °C; just above 20 °C, no power lets it fall below 20 °C again. The fuzzy heater turns its power down smoothly as the room gets near 20 °C, and lands on the 50 % that holds it there.",
            "outside": "Both rooms have the same 5 °C outside. What do the two controllers do differently near 20 °C?",
            "model": "Both rooms lose heat the same way. What power does the on-off thermostat give just below 20 °C?",
            "target": "`on_off` switches at exactly 20 °C. Which powers can it give, and what does that do just below and just above 20 °C?",
        },
    )
    choice_swing
    return (choice_swing,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [If it is warm, the fan runs fast: fuzzy rules](/course/open/fuzzy-inference?lang=en) ended with Mamdani's shape; here the centroid and the mean of maximum turned it into one number, and three rules with a centroid kept a simulated room at 20 °C, more calmly than an on-off thermostat. This ends the fuzzy part of the course's basis. The next lesson, *Causes and clues in one picture: a Bayesian network*, goes back to probabilities: a picture of causes and clues that lets you reason from what you see to what you cannot see.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_jump, choice_swing, result_centroid, result_mean_of_max, result_simulate):
    L.wrap_up(result_centroid, result_mean_of_max, choice_jump, result_simulate, choice_swing)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
