# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson fuzzy-membership. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-membership", "en")
    C = L.checks   # the terms cold, mild and warm, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ramp():
    quick_ramp = L.choice(
        "quick-ramp",
        question="Warm climbs in a straight line from 0 at 18 °C to 1 at 28 °C. How warm is 26 °C?",
        options={
            "right": "0.8",
            "temp": "0.26",
            "edge": "1, because 26 °C is past the sharp edge of 25 °C",
            "half": "0.4",
        },
        correct="right",
        why={
            "right": "(26 − 18) / 10 = 0.8. This lesson draws such straight lines as the sides of other shapes, such as a triangle.",
            "temp": "The degree depends on how far 26 °C lies above 18 °C, not on 26 itself. How far is that, out of 10? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
            "edge": "A fuzzy set has no sharp edge: it reaches 1 only at 28 °C. Where on the straight line is 26 °C? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
            "half": "0.4 is the degree of 22 °C. What do you get for 26 °C with (t − 18) / 10? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
        },
    )
    quick_ramp
    return (quick_ramp,)


@app.cell(hide_code=True)
def quick_check_mask():
    quick_mask = L.choice(
        "quick-mask",
        question="`degrees = np.array([-0.4, 0.5, 1.3])`, and then `degrees[degrees > 1] = 1`. What is `degrees` now?",
        options={
            "right": "`array([-0.4,  0.5,  1. ])`",
            "both": "`array([0. , 0.5, 1. ])`",
            "all": "`array([1., 1., 1.])`",
            "error": "An error, because a comparison cannot stand between the square brackets of an array",
        },
        correct="right",
        why={
            "right": "Only the value above 1 changes; −0.4 needs a second boolean mask. This lesson works with degrees that already lie between 0 and 1.",
            "both": "The boolean mask `degrees > 1` is `True` for one value only. Which value is above 1? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
            "all": "A boolean mask on the left of `=` changes only the values where it is `True`. Where is `degrees > 1` true? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
            "error": "A comparison inside the square brackets is a boolean mask: it picks values. What does it pick here? See [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en).",
        },
    )
    quick_mask
    return (quick_mask,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    People do not describe temperature with one word. They say cold, mild or warm, and they bend those words: very warm, not cold, somewhat warm, warm and humid. A machine that follows rules such as "if it is very warm and not humid, open the window" needs all of that in numbers. One straight line for warm is not enough: mild rises and falls again, and "very" and "not" change a word. Fuzzy logic has a small toolkit for this: shapes for the words, and simple formulas for and, or, not and very. With them, a few words become a whole vocabulary that a computer can work with.

    **An everyday example.** At 22 °C, you would call the weather mild, and a bit warm. Both fit partly, at the same time. Is it very warm? Hardly. Is it not cold? Fully. Each of these words has its own degree, and each is worked out from the same temperature.
    """)
    return


@app.cell(hide_code=True)
def predict_very():
    guess_very = L.guess(
        "very",
        question="At 25 °C, warm is 0.7. How very warm is 25 °C, do you think?",
        options={
            "right": "Less than 0.7",
            "more": "More than 0.7",
            "same": "Exactly 0.7",
            "full": "1, because 25 °C is past the sharp edge of warm, so it surely counts as very warm",
        },
        reveal="**Less than 0.7.** With very as the square of the degree, 25 °C is very warm to degree 0.7 × 0.7 = 0.49. Very asks more of a temperature than warm does, so every degree between 0 and 1 gets smaller; only 0 and 1 stay as they are.",
    )
    guess_very
    return (guess_very,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **Shapes for words.** A **membership function** gives the degree of a fuzzy set for every value, drawn as a curve. Common shapes are a triangle, such as mild: 0 at 10 °C, 1 at 18 °C, 0 again at 26 °C, and a trapezoid, which has a flat top, such as cold or warm at the edges. A triangle has a rising side and a falling side, each a straight line; the degree is the lower of the two, and never below 0.

    **One variable, several words.** Temperature with the words cold, mild and warm is a **linguistic variable**: a quantity whose values are words, each with its own membership function. The words may overlap: 22 °C is mild to degree 0.5 and warm to degree 0.4 at the same time.

    **And, or, not.** For two degrees a and b, AND takes the minimum, min(a, b), or the product, a × b; both are a **t-norm**, a rule for AND that gives 1 only when both parts are 1. OR takes the maximum, max(a, b), and NOT takes 1 − a. For mild and warm at 22 °C: AND gives 0.4 with the minimum and 0.2 with the product, OR gives 0.5, and NOT mild gives 0.5.

    **Very and somewhat.** A **linguistic hedge** changes a word: very squares the degree, so warm 0.4 becomes very warm 0.16, and somewhat takes the square root, so warm 0.4 becomes somewhat warm 0.63. Very makes a word stricter, somewhat makes it looser, and 0 and 1 stay as they are.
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
    | **membership function** | the curve that gives the degree of a fuzzy set for every value | mild: a triangle from 10 °C over 18 °C to 26 °C |
    | **linguistic variable** | a quantity whose values are words, each with its own membership function | temperature: cold, mild, warm |
    | **t-norm** | a rule for AND on degrees that gives 1 only when both parts are 1 | the minimum, or the product |
    | **linguistic hedge** | a word such as very or somewhat that changes the degree of another word | very: the square |
    | `min(a, b)`, `max(a, b)` | the smaller and the larger of two numbers | `min(0.4, 0.5)` is 0.4 |
    | `degrees ** 2` | the square of every value of an array | `[0.4, 0.7]` becomes `[0.16, 0.49]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To give a linguistic variable its words, and to combine them:

    1. For a triangle with feet a and c and top b, the rising side is (x − a) / (b − a) and the falling side is (c − x) / (c − b).
    2. The degree is the lower of the two sides, and 0 where that lower side goes below 0.
    3. AND is the minimum of two degrees, or their product; OR is the maximum; NOT is 1 minus the degree.
    4. Very is the square of the degree, somewhat the square root.
    5. With a hedge and NOT together, the order matters: not very warm is NOT of very warm, 1 − warm².
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 3 of the recipe for four temperatures: cold (1 at 8 °C, 0 at 16 °C), mild as a triangle, cold and mild with the minimum, and not mild. Run the cell.
    """)
    return


