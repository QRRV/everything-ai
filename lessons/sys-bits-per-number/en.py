# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-bits-per-number. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-bits-per-number", "en")
    C = L.checks   # the formats, the course's MLP, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en) and [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mantissa():
    quick_mantissa = L.choice(
        "quick-mantissa",
        question="A float32 has 8 exponent bits and 23 mantissa bits. What do the 23 mantissa bits decide?",
        options={
            "right": "How close two neighboring float32 numbers lie",
            "largest": "How large a float32 can get",
            "sign": "Whether a float32 is negative or positive",
            "count": "How many float32 numbers fit in the memory of a GPU at the same time",
        },
        correct="right",
        why={
            "right": "The mantissa holds the digits after the point: 23 bits give steps of 1 part in 8.4 million between 1 and 2, about 7 digits. In this lesson, formats with fewer mantissa bits take bigger steps.",
            "largest": "How large a float can get depends on the highest power of 2 it can write. Which part of the bits holds that power? See [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en).",
            "sign": "One bit of the 32 holds the sign. What do the 23 bits after the exponent hold? See [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en).",
            "count": "How many numbers fit depends on the memory and on the bytes per number, 4 for every float32. What do the 23 bits inside one number decide? See [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en).",
        },
    )
    quick_mantissa
    return (quick_mantissa,)


