# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson fuzzy-inference. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-inference", "en")
    C = L.checks   # the rules of the fan, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_and():
    quick_and = L.choice(
        "quick-and",
        question="Mild is 0.5 and warm is 0.4. What is mild AND warm, with the minimum as AND?",
        options={
            "right": "0.4",
            "max": "0.5",
            "sum": "0.9",
            "product": "0.2, the product, since AND in fuzzy logic always multiplies the two degrees",
        },
        correct="right",
        why={
            "right": "min(0.5, 0.4) = 0.4: never more than the weaker part. In this lesson, a rule with AND fires that strongly.",
            "max": "0.5 is the maximum, OR. Can mild and warm together be truer than warm alone? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
            "sum": "A degree goes from 0 to 1, and AND is never truer than its weakest part. Which of the two is the weaker? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
            "product": "The product is one t-norm, and the minimum is another; the question asks for the minimum. What is the smaller of 0.5 and 0.4? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
        },
    )
    quick_and
    return (quick_and,)


@app.cell(hide_code=True)
def quick_check_triangle():
    quick_triangle = L.choice(
        "quick-triangle",
        question="A triangle is 0 at 25, 1 at 50 and 0 again at 75. What is its degree at 70?",
        options={
            "right": "0.2",
            "wrong-way": "0.8",
            "rising": "1.8",
            "zero": "0, because 70 lies past the top of the triangle, and only the top counts",
        },
        correct="right",
        why={
            "right": "70 is on the falling side: (75 − 70) / (75 − 50) = 0.2. This lesson uses this triangle for the medium speed of a fan.",
            "wrong-way": "(70 − 50) / 25 = 0.8 measures from the top, and the falling side is 1 at the top. How far is 70 from the foot at 75? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
            "rising": "1.8 is the rising side, (70 − 25) / 25, and the degree is the lower of the two sides. What does the falling side give? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
            "zero": "The triangle only reaches 0 at its foot, 75. Where between the top and the foot does 70 lie? See [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en).",
        },
    )
    quick_triangle
    return (quick_triangle,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many machines are run by rules of thumb. An experienced operator knows that a warm room needs a fast fan and a mild one a medium fan, but no formula for the exact speed. Fuzzy rules let an engineer write such knowledge down in words, and let a machine follow it smoothly: not a jump from medium to fast at one temperature, but a speed that grows as the rules for mild and warm share the work. This is how fuzzy logic runs fans, washing machines, cameras and trains.

    **An everyday example.** When a room gets warmer, you turn the fan up a little, and then a little more. You never worked out a speed: you followed rules such as "if it is warm, the fan runs fast", and on a day that is a bit mild and a bit warm, you ended up somewhere in between.
    """)
    return


@app.cell(hide_code=True)
def predict_speed():
    guess_speed = L.guess(
        "speed",
        question="At 22 °C, the rule \"if mild, then medium (50 %)\" fires with 0.5, and \"if warm, then fast (90 %)\" with 0.4. What speed do you expect?",
        options={
            "right": "Between 50 % and 90 %, a bit nearer to 50 %",
            "half": "Exactly 70 %, halfway",
            "fast": "90 %, because it is warm",
            "strongest": "50 %, because only the rule that fires hardest decides the speed of the fan",
        },
        reveal="**Between 50 % and 90 %, a bit nearer to 50 %.** Weigh each rule's speed by how strongly the rule fires: (0.5 × 50 + 0.4 × 90) / (0.5 + 0.4) = 61 / 0.9, about 67.8 %. Both rules count, and the one that fires harder pulls harder. That is Sugeno inference, one of the two methods of this lesson.",
    )
    guess_speed
    return (guess_speed,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Rules with words.** A **fuzzy rule** has the form if condition, then conclusion, with fuzzy sets on both sides: if the temperature is warm, then the speed is fast. The fan has three rules: if cold, then slow; if mild, then medium; if warm, then fast. Cold, mild and warm are the terms of the temperature from the lesson before. The output sets lie over the speed from 0 to 100 %: slow falls from 1 at 0 % to 0 at 50 %, medium is a triangle from 25 % over 50 % to 75 %, and fast climbs from 0 at 50 % to 1 at 100 %.

    **A rule fires partly.** A rule fires as strongly as its condition holds. At 22 °C the rule for cold fires with 0, the rule for mild with 0.5 and the rule for warm with 0.4. A condition with AND, such as warm and humid, takes the minimum of its parts.

    **Mamdani: cut and join.** In **Mamdani inference**, every rule cuts its output set off at the height it fires with: medium gets a flat top at 0.5, fast one at 0.4, and slow disappears. The cut sets are then joined with the maximum, speed by speed, as with OR. The answer is a shape: how well every speed fits. Ebrahim Mamdani and Sedrak Assilian used rules like these in 1975 to control a small steam engine.

    **Sugeno: a number per rule.** In **Sugeno inference**, every rule gives a number, here a speed: 10 % for cold, 50 % for mild and 90 % for warm. The answer is the average of these speeds, weighted by how strongly each rule fires: at 22 °C, (0 × 10 + 0.5 × 50 + 0.4 × 90) / (0 + 0.5 + 0.4) = 61 / 0.9, about 67.8 %. A rule may also give a formula, such as a speed worked out from the temperature; Tomohiro Takagi and Michio Sugeno described such rules in 1985.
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
    | **fuzzy rule** | an if-then rule with fuzzy sets in its condition and its conclusion | if warm, then fast |
    | **Mamdani inference** | every rule cuts its output set off at how strongly it fires, and the cut sets are joined with the maximum | medium cut off at 0.5 |
    | **Sugeno inference** | every rule gives a number, and the answer is their average weighted by how strongly each rule fires | 61 / 0.9, about 67.8 % |
    | `np.maximum(a, b)` | the larger of two arrays at every position | `np.maximum(np.array([0.2, 0.5]), np.array([0.4, 0.1]))` gives `[0.4, 0.5]` |
    | `a.sum()` | the sum of all values of an array | `np.array([0, 0.5, 0.4]).sum()` is 0.9 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how fuzzy rules turn a temperature into a speed:

    1. Work out how strongly every rule fires: the degree of its condition at the temperature, with the minimum for AND.
    2. Mamdani: cut every output set off at that height; every degree above it becomes it.
    3. Join the cut sets with the maximum, speed by speed: that shape is the answer.
    4. Sugeno: multiply the number of every rule by how strongly the rule fires, add these up, and divide by the sum of the strengths.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 3 of the recipe by hand, at 22 °C and for four speeds: the degree of each output set, each one cut off at its rule, and the three joined with the maximum. Run the cell.
    """)
    return