@app.cell
def example_mild():
    for t in [12, 15, 18, 21]:
        cold = max(min((16 - t) / 8, 1), 0.0)   # 1 at 8 °C, 0 at 16 °C
        rising = (t - 10) / 8                   # mild: 0 at 10 °C, 1 at 18 °C
        falling = (26 - t) / 8                  # mild: 1 at 18 °C, 0 at 26 °C
        mild = max(min(rising, falling), 0.0)
        print(t, cold, mild, min(cold, mild), 1 - mild)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each line shows the temperature, cold, mild, cold and mild, and not mild. At 12 °C it is cold to degree 0.5 and mild to 0.25, so cold and mild is 0.25: never more than the weaker of the two. At 15 °C, mild has grown to 0.625 and cold shrunk to 0.125. At 18 °C mild is 1 and not mild 0; at 21 °C the falling side takes over, and mild is 0.625 again.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_triangle():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A triangle

        `triangle(x, a, b, c)` gives the degree of a triangle that is 0 at `a`, 1 at `b` and 0 at `c`, for a value `x`. The `return` line already takes the lower side and keeps it from going below 0. Replace the two `...`: `rising`, the side from `a` to `b`, and `falling`, the side from `b` to `c`, step 1 of the recipe.

        The check calls `triangle(14, 10, 18, 26)` and `triangle(22, 10, 18, 26)`: 0.5 should come back for both. Then seven more: the top, both feet, a value below and one above the triangle, and two values in a lopsided triangle from 0 over 5 to 6.
        """),
        L.task("Make the two sides of the triangle."),
    ])
    return


@app.cell(hide_code=True)
def exercise_triangle():
    box_triangle = L.code_box("triangle", lines=5)
    box_triangle
    return (box_triangle,)


@app.cell(hide_code=True)
def check_triangle(box_triangle):
    result_triangle = L.check("triangle", box_triangle.value)
    result_triangle
    return (result_triangle,)


@app.cell(hide_code=True)
def hints_triangle():
    L.hints(
        "triangle",
        [
            "In the worked example, mild had `rising = (t - 10) / 8` and `falling = (26 - t) / 8`, with a = 10, b = 18 and c = 26.",
            "The 8 in the rising side is the distance from `a` to `b`; the 8 in the falling side the distance from `b` to `c`. In a lopsided triangle they differ.",
            "`    rising = (x - a) / (___ - a)` and `    falling = (c - x) / (c - ___)`",
        ],
        why="`rising = (x - a) / (b - a)` is 0 at `a` and 1 at `b`, and `falling = (c - x) / (c - b)` is 1 at `b` and 0 at `c`. The lower of the two is the triangle: 0.5 at 14 °C and at 22 °C for mild.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_combine():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. And, or, not

        `combine(a, b)` gives four ways to combine two degrees `a` and `b`. Replace the four `...`: `and_min`, AND as the minimum; `and_product`, AND as the product; `or_max`, OR as the maximum; and `not_a`, NOT `a`, step 3 of the recipe.

        The check calls `combine(0.4, 0.5)`, warm and mild at 22 °C: `(0.4, 0.2, 0.5, 0.6)` should come back. Then five more: the two degrees the other way around, 0 and 1, 1 and 1, two equal degrees, and two far apart.
        """),
        L.task("Give the minimum, the product, the maximum and one minus a."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combine():
    box_combine = L.code_box("combine", lines=6)
    box_combine
    return (box_combine,)


@app.cell(hide_code=True)
def check_combine(box_combine):
    result_combine = L.check("combine", box_combine.value)
    result_combine
    return (result_combine,)


@app.cell(hide_code=True)
def hints_combine():
    L.hints(
        "combine",
        [
            "In the worked example, `min(cold, mild)` was cold AND mild, and `1 - mild` was NOT mild.",
            "The maximum works like the minimum, with `max`; the product is `a * b`.",
            "`    and_min = ___(a, b)`, `    or_max = ___(a, b)` and `    not_a = ___ - a`",
        ],
        why="`min(a, b)` and `a * b` are two t-norms: for 0.4 and 0.5 they give 0.4 and 0.2. `max(a, b)` gives 0.5, and `1 - a` gives 0.6. The product is never larger than the minimum.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_not_very():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Not very warm

        `not_very(degrees)` takes an array `degrees` of degrees, such as how warm some temperatures are, and gives how well "not very" fits each one. Replace the two `...`: `very`, the square of every degree, and the result, one minus `very`, steps 4 and 5 of the recipe.

        The check calls `not_very(np.array([0, 0.4, 0.7, 1]))`: an array with 1, 0.84, 0.51 and 0 should come back. Then four more: one degree, a table of two rows, two degrees of 1, and a small degree.
        """),
        L.task("Square every degree, then take one minus that."),
    ])
    return


@app.cell(hide_code=True)
def exercise_not_very():
    box_not_very = L.code_box("not_very", lines=3)
    box_not_very
    return (box_not_very,)


@app.cell(hide_code=True)
def check_not_very(box_not_very):
    result_not_very = L.check("not_very", box_not_very.value)
    result_not_very
    return (result_not_very,)


@app.cell(hide_code=True)
def hints_not_very():
    L.hints(
        "not_very",
        [
            "In the table of new words, `degrees ** 2` squares every value of an array at once.",
            "NOT is one minus the degree. Here it works on `very`, not on `degrees`.",
            "`    very = degrees ** ___` and `    return ___ - very`",
        ],
        why="`degrees ** 2` makes 0.4 into 0.16 and 0.7 into 0.49, and `1 - very` gives 0.84 and 0.51. The other order, `(1 - degrees) ** 2`, is very not warm: 0.36 and 0.09.",
    )
    return


@app.cell(hide_code=True)
def text_and():
    mo.md(r"""
    The product and the minimum agree when a degree is 0 or 1, and differ in between: for 0.4 and 0.5, 0.2 against 0.4. Which one to use is a choice of the designer; the minimum is the most common, and the product lets both parts count in the result.

    ### Exercise 4. A sensible AND
    """)
    return


@app.cell(hide_code=True)
def choice_and_cell():
    choice_and = L.choice(
        "pick_and",
        question="A rule needs \"warm AND humid\". It is warm to degree 0.4 and humid to degree 0.9. Which of these is a sensible fuzzy AND?",
        options={
            "right": "0.4, the minimum",
            "max": "0.9, the maximum",
            "sum": "1.3, the sum",
            "mean": "0.65, the average of the two degrees, halfway between them",
        },
        correct="right",
        why={
            "right": "Warm and humid can be no truer than its weaker part, warm at 0.4. The product, 0.36, is a sensible AND too; both are t-norms.",
            "max": "The maximum is OR: warm or humid. Can warm and humid be truer than warm alone?",
            "sum": "A degree goes from 0 to 1. Where would 1.3 fit?",
            "mean": "With the average, a statement that is fully true and one that is fully false give 0.5 together. Should true and false be half true?",
        },
    )
    choice_and
    return (choice_and,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Every word at one temperature

    Set a temperature, and look at how well every word and combination fits it: the three terms, very and somewhat warm, not very warm, and mild with warm. Once your `triangle`, `combine` and `not_very` pass their checks, the picture uses them.
    """)
    return


@app.cell(hide_code=True)
def explore_temp():
    explore_temp_slider = mo.ui.slider(steps=list(C.TEMPS), value=C.HERE, show_value=True, label="Temperature (°C)")
    explore_temp_slider
    return (explore_temp_slider,)


@app.cell(hide_code=True)
def explore_picture(box_combine, box_not_very, box_triangle, explore_temp_slider):
    mo.Html(C.explore_html(explore_temp_slider.value, L.lang, C.learner_fn("triangle", box_triangle.value),
                           C.learner_fn("combine", box_combine.value), C.learner_fn("not_very", box_not_very.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    At 22 °C, mild is 0.50 and warm 0.40, together 0.90. At 14 °C, cold is 0.25 and mild 0.50. At 30 °C, only warm fits, fully, and very warm and somewhat warm are 1 as well. The degrees of the three terms rarely add up to 1, and they do not have to.

    ### Membership functions in practice

    The shapes and formulas in this lesson are the building blocks of every fuzzy system. Designers pick the shape and the corners of each membership function by hand, from what experts say, or fit them to data. Triangles and trapezoids are popular because they are simple and quick to work out; smoother shapes, such as a bell curve, are used too. The next lesson puts words into rules: if it is warm, the fan runs fast.

    ### Exercise 5. Do degrees add up?
    """)
    return


@app.cell(hide_code=True)
def choice_sum_cell():
    choice_sum = L.choice(
        "add_up",
        question="At 22 °C, mild is 0.5 and warm is 0.4: together 0.9, not 1. Is that a problem?",
        options={
            "right": "No: degrees of different words need not add up to 1",
            "prob": "Yes: like probabilities, the degrees of all words must add up to 1",
            "cold": "Yes: the missing 0.1 must belong to cold",
            "luck": "No, but only because 22 °C happens to lie between the top of mild and the place where warm becomes 1",
        },
        correct="right",
        why={
            "right": "A degree says how well a word fits, and a temperature can fit two words partly, or one fully and another as well. Probabilities of outcomes that exclude each other add up to 1; degrees of membership do not have to.",
            "prob": "Probabilities share out one certainty over outcomes that exclude each other. Do mild and warm exclude each other at 22 °C?",
            "cold": "Cold is 0 from 16 °C on. Does 22 °C fit cold at all?",
            "luck": "At 30 °C, warm and very warm are both 1. Do the degrees add up to 1 there?",
        },
    )
    choice_sum
    return (choice_sum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Warm is vague: fuzzy sets](/course/open/fuzzy-sets?lang=en) gave one word a fuzzy set; here the word became one of several terms of a linguistic variable, each with its own membership function, such as the triangle of mild. With the minimum or the product for AND, the maximum for OR, 1 minus the degree for NOT, and the square and the square root for very and somewhat, a few words turn into a whole vocabulary. The next lesson, *If it is warm, the fan runs fast: fuzzy rules*, combines these words into rules that turn a temperature into an action.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_and, choice_sum, result_combine, result_not_very, result_triangle):
    L.wrap_up(result_triangle, result_combine, result_not_very, choice_and, choice_sum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