@app.cell(hide_code=True)
def quick_check_read():
    quick_read = L.choice(
        "quick-read",
        question="Reading a model of 16 GB from the HBM of an H100 takes about 4.8 ms. Stored in half the bytes, how long does reading it take?",
        options={
            "same": "Still 4.8 ms: the bandwidth stays the same",
            "right": "About 2.4 ms: half the bytes take half the time",
            "double": "About 9.6 ms, as each number has to be unpacked",
            "quarter": "About 1.2 ms, a quarter: the bytes halve, and the HBM reads twice as fast",
        },
        correct="right",
        why={
            "right": "Reading time is the bytes divided by the bandwidth: 8 GB at 3.35 TB/s is about 2.4 ms. Fewer bits per number make a model faster to read, not only smaller.",
            "same": "The bandwidth stays 3.35 TB/s, but the bytes to read halve. What is 8 GB divided by 3.35 TB/s? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
            "double": "Unpacking happens close to the cores, and the reading from HBM is what takes the time. How long do half the bytes take? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
            "quarter": "The HBM reads at the same 3.35 TB/s, whatever the format. How long do half the bytes take then? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
        },
    )
    quick_read
    return (quick_read,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The numbers of a model take memory, and reading them takes time. A model of 8 billion parameters takes 32 GB in FP32, 4 bytes per number: more than most GPUs hold. With 16 bits per number it takes 16 GB, with 4 bits 4 GB, small enough for a laptop. And in [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en), half the bytes took half the time to read. So fewer bits make a model smaller and faster at once. The price: each number is rounded more coarsely, and a number past the largest one a format holds no longer fits. This lesson weighs that price on a real model, the MLP of [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).

    **An everyday example.** A weather forecast says 21 degrees, not 21.37: for choosing a coat, two digits are enough, and the forecast is quicker to read. A thermometer that only goes up to 50 degrees is fine for the weather, but useless in an oven. A number format makes both choices: how many digits a number keeps, and how far the numbers reach.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="The course's MLP for the handwritten digits reads 929 of its 1,000 test digits right, with every weight in FP32. Each weight is then stored in 4 bits instead of 32. How many test digits does it read right now, do you think?",
        options={
            "chance": "About 100: no better than guessing",
            "half": "About 500: half of the patterns are lost",
            "right": "Still about 925",
            "more": "More than 929: rounding the weights removes noise, so the MLP gets better",
        },
        reveal="**926, three fewer than in FP32.** An eighth of the memory costs 3 of the 1,000 digits. The idea below shows how 4 bits can hold a weight at all: as a whole number from −7 to 7, times one scale for the whole layer.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two things a format decides.** A float splits its bits into a sign, an exponent and a mantissa, as in [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en). The exponent bits set the **number range**: how large and how small a number can get and still fit. The mantissa bits set the **numerical precision**: how close two neighboring numbers lie, and so how many digits a number keeps. A format with fewer bits has to give up some of one or the other.

        **Four float formats.** **FP32** is the float32 you know: 1 sign bit, 8 exponent bits and 23 mantissa bits, about 7 digits, up to 3.4 × 10<sup>38</sup>. PyTorch uses it unless you choose another format. **FP16** has 1, 5 and 10 bits: about 3 digits, but its 5 exponent bits stop at 65,504, so 300 × 300 no longer fits, and a tiny number such as 1e-8 becomes 0. **BF16**, the brain float of Google Brain, keeps the 8 exponent bits of FP32 and so its range, with only 7 mantissa bits: about 2 digits. Large models are mostly trained in BF16. **TF32** has 1, 8 and 10 bits: NVIDIA GPUs since the A100 (2020) use it inside a matrix multiplication of FP32 tensors, with the range of FP32 and the steps of FP16, while the tensors stay FP32 in memory.

        **Whole numbers with a scale.** **INT8** and **INT4** store no exponent at all. Each weight of a layer becomes a whole number, from −127 to 127 in INT8 or from −7 to 7 in INT4, and the layer keeps one **scale**, a single float: the weight is about that whole number times the scale. The scale is chosen so that the weight furthest from 0 lands on 127 or 7; every other weight is divided by the scale and rounded to the nearest whole number. Turning weights into small whole numbers this way is called quantization; a later lesson goes into it. Two INT4 numbers fit in one byte.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the MLP takes.** The MLP has 50,890 numbers: 50,816 weights and 74 biases. In FP32 they take 203.6 KB, in BF16 or FP16 101.8 KB. In INT8 the weights take 50.8 KB, and with the biases and the two scales in FP32 the MLP takes 51.1 KB; in INT4 25.7 KB, an eighth.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **number range** | | how large and how small a number of a format can get; set by its exponent bits | |
        | **numerical precision** | | how close two neighboring numbers of a format lie, and so how many digits a number keeps; set by its mantissa bits | |
        | **FP32** | "F P thirty-two" | a float of 32 bits: 1, 8 and 23; the format PyTorch uses unless you choose another | `torch.float32` |
        | **FP16** | "F P sixteen" | a float of 16 bits with 5 exponent bits: about 3 digits, up to 65,504 | `torch.float16` |
        | **BF16** | "B F sixteen" | a float of 16 bits with the 8 exponent bits of FP32: its range, with about 2 digits | `torch.bfloat16` |
        | **TF32** | "T F thirty-two" | 1, 8 and 10 bits: what NVIDIA GPUs since the A100 use inside a matrix multiplication of FP32 tensors | `torch.set_float32_matmul_precision("high")` |
        | **INT8**, **INT4** | "int eight", "int four" | a weight as a whole number from −127 to 127, or from −7 to 7, times one scale for the whole layer | `torch.int8` |
        | `x.dtype`, `x.to(torch.bfloat16)` | | the format of the tensor `x`, and a copy of `x` in another format | `x.to(torch.float16)` |
        | `x.element_size()` | | the bytes of one number of the tensor `x` | `2` in FP16 |
        """),
        L.watch_out("FP16 overflows without a warning: a value past 65,504 becomes `inf`, and so does every result computed from it, while `inf - inf` gives `nan`, not a number. Where the GPU supports BF16, a model in 16 bits is safer in BF16."),
        L.watch_out("The biases and the scales stay in FP32: they are few, so they cost little memory, and they keep their digits. INT4 is therefore a little more than 4 bits per number for the whole model."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose how many bits per number a model gets:

    1. Count the numbers of the model and multiply by the bits per number, divided by 8: that gives the bytes.
    2. For computing and training, choose a float format: BF16 when values can get large, FP16 when they stay well below 65,504 and need the extra digit.
    3. For an integer format, find the scale of each layer: the distance of the weight furthest from 0, divided by 127 for INT8 or 7 for INT4.
    4. Store each weight as the nearest whole number times that scale, and measure what the model still gets right.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    PyTorch stores every tensor in a format, its dtype. The cell stores three numbers in FP32, FP16 and BF16, and prints for each format the bytes per number with `element_size()`, the numbers as they were stored, and the first number times itself. Run the cell.
    """)
    return


