# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson num-integers-floats. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("num-integers-floats", "en")
    C = L.checks   # the bits of a float32, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Exponents and logarithms](/course/open/math-exp-log?lang=en) and [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="What does `np.log2(8)` give?",
        options={
            "right": "`3.0`, since `2 ** 3` is 8",
            "half": "`4.0`, since 8 / 2 is 4",
            "power": "`256.0`, since `2 ** 8` is 256",
            "e": "`2.08`, the log of 8 with base e, which every log gives",
        },
        correct="right",
        why={
            "right": "`np.log2` asks which exponent of 2 gives the number: 2 × 2 × 2 = 8. In this lesson, such an exponent of 2 says how a float stores a number.",
            "half": "Halving 8 once gives 4, but the log asks how many times you multiply 2 by itself to reach 8. How many times is that? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "power": "`2 ** 8` raises 2 to the power 8: the other way round. Which exponent of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "e": "The log with base e is `np.log`; `np.log2` has base 2. Which exponent of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def quick_check_dtype():
    quick_dtype = L.choice(
        "quick-dtype",
        question="What is the dtype of `np.array([1, 2, 3.5])`?",
        options={
            "int": "`int64`, as most numbers are whole",
            "right": "`float64`, as one number is a float",
            "mixed": "`int64` for 1 and 2, and `float64` for 3.5: each number keeps its own type",
            "text": "`str`, as the numbers differ",
        },
        correct="right",
        why={
            "right": "All numbers of an array share one type, and one float makes them all floats. The 64 says how many bits each number takes: this lesson shows what those bits hold.",
            "int": "Most of the numbers are whole, but one is not. Can an array hold numbers of two types? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
            "mixed": "An array has one dtype for all its numbers. Which type can hold 1, 2 and 3.5 together? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
            "text": "Numbers of different sizes are still numbers. Which number type can hold all three? See [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en).",
        },
    )
    quick_dtype
    return (quick_dtype,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Everything a computer holds is bits: zeros and ones. A number gets a fixed number of them, often 32 or 64, and that has two consequences. An integer has a largest value, and a calculation that goes past it gives a wrong answer, often without a warning. A number with a fraction, such as 0.1, is almost never stored exactly: the computer holds the nearest number its bits can make.

    On 4 June 1996, the first Ariane 5 rocket broke up about 40 seconds after launch. Its guidance software turned a float of 64 bits, a value based on the rocket's horizontal speed, into an integer of 16 bits. The value was larger than 32,767, the largest such an integer can hold, the conversion failed, and the guidance stopped. Later lessons store the numbers of a model in 32, 16 or even 4 bits: how a number is stored then decides how large a model fits, and how far its results can be off.

    **An everyday example.** The odometer of an old car has six digits. After 999,999 kilometers it shows 000000 again: it has no room for a seventh digit. A calculator with eight digits shows 1 ÷ 3 as 0.3333333, and times 3 that gives 0.9999999, not 1. A computer does both: its integers roll over, and its fractions stop after a fixed number of digits, in base 2.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="A float32 is a float of 32 bits. You start at 0 and add 1, again and again, each time in float32. Where does the count get stuck, do you think?",
        options={
            "never": "Never: it keeps counting",
            "int": "At 2,147,483,647, like an integer of 32 bits",
            "right": "At about 17 million",
            "largest": "At about `3.4e38`, the largest number a float32 can hold, and only there",
        },
        reveal="**At 16,777,216, about 17 million.** Up to there, a float32 holds every whole number. From 16,777,216 on, the next float32 is 2 further: 16,777,216 + 1 falls halfway, and is rounded back to 16,777,216. The count stands still, without an error. The idea below shows why.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Integers.** A bit is a 0 or a 1. With 8 bits there are 2 × 2 × … × 2 = 256 different patterns, so an integer of 8 bits can take 256 values. NumPy's `int8` uses them for −128 to 127. The first bit says whether the number is negative: half of the patterns are negative numbers, and one of the other half is 0, so the positive side ends one earlier. `int16`, `int32` and `int64` work the same way with 16, 32 and 64 bits. A result past the largest value is an **integer overflow**: NumPy then wraps around to the other end, without an error, so 127 + 1 in `int8` gives −128. Python's own `int` grows as large as needed; the integers of NumPy do not.

        **Floats.** A float, a number in **floating point**, is stored like a number in scientific notation, with powers of 2 instead of 10: a sign, an exponent and a **mantissa**, as ±1.mantissa × 2 to the power exponent. 6 is 1.5 × 2²: exponent 2, mantissa .5. The exponent is the power of 2 at or below the number, and the mantissa holds the digits after the point, in base 2. The 1 before the point is always there, so only the bits after it are stored. **IEEE 754** is the standard that fixes those bits: a `float32` has 1 sign bit, 8 exponent bits and 23 mantissa bits, and a `float64`, Python's own float, has 1, 11 and 52.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A fixed number of digits.** The 23 mantissa bits of a float32 hold about 7 decimal digits, the 52 of a float64 about 16. Between 1 and 2, a float32 has 2²³ steps, so its numbers there lie 2 to the power −23 apart, about 0.00000012. Between 2 and 4, the same number of steps covers twice the length, so the gap is twice as large; each power of 2 higher, it doubles again. A number between two floats is rounded to the nearer one. Its error is then at most half a gap, and so always about the same small part of the number itself, whatever its size.

        **0.1 in bits.** 1/3 never ends in base 10: 0.3333…. In base 2, 0.1 never ends either: 0.000110011001100…, with 1100 over and over. A float64 cuts it off after 52 mantissa bits and stores 0.1000000000000000055511151231257827. Whole numbers, halves, quarters and eighths, such as 3, 0.5 or 0.375, fit exactly, as long as the bits suffice.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **integer overflow** | | a result past the largest or below the smallest value the bits of an integer can hold; NumPy then wraps around to the other end | `np.int8([127]) + 1` gives `[-128]` |
        | **floating point** | | storing a number as a sign, an exponent and a mantissa: ±1.mantissa × 2 to the power exponent; such a number is a float | `0.1`, `np.float32(0.1)` |
        | **mantissa** | | the bits after the point of 1.mantissa: the significant digits of a float | 23 bits in `float32`, 52 in `float64` |
        | **IEEE 754** | "I triple E seven five four" | the standard nearly every chip follows for floats, first published in 1985 | `float32`, `float64` |
        | `np.int8`, `np.float32` | | turn a number or a list into NumPy numbers of that type; a list becomes an array with that dtype | `np.int8([100, 120])` |
        """),
        L.watch_out("Never compare two floats with `==`: two ways to compute the same number can land on neighboring floats. `math.isclose(a, b)` asks whether two floats are equal up to a tiny difference."),
        L.watch_out("The 8 exponent bits of a float32 hold the exponent plus 127, so that a negative exponent needs no sign of its own: 01111011 is 123, and 123 − 127 = −4. The demo shows it for every number."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see how a number is stored, and how far off it can be:

    1. Choose the type: whole numbers between its lowest and its highest value go in an integer, all other numbers in a float.
    2. For an integer of n bits, count its patterns, 2 to the power n. Half of them are negative numbers; the rest are 0 and the positive numbers.
    3. For a float, find the exponent: the power of 2 at or below the number. The number is 1.something times 2 to that power.
    4. The gap to the next float is 2 to the power of the exponent minus the mantissa bits. The number is rounded to the nearer float, so it is off by at most half that gap.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    NumPy has a type for each number of bits. The cell adds 10 to three integers of 8 bits, adds 1 to the float32 16,777,216, and adds 0.1 and 0.2 in Python's own float. Run the cell.
    """)
    return


@app.cell
def example_numpy_bits():
    import numpy as np

    _small = np.int8([100, 120, 127])       # three integers of 8 bits: at most 127
    print(_small + 10)
    _big = np.float32(16_777_216)           # a float32: exponent 24, 23 mantissa bits
    print(_big + 1 == _big)                 # is the 1 still there?
    print(0.1 + 0.2)                        # Python's float is a float64
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    100 + 10 gives 110. 120 + 10 would be 130, past 127: it wraps around to −126, which is 130 − 256, and 127 + 10 gives −119 the same way. `True` says that 16,777,216 + 1 is still 16,777,216 in float32: the gap there is 2 to the power 24 − 23 = 2, and the 1 is rounded away. And `0.30000000000000004` is not a typo: where that 4 at the end comes from is the last question of this lesson.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_range():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The largest integer

        `int_range(bits)` gets the number of bits of an integer with a sign and gives back its lowest and its highest value, as a tuple. `lowest = -highest - 1` is already there: the negative side reaches one further. Replace the `...` so that `highest` is the largest value. The check calls `int_range(8)`: that should give `(-128, 127)`.
        """),
        L.task("Make `highest` the largest value an integer of `bits` bits can hold."),
    ])
    return


@app.cell(hide_code=True)
def exercise_range():
    box_range = L.code_box("range", lines=5)
    box_range
    return (box_range,)


@app.cell(hide_code=True)
def check_range(box_range):
    result_range = L.check("range", box_range.value)
    result_range
    return (result_range,)


@app.cell(hide_code=True)
def hints_range():
    L.hints(
        "range",
        [
            "`highest` is half of the patterns of `bits` bits, minus 1 for the 0. The first bit holds the sign, so `bits - 1` bits are left for the size: how many patterns do they make?",
            "With 8 bits: 7 bits for the size make 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128 patterns, and without the 0 the highest value is 127.",
            "`    highest = ___ - 1`",
        ],
        why="`highest = 2 ** (bits - 1) - 1`: the bits after the sign give 2 to the power `bits - 1` patterns, and one of them is 0. 8 bits hold −128 to 127, 16 bits −32,768 to 32,767, 32 bits −2,147,483,648 to 2,147,483,647.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The gap between two floats

        `gap(x, mantissa_bits)` gets a number `x` above 0 and the mantissa bits of a float type: 23 for float32, 52 for float64. It gives back the gap between `x` and the next float, `2 ** (exponent - mantissa_bits)`, as in step 4 of the recipe. Replace the `...` so that `exponent` is the exponent of `x`: the power of 2 at or below `x`, as a whole number. `math` and `numpy`, as `np`, are imported for you. The check calls `gap(16_777_216, 23)`: that should give `2`.
        """),
        L.task("Make `exponent` the power of 2 at or below `x`, as a whole number."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=8)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`np.log2` gives the exponent of 2 that makes a number, often with a fraction. `math.floor` rounds a fraction down to a whole number. `exponent` needs both, the one inside the other.",
            "For 3: `np.log2(3)` is 1.58, rounded down 1, and 2 to the power 1 is 2, the power of 2 at or below 3. For 0.1: −3.32, rounded down −4, and 2 to the power −4 is 0.0625.",
            "`    exponent = math.floor(___)`",
        ],
        why="`exponent = math.floor(np.log2(x))` finds the power of 2 at or below `x`. For 16,777,216 with 23 mantissa bits that is 24, and the gap is 2 to the power 1 = 2; for 1.0 with 52 bits, the gap is 2 to the power −52, about `2.2e-16`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_error():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How far a float32 is off

        `float32_errors(values)` gets an array `values` of float64 numbers; `numpy` is imported as `np`. `stored = np.float32(values)` holds the same numbers as float32. Replace the `...` so that the function gives back the error of each number as a part of the number itself: the stored number minus the number, divided by the number. The check calls `float32_errors(np.array([0.1, 1.5, 1000.1]))`: that should give about `[1.49e-08, 0, -2.44e-08]`.
        """),
        L.task("Make `float32_errors` give back the error of each number, as a part of that number."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error():
    box_error = L.code_box("error", lines=7)
    box_error
    return (box_error,)


@app.cell(hide_code=True)
def check_error(box_error):
    result_error = L.check("error", box_error.value)
    result_error
    return (result_error,)


@app.cell(hide_code=True)
def hints_error():
    L.hints(
        "error",
        [
            "The error of each number is `stored` minus `values`, and as a part of the number you divide that by `values`. Arrays do this for every number at once.",
            "For 0.1: the float32 holds 0.100000001490116, so the error is 0.000000001490116, and divided by 0.1 that is about `1.49e-08`.",
            "`    return ___ / values`",
        ],
        why="`return (stored - values) / values` gives the error of every number as a part of itself. For 0.1 that is `1.49e-08`, for 1.5 it is 0, because a half fits exactly, and no error of a float32 gets past 1 part in 16,777,216.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### A float32, bit by bit

    The 32 bits of a float32, as IEEE 754 sets them out: a filled box is a 1, an open box a 0. Under them, what the bits say. Choose a number.
    """)
    return