@app.cell
def example_mamdani():
    cold, mild, warm = 0.0, 0.5, 0.4   # how strongly the three rules fire at 22 °C
    for s in [30, 50, 70, 90]:
        slow = max(min((50 - s) / 50, 1), 0.0)
        medium = max(min((s - 25) / 25, (75 - s) / 25), 0.0)
        fast = max(min((s - 50) / 50, 1), 0.0)
        joined = max(min(slow, cold), min(medium, mild), min(fast, warm))
        print(s, slow, medium, fast, joined)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each line shows the speed, the degrees of slow, medium and fast, and the joined shape. At 30 %, medium is 0.2, below its cut at 0.5, so it stays 0.2. At 50 %, medium is 1 and is cut off at 0.5. At 70 %, medium gives 0.2 and fast 0.4: the maximum keeps 0.4. At 90 %, fast is 0.8 and is cut off at 0.4.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cut():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Cut a set off

        `cut(shape, strength)` takes an array `shape` with the degrees of an output set, one for every speed in `SPEEDS` (0 to 100 %), and gives the set cut off at the height `strength`. `cut_shape` starts as a copy, so the course's set stays as it is. Replace the `...` with one line, step 2 of the recipe: every degree of `cut_shape` above `strength` becomes `strength`.

        The check calls `cut(MEDIUM, 0.5)`, medium at 22 °C: medium with a flat top at 0.5 must come back. Then five more: fast at 0.4, slow at 0 and at 1, four degrees, and a table of two rows.
        """),
        L.task("Set every degree above the height of the cut to that height."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cut():
    box_cut = L.code_box("cut", lines=4)
    box_cut
    return (box_cut,)


@app.cell(hide_code=True)
def check_cut(box_cut):
    result_cut = L.check("cut", box_cut.value)
    result_cut
    return (result_cut,)


@app.cell(hide_code=True)
def hints_cut():
    L.hints(
        "cut",
        [
            "In *Warm is vague: fuzzy sets*, `degrees[degrees > 1] = 1` set every degree above 1 to 1.",
            "Here the height is not 1 but `strength`, and the array is `cut_shape`.",
            "`    cut_shape[cut_shape > ___] = ___`",
        ],
        why="`cut_shape[cut_shape > strength] = strength` picks every degree above `strength` with a boolean mask and sets it to `strength`; the degrees below stay as they are. `np.minimum(shape, strength)` does the same in one go.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_join():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Join the cut sets

        `join(cuts)` takes a list `cuts` of cut sets and joins them with the maximum, speed by speed. `joined = np.zeros_like(cuts[0])` starts as an array of zeros with the shape of the first cut set, and the `for` loop goes through `cuts`, one `cut_set` at a time. Replace the `...`, step 3 of the recipe: the larger of `joined` and `cut_set` at every speed.

        The check calls `join(cuts_22)`, the three cut sets at 22 °C: a shape with 0.5 at 50 %, 0.4 at 70 % and 0.4 at 90 % must come back. Then five more: the cut sets at 12 °C and at 20 °C, one set alone, three short arrays, and two tables of two rows.
        """),
        L.task("Keep the larger of the two degrees at every speed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_join():
    box_join = L.code_box("join", lines=5)
    box_join
    return (box_join,)


@app.cell(hide_code=True)
def check_join(box_join):
    result_join = L.check("join", box_join.value)
    result_join
    return (result_join,)


@app.cell(hide_code=True)
def hints_join():
    L.hints(
        "join",
        [
            "In the worked example, `max(...)` kept the largest of the three cut degrees at one speed. Here a whole array of speeds goes at once.",
            "The table of new words has a function that gives the larger of two arrays at every position.",
            "`        joined = np.___(joined, cut_set)`",
        ],
        why="`np.maximum(joined, cut_set)` keeps, at every speed, the larger of what `joined` had and the degree of `cut_set`. After the loop, `joined` holds the largest degree of all cut sets: the maximum, as for OR.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sugeno():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Sugeno's speed

        `sugeno(strengths, speeds)` takes an array `strengths` with how strongly every rule fires and an array `speeds` with the speed each rule gives, and gives Sugeno's answer. Replace the two `...`, step 4 of the recipe: `weighted`, every speed times its strength, and the sum of `weighted` divided by the sum of `strengths`.

        The check calls `sugeno(np.array([0, 0.5, 0.4]), np.array([10, 50, 90]))`, the fan at 22 °C: about 67.78 must come back. Then five more: only cold, 14 °C, only warm, three equal strengths, and two rules with 0 and 100 %.
        """),
        L.task("Weigh every speed by its strength, and divide by the sum of the strengths."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sugeno():
    box_sugeno = L.code_box("sugeno", lines=3)
    box_sugeno
    return (box_sugeno,)


@app.cell(hide_code=True)
def check_sugeno(box_sugeno):
    result_sugeno = L.check("sugeno", box_sugeno.value)
    result_sugeno
    return (result_sugeno,)


@app.cell(hide_code=True)
def hints_sugeno():
    L.hints(
        "sugeno",
        [
            "In the idea, (0 × 10 + 0.5 × 50 + 0.4 × 90) / (0 + 0.5 + 0.4) gave 61 / 0.9. The top is the sum of the weighted speeds, the bottom the sum of the strengths.",
            "`strengths * speeds` multiplies two arrays position by position, and `.sum()` adds up all values of an array.",
            "`    weighted = strengths * ___` and `    return weighted.sum() / ___.sum()`",
        ],
        why="`weighted = strengths * speeds` gives every rule's speed times its strength, and `weighted.sum() / strengths.sum()` divides their sum by the total weight: 61 / 0.9, about 67.78 at 22 °C.",
    )
    return


@app.cell(hide_code=True)
def text_fire():
    mo.md(r"""
    A rule with two conditions fires as strongly as its condition holds, and a condition with AND holds as much as the weaker of its parts, with the minimum as t-norm. Then it cuts its output set off at that height, or weighs its number by it, like any other rule.

    ### Exercise 4. A rule with AND
    """)
    return


@app.cell(hide_code=True)
def choice_fire_and_cell():
    choice_fire_and = L.choice(
        "fire_and",
        question="A rule says: if warm AND humid, then fast. Warm is 0.7 and humid is 0.4. With the minimum as AND, how strongly does the rule fire?",
        options={
            "right": "0.4",
            "warm": "0.7",
            "sum": "1.1",
            "full": "1, because both parts of the condition hold at least a little, and that is enough for a rule",
        },
        correct="right",
        why={
            "right": "The condition holds as much as its weaker part: min(0.7, 0.4) = 0.4. With Mamdani the rule cuts fast off at 0.4; with Sugeno it weighs its speed by 0.4.",
            "warm": "0.7 is warm alone. Can warm and humid together hold more than humid?",
            "sum": "A degree goes from 0 to 1. Where would 1.1 fit?",
            "full": "A fuzzy rule fires partly, as strongly as its condition holds. How much does warm and humid hold?",
        },
    )
    choice_fire_and
    return (choice_fire_and,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### The fan at every temperature

    Set a temperature and watch the three rules at work: on top, how strongly each rule fires; below, Mamdani's joined shape and Sugeno's speed as a dashed line. Once your `cut`, `join` and `sugeno` pass their checks, the picture uses your own functions.
    """)
    return


@app.cell(hide_code=True)
def explore_temp():
    explore_temp_slider = mo.ui.slider(steps=list(C.TEMPS), value=C.HERE, show_value=True, label="Temperature (°C)")
    explore_temp_slider
    return (explore_temp_slider,)


@app.cell(hide_code=True)
def explore_picture(box_cut, box_join, box_sugeno, explore_temp_slider):
    mo.Html(C.explore_html(explore_temp_slider.value, L.lang, C.learner_fn("cut", box_cut.value),
                           C.learner_fn("join", box_join.value), C.learner_fn("sugeno", box_sugeno.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    From 16 °C to 18 °C only the rule for mild fires, and Sugeno says 50 %. Between 18 °C and 26 °C the rules for mild and warm share the work, and Sugeno's speed climbs from 50 % to 90 %: at 20 °C it is 58.4 %, at 24 °C 78.2 %. Mamdani's answer stays a shape, and a machine needs one number: the next lesson turns the shape into one.

    ### Fuzzy rules in practice

    Fuzzy rules let an engineer write down what an experienced operator knows, in words. Mamdani's method keeps the rules easy to read, because the conclusions are words too. Sugeno's method is quicker to work out and gives a number at once, and its numbers or formulas can also be fitted to measurements. Both work the same way for rules with two or more inputs, such as temperature and humidity: every rule fires as strongly as its whole condition holds.

    ### Exercise 5. Mamdani or Sugeno?
    """)
    return


@app.cell(hide_code=True)
def choice_compare_cell():
    choice_compare = L.choice(
        "compare",
        question="At 22 °C, what does each method give?",
        options={
            "right": "Mamdani a shape over all speeds, Sugeno one speed",
            "both": "Both one speed, 67.8 %",
            "shape": "Both a shape over all speeds",
            "swap": "Mamdani one speed, where the joined shape is highest, and Sugeno a shape made of the speeds of the rules",
        },
        correct="right",
        why={
            "right": "Mamdani's answer is the joined shape: how well every speed fits. Sugeno's answer is a weighted average, one number. The next lesson turns Mamdani's shape into one number too.",
            "both": "Mamdani joins cut sets with the maximum. Is the result one number, or a degree for every speed?",
            "shape": "Sugeno's rules each give a number, and the answer is their weighted average. Is that a shape?",
            "swap": "Which method cuts and joins sets, and which one averages numbers?",
        },
    )
    choice_compare
    return (choice_compare,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Very warm and not cold: membership functions and hedges](/course/open/fuzzy-membership?lang=en) gave words shapes and combined degrees with AND, OR and NOT; here those pieces became rules. A rule fires as strongly as its condition holds; Mamdani cuts and joins output sets into a shape, and Sugeno averages the numbers of the rules. The next lesson, *One number out: defuzzification and a fuzzy controller*, turns Mamdani's shape into one speed and puts the rules to work in a simulated room.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_compare, choice_fire_and, result_cut, result_join, result_sugeno):
    L.wrap_up(result_cut, result_join, result_sugeno, choice_fire_and, choice_compare)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