@app.cell
def example_formats():
    import torch

    _x = torch.tensor([300.0, 1 / 3, 1e-8])          # three numbers, in FP32
    for _fmt in (torch.float32, torch.float16, torch.bfloat16):
        _small = _x.to(_fmt)                          # the same numbers in another format
        print(_fmt, _small.element_size(), _small.tolist(), (_small[0] * _small[0]).item())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `element_size()` gives 4 bytes per number in FP32 and 2 in both 16-bit formats. 300 fits exactly in all three. 1/3 keeps 7 digits in FP32, and FP16, with 10 mantissa bits, comes closer to it than BF16 with 7: 0.33325 against 0.33398. 1e-8 lies below the range of FP16 and becomes `0.0`, while BF16 still holds it. And 300 × 300 = 90,000 is past 65,504: FP16 gives `inf`, and BF16 gives 90,112, the nearest number its 7 mantissa bits can make.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_largest():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The largest number of a format

        `largest(exponent_bits, mantissa_bits)` gives the largest number a float format can hold. The `return` line is there: with every mantissa bit a 1, the number is just under 2, `2 - 2 ** -mantissa_bits`, times 2 to the power of the highest exponent, `top`. The exponent bits hold the exponent plus a fixed offset, 127 for the 8 bits of FP32, so that a negative exponent needs no sign of its own. The pattern of all ones is kept for `inf`, which makes the highest exponent equal to that offset: 127 for FP32, 15 for the 5 bits of FP16. Replace the `...` so that `top` is the highest exponent for `exponent_bits` bits. The check calls `largest(5, 10)`, for FP16: that should give `65504`.
        """),
        L.task("Make `top` the highest exponent of a format with `exponent_bits` exponent bits."),
    ])
    return


@app.cell(hide_code=True)
def exercise_largest():
    box_largest = L.code_box("largest", lines=4)
    box_largest
    return (box_largest,)


@app.cell(hide_code=True)
def check_largest(box_largest):
    result_largest = L.check("largest", box_largest.value)
    result_largest
    return (result_largest,)


@app.cell(hide_code=True)
def hints_largest():
    L.hints(
        "largest",
        [
            "`top` is the offset: 127 for 8 exponent bits and 15 for 5. Each is 1 less than a power of 2: which power, for `exponent_bits` bits?",
            "127 = 2 × 2 × 2 × 2 × 2 × 2 × 2 − 1: 2 to the power 7, minus 1, and 7 = 8 − 1. And 15 is 2 to the power 4, minus 1, with 4 = 5 − 1.",
            "`    top = ___ - 1`",
        ],
        why="`top = 2 ** (exponent_bits - 1) - 1`: half the patterns of the exponent bits, minus 1, as for the largest integer in *How a computer stores a number: integers and floats*. FP16 reaches 65,504, BF16 about `3.39e38` and FP32 about `3.40e38`: the same 8 exponent bits, so almost the same reach.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_scale():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One scale for a layer

        `scale_of(w, bits)` gets a tensor `w` with the weights of a layer and a number of bits, and gives back the scale of that layer in an integer format. `top`, the largest whole number of the format, is there: 127 for 8 bits, 7 for 4 bits. Replace the `...` so that the function gives back the scale: the distance to 0 of the weight furthest from 0, divided by `top`. The check calls `scale_of(torch.tensor([0.5, -1.25, 0.75, 1.0]), 8)`: that should give about `0.009843`.
        """),
        L.task("Make `scale_of` give back the largest distance of a weight to 0, divided by `top`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scale():
    box_scale = L.code_box("scale", lines=4)
    box_scale
    return (box_scale,)


@app.cell(hide_code=True)
def check_scale(box_scale):
    result_scale = L.check("scale", box_scale.value)
    result_scale
    return (result_scale,)


@app.cell(hide_code=True)
def hints_scale():
    L.hints(
        "scale",
        [
            "`w.abs()` gives each weight its distance to 0, and the method `max()` of a tensor gives its largest number. Divide that by `top`.",
            "For the four weights, −1.25 lies furthest from 0, at 1.25, and 1.25 / 127 is about 0.009843. With that scale, −1.25 becomes −127, and 1.0 becomes 1.0 / 0.009843 = 101.6, rounded 102.",
            "`    return ___ / top`",
        ],
        why="`return w.abs().max() / top` gives the scale. For the hidden layer of the course's MLP in INT4 it is 0.049: the weight furthest from 0, at 0.34, lands on 7, and every weight closer to 0 than 0.024, half a step, becomes 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stored():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A number in 16 bits

        `stored(x, dtype)` gets a tensor `x` in FP32 and a format `dtype`, such as `torch.float16` or `torch.bfloat16`, and gives back what the numbers of `x` become when they are stored in that format. Replace the `...` so that `small` holds the numbers of `x` in the format `dtype`; the `return` line turns `small` back into FP32 with `.to(torch.float32)`, so that you can compare. `torch` is imported. The check calls `stored(torch.tensor([300.0, 1 / 3, 1e-8]), torch.float16)`: that should give `[300, 0.33325, 0]`.
        """),
        L.task("Make `small` hold the numbers of `x` in the format `dtype`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stored():
    box_stored = L.code_box("stored", lines=7)
    box_stored
    return (box_stored,)


@app.cell(hide_code=True)
def check_stored(box_stored):
    result_stored = L.check("stored", box_stored.value)
    result_stored
    return (result_stored,)


@app.cell(hide_code=True)
def hints_stored():
    L.hints(
        "stored",
        [
            "`small` should be a copy of `x` in another format. Every tensor has the method `to`: `x.to(torch.float16)` gives a copy of `x` in FP16, and here the format is in `dtype`.",
            "In FP16, 1/3 then becomes 0.33325 and 1e-8 becomes 0; in BF16, 0.33398 and `1.0012e-08`.",
            "`    small = x.___`",
        ],
        why="`small = x.to(dtype)` stores the numbers in the format `dtype`. In FP16, 70,000 becomes `inf` and 1e-8 becomes 0; BF16 keeps both, with fewer digits.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### The MLP in fewer bits

    The MLP of [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en), trained the same way as there, stored in eight formats: FP32, BF16, and the integer formats INT8 down to INT2, each with one scale per layer. On the left the 784 weights of one hidden neuron as an image, orange for positive and gray for negative; on the right the memory of the MLP, how many of the 1,000 test digits it reads right, and how many values a weight can take. Choose the bits per weight.
    """)
    return


@app.cell(hide_code=True)
def demo_bits():
    L.explore("bits", "bits per weight", lambda _v: C.frame(_v, L.lang), start=32, values=C.DEMO_BITS, role="",
              task="Go from 32 bits down to 2: where does the MLP start to read fewer digits right?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Down to 3 bits, the MLP reads about as many digits right as in FP32, with a fraction of the memory: the neuron keeps its pattern, with fewer shades. Only at 2 bits, with 3 values per weight, does it fall apart. Large open models are shared the same way, often with 4 or 8 bits per weight.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_two():
    mo.md(r"""
    ### Exercise 4. Why 2 bits break

    In the demo, the MLP reads 925 test digits right in INT3, and 534 in INT2.
    """)
    return


@app.cell(hide_code=True)
def choice_two_cell():
    choice_two = L.choice(
        "two",
        question="Why does the MLP break down at 2 bits per weight?",
        options={
            "memory": "13 KB is too little memory to hold the patterns of 64 hidden neurons",
            "right": "Each weight is −1, 0 or 1 times the scale, and nearly every hidden weight becomes 0",
            "inf": "In 2 bits the largest weights overflow to infinity, as 90,000 does in FP16",
            "noise": "Rounding to 2 bits adds random noise to every weight, and that noise grows with every bit that is missing, until it drowns out every pattern",
        },
        correct="right",
        why={
            "right": "With 2 bits, `top` is 1, so the scale is the largest distance to 0 itself, 0.34. Every weight closer to 0 than 0.17 rounds to 0: 98% of the hidden weights. What is left are a few large weights and the biases, enough for 534 digits.",
            "memory": "The same 64 neurons fit in 13 KB; the question is what each weight still says. How many values can a weight take in 2 bits?",
            "inf": "Integer formats have no exponent and no `inf`: the largest weight lands on 1 times the scale. Where do all the smaller weights land?",
            "noise": "Rounding is not random: each weight goes to the nearest whole number times the scale. Which whole number is nearest for most weights in 2 bits?",
        },
    )
    choice_two
    return (choice_two,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The sign, exponent and mantissa of [How a computer stores a number: integers and floats](/course/open/num-integers-floats?lang=en) return here in fewer bits: the exponent bits set the range, the mantissa bits the digits. Fewer bytes per number means less to read, the bottleneck of [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en). And the MLP of [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en) still reads 926 of its 1,000 test digits right with an eighth of its memory. The next lesson is *Beyond the GPU: TPUs, NPUs and other chips*: chips built only for AI, many of them with BF16 and INT8 built in.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_two, result_largest, result_scale, result_stored):
    L.wrap_up(result_largest, result_scale, result_stored, choice_two)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