@app.cell(hide_code=True)
def demo_number():
    L.explore("number", "number", lambda _v: C.frame(_v, L.lang), start=0.1, values=C.DEMO_VALUES, role="",
              task="Go from 0.1 to 3e38: which numbers are stored exactly, and which are rounded?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    0.5, 3, 100 and 16,777,216 are stored exactly: halves and whole numbers fit in the mantissa. 0.1 is rounded, and 16,777,217 falls in a gap of 2 and becomes 16,777,216, with the same 32 bits. Within one power of 2, only the mantissa changes; the exponent goes up by one at each doubling.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sum():
    mo.md(r"""
    ### Exercise 4. Where the 4 comes from

    In the worked example, `0.1 + 0.2` gave `0.30000000000000004`, and `0.1 + 0.2 == 0.3` gives `False`. A float64 stores 0.1 as 0.1000000000000000055511, 0.2 as 0.2000000000000000111022, and 0.3 as 0.2999999999999999888978.
    """)
    return


@app.cell(hide_code=True)
def choice_sum_cell():
    choice_sum = L.choice(
        "sum",
        question="Why does `0.1 + 0.2` give `0.30000000000000004`?",
        options={
            "bug": "Python adds floats with an error that NumPy does not have",
            "right": "0.1 and 0.2 are both stored a little too large, and their sum is rounded to the float just above the float for 0.3",
            "digits": "A float64 keeps only 4 digits after the point, and the sum needs more",
            "integer": "Python first adds the two numbers as integers of 64 bits and then turns the result back into a float, which adds a 4 at the end each time",
        },
        correct="right",
        why={
            "right": "0.1 and 0.2 are each a tiny bit too large in float64, so their exact sum is 0.30000000000000001665. The nearest float to that is 0.30000000000000004441, one float above the one that stores 0.3. Hence the 4, and `False` for `==`.",
            "bug": "NumPy's float64 gives the same 0.30000000000000004: both follow IEEE 754. What happens to 0.1 and 0.2 before they are added?",
            "digits": "A float64 keeps about 16 digits, and the 4 is the 17th. What happens to 0.1 and 0.2 when they are stored?",
            "integer": "Floats are added as floats, with their exponents and mantissas. How are 0.1 and 0.2 stored, and how far are they off?",
        },
    )
    choice_sum
    return (choice_sum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [From lists to arrays: shape and dtype](/course/open/np-arrays?lang=en), the 64 in `int64` and `float64` was only a size; now you know what those bits hold. And the exponent of a float is the power of 2 of [Exponents and logarithms](/course/open/math-exp-log?lang=en), found with `np.log2`. Whatever a model computes, it computes in floats: each step is rounded, and an integer that counts can overflow. The next lesson is *How many bits per number: from FP32 to INT4*: what a model gains, and loses, when its numbers get fewer bits.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sum, result_error, result_gap, result_range):
    L.wrap_up(result_range, result_gap, result_error, choice_sum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
