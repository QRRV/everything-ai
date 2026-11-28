# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-tpus-npus. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-tpus-npus", "en")
    C = L.checks   # the numbers of the first TPU, the demo's systolic array, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en) and [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_matmul():
    quick_matmul = L.choice(
        "quick-matmul",
        question="A has shape (3, 4) and B has shape (4, 2). How many multiplications does A @ B take?",
        options={
            "six": "6: one for each number of the result",
            "right": "24: 4 for each of the 6 numbers of the result",
            "twelve": "12: one for each number of A",
            "all": "96: every number of A times every number of B, 12 times 8",
        },
        correct="right",
        why={
            "right": "Each of the 3 × 2 numbers of the result is a row of A times a column of B: 4 multiplications, added up. In this lesson, a chip does exactly these multiply-adds, one per cell at every tick of its clock.",
            "six": "The result has 6 numbers, but each is a row of A times a column of B. How many multiplications does one row of 4 numbers times one column of 4 take? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
            "twelve": "Each number of A is used once for every column of B. How many columns does B have, and what does that make in total? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
            "all": "A number of row i of A only meets the numbers of B in the matching row of B, the k of A[i, k] times B[k, j]. How many pairs is that for each number of the result? See [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en).",
        },
    )
    quick_matmul
    return (quick_matmul,)


@app.cell(hide_code=True)
def quick_check_int8():
    quick_int8 = L.choice(
        "quick-int8",
        question="A model has 1 billion weights. How much memory do they take in INT8?",
        options={
            "four": "About 4 GB: four bytes for each weight",
            "eight": "About 8 GB: 8 bits for each weight",
            "right": "About 1 GB: one byte for each weight",
            "half": "About 0.5 GB, as two INT8 weights share one byte",
        },
        correct="right",
        why={
            "right": "INT8 stores each weight as a whole number in 8 bits, one byte, times one scale per layer: 1 billion bytes, a quarter of FP32. The chips of this lesson often compute in INT8 themselves.",
            "four": "Four bytes per weight is FP32. How many bits does INT8 give each weight, and how many bytes is that? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
            "eight": "8 bits are not 8 bytes: a byte holds 8 bits. How many bytes does one weight of 8 bits take? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
            "half": "Two weights share one byte in INT4, with 4 bits each. How many bits does a weight get in INT8? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
        },
    )
    quick_int8
    return (quick_int8,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Training and running a neural network is mostly matrix multiplication, as in [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en). The GPUs of [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en) grew out of chips for games, and are built to run many kinds of programs. Google, Apple, Amazon and Microsoft also design chips of their own that do little more than multiply matrices, in the formats of [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en). Your phone has one, and your laptop may have one too. This lesson opens such a chip up: the grid of cells at its heart, how fast it can be, and why it needs so little energy.

    **An everyday example.** A chef's knife cuts anything in the kitchen. An apple corer does one thing, in one push. A kitchen that cores a thousand apples a day keeps a corer next to the knife, and does not throw the knife away.
    """)
    return


@app.cell(hide_code=True)
def predict_faster():
    guess_faster = L.guess(
        "faster",
        question="In 2015, Google put its first chip built only for neural networks in its datacenters, next to the K80 GPUs of NVIDIA. On the neural networks that answered its users, how fast was the new chip next to the K80, do you think?",
        options={
            "same": "About as fast: a GPU is already built for matrices",
            "twice": "About twice as fast",
            "right": "15 to 30 times as fast",
            "thousand": "About 1,000 times as fast, as it does nothing but matrix multiplications",
        },
        reveal="**15 to 30 times as fast, and with 30 to 80 times as many operations per watt.** The chip is the TPU, and the idea below shows where the difference comes from: a grid of 65,536 cells that pass their numbers on to their neighbors, so that each number is fetched only once.",
    )
    guess_faster
    return (guess_faster,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A chip for one job.** A CPU runs any program, one step after the other. A GPU runs thousands of small steps at once. A chip built for one kind of work, which does that work faster or with less energy than a CPU or a GPU, is an **accelerator**. When an accelerator is designed for its work from the first transistor on, and cannot be reprogrammed for anything else, it is an **ASIC**: an application-specific integrated circuit.

        **The TPU.** The **TPU**, tensor processing unit, is the ASIC that Google put in its datacenters in 2015, for the matrix multiplications of trained neural networks. At its heart lies a grid of 256 by 256 = 65,536 multiply-adders. They compute in INT8 at 700 MHz, with 28 MiB of memory on the chip, at about 40 watts while busy. Later TPUs also train, in BF16, and Google connects thousands of them into one machine.

        **The NPU.** A phone or a laptop has an **NPU**, neural processing unit: a small accelerator next to the CPU and the GPU, for running neural networks on the device itself with little energy. Apple has put its Neural Engine in every iPhone since the iPhone X of 2017. Since May 2024, a Windows laptop may only be called a Copilot+ PC with an NPU of at least 40 **TOPS**: 40 × 10<sup>12</sup> operations per second, counted in INT8. The large clouds design chips of their own as well: Trainium at Amazon, Maia at Microsoft.

        **The systolic array.** Inside the TPU, and in many accelerators since, is a **systolic array**, an idea of H. T. Kung and Charles Leiserson from 1978. It is a grid of cells, each of which multiplies two numbers and adds the product to a sum it keeps. The numbers flow through the grid in step with a clock, the way blood moves with every beat of the heart, its systole. In the version of this lesson, the numbers of A enter from the left and move one cell to the right at every tick; the numbers of B enter from the top and move one cell down. Row i of A enters i ticks late, and column j of B enters j ticks late, so that A[i, k] and B[k, j] meet in cell (i, j) at the same tick. After 3n − 2 ticks, cell (i, j) of an n by n array holds row i of A times column j of B: the matrix product. In the first TPU the weights stay in the cells and the sums flow down, a variant of the same idea.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Why it saves energy.** Fetching a number costs far more than computing with it. On a chip of 45 nm, a multiply-add of two 16-bit numbers takes about 0.8 picojoules, and reading one 16-bit number from DRAM about 640: 800 times as much. Without reuse, each multiply-add reads two numbers. In a systolic array, each number is read once and passed from cell to cell, so it is used n times on its way. The array does the same n<sup>3</sup> multiply-adds with n times fewer reads.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **accelerator** | | a chip built for one kind of work, which does it faster or with less energy than a CPU or a GPU | |
        | **ASIC** | "AY-sik" | an application-specific integrated circuit: a chip designed for one task, which cannot be reprogrammed for another | |
        | **TPU** | "T P U" | tensor processing unit: Google's ASIC for neural networks, with a systolic array at its heart | |
        | **NPU** | "N P U" | neural processing unit: a small accelerator for neural networks in a phone or a laptop | |
        | **systolic array** | "sis-TOL-ik" | a grid of cells that multiply and add, through which the numbers flow one cell per tick | `acc = acc + ...` in every cell |
        | **TOPS** | "tops" | 10<sup>12</sup> operations per second, usually counted in INT8 | `ops / 1e12` |
        """),
        L.watch_out("The peak counts every cell busy at every tick. In real work a matrix is often smaller than the grid, or its numbers are still on their way from memory, so a chip reaches only part of its peak."),
        L.watch_out("TOPS on a spec sheet are usually counted in INT8 or INT4, and the FLOP/s of a GPU often in 16 bits. Before you compare two chips, check that both numbers count the same format."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see what a systolic array can do:

    1. Count its cells, rows times columns: each does one multiply-add at every tick.
    2. Multiply by 2 operations and by the ticks per second: that is its peak.
    3. Feed row i of A and column j of B i and j ticks late, so that matching numbers meet in the right cell.
    4. Count the reads: the array reads each number once, so the energy of reading shrinks n times.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell multiplies two small matrices with `@`, the product a systolic array must give. Then it counts, for two n by n matrices, the multiply-adds, the numbers read without reuse, and the numbers a systolic array reads, for n = 2, 4 and 256. Run the cell.
    """)
    return


@app.cell
def example_counts():
    import numpy as np

    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print(A @ B)                                   # the product the array must give
    for n in (2, 4, 256):
        macs = n ** 3                              # multiply-adds of two n by n matrices
        plain = 2 * macs                           # two numbers read for every multiply-add
        array = 2 * n ** 2                         # each number of A and B read once, then passed on
        print(n, macs, plain, array, plain / array)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `A @ B` gives `[[19, 22], [43, 50]]`: 19 is 1 · 5 + 2 · 7, row 0 of A times column 0 of B. For two n by n matrices the multiply-adds grow as n<sup>3</sup>, and the reads without reuse with them, two for every multiply-add. The array reads only the 2 n<sup>2</sup> numbers of A and B. The last number is n itself: an array of 256 by 256 reads 256 times fewer numbers, 131,072 instead of 33,554,432.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_peak():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The peak of an array

        A systolic array of `rows` by `cols` cells does one multiply-add per cell at every tick: 2 operations, a multiplication and an addition. Its clock gives `hertz` ticks per second. `peak_ops(rows, cols, hertz)` should give back the operations per second of the whole array with every cell busy: its peak. Replace the `...`. The check calls `peak_ops(256, 256, 700e6)`, for the first TPU: that should give `9.175e+13`, about 92 TOPS.
        """),
        L.task("Make `peak_ops` give back the operations per second of all cells together."),
    ])
    return


@app.cell(hide_code=True)
def exercise_peak():
    box_peak = L.code_box("peak", lines=3)
    box_peak
    return (box_peak,)


@app.cell(hide_code=True)
def check_peak(box_peak):
    result_peak = L.check("peak", box_peak.value)
    result_peak
    return (result_peak,)


@app.cell(hide_code=True)
def hints_peak():
    L.hints(
        "peak",
        [
            "`rows` times `cols` is the number of cells, and each cell does 2 operations at each of the `hertz` ticks per second.",
            "256 × 256 = 65,536 cells, times 2 is 131,072 operations per tick, times 700 million ticks per second.",
            "`    return 2 * ___ * hertz`",
        ],
        why="`return 2 * rows * cols * hertz` gives 91,750,400,000,000 for the first TPU, about 92 TOPS. An array of 128 by 128 cells at 1.25 GHz reaches 41 TOPS, just past the 40 of a Copilot+ PC.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_systolic():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A systolic array in NumPy

        `systolic(A, B)` gets two square NumPy arrays `A` and `B` of `n` by `n` numbers, with `n = len(A)`, and runs a systolic array of `n` by `n` cells, tick by tick. `acc`, `a` and `b` are grids made with `np.zeros((n, n))`, from `import numpy as np`: `acc` keeps the sum of each cell, `a` the number of A in each cell, and `b` the number of B. The loop `for t in range(3 * n - 2)` runs the ticks. At each tick every number in `a` moves one cell to the right, every number in `b` one cell down, and the loop `for i in range(n)` puts the next numbers of row `i` of A and column `i` of B at the edges, `i` ticks late. Replace the `...` so that every cell adds the product of its two numbers to its sum. The check calls `systolic(np.array([[1, 2], [3, 4]]), np.array([[5, 6], [7, 8]]))`: that should give `[[19, 22], [43, 50]]`.
        """),
        L.task("Make every cell add the product of its numbers in `a` and `b` to its sum in `acc`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_systolic():
    box_systolic = L.code_box("systolic", lines=20)
    box_systolic
    return (box_systolic,)


@app.cell(hide_code=True)
def check_systolic(box_systolic):
    result_systolic = L.check("systolic", box_systolic.value)
    result_systolic
    return (result_systolic,)


@app.cell(hide_code=True)
def hints_systolic():
    L.hints(
        "systolic",
        [
            "`acc` keeps the sums, and `a` and `b` hold the number of A and the number of B in each cell. In NumPy, `*` multiplies two arrays of the same shape number by number, and `+` adds them number by number.",
            "In the example, cell (0, 0) gets 1 and 5 at the first tick, when `t` is 0: 0 + 1 · 5 = 5. At the second tick it gets 2 and 7: 5 + 2 · 7 = 19.",
            "`        acc = acc + ___`",
        ],
        why="`acc = acc + a * b` lets every cell add the product of its two numbers to its sum, all cells in the same tick. A cell where a number is still 0 adds 0, so only the cells where two real numbers meet change.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Reading costs more than computing

        In a table by Mark Horowitz (2014), for a chip of 45 nm, a multiply-add of two 16-bit numbers costs about 0.8 picojoules, pJ, 10<sup>−12</sup> joule, and reading one 16-bit number from DRAM about 640 pJ. `MAC_PJ` and `READ_PJ` hold these two costs. `energy_pj(macs, reads)` gets a number of multiply-adds and a number of reads, and should give back their energy in picojoules. Replace the `...` so that the function adds the energy of all multiply-adds to the energy of all reads. Two 256 by 256 matrices take 256 ** 3 multiply-adds, and a systolic array of 256 by 256 reads each of their numbers once: 2 * 256 ** 2 reads. The check calls `energy_pj(256 ** 3, 2 * 256 ** 2)`: that should give `9.731e+07`.
        """),
        L.task("Make `energy_pj` give back the energy of the multiply-adds plus the energy of the reads."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=7)
    box_energy
    return (box_energy,)


@app.cell(hide_code=True)
def check_energy(box_energy):
    result_energy = L.check("energy", box_energy.value)
    result_energy
    return (result_energy,)


@app.cell(hide_code=True)
def hints_energy():
    L.hints(
        "energy",
        [
            "Each of the `macs` multiply-adds costs `MAC_PJ`, and each read costs `READ_PJ`. Add up the two energies.",
            "For the array: 16,777,216 × 0.8 = 13,421,772.8 pJ for the multiply-adds, and 131,072 × 640 = 83,886,080 pJ for the reads.",
            "`    return macs * MAC_PJ + ___`",
        ],
        why="`return macs * MAC_PJ + reads * READ_PJ` gives 97,307,852.8 pJ for the array, about 97 microjoules. Without reuse, two reads for every multiply-add make 33,554,432 reads: 21,488,258,252.8 pJ, about 21 millijoules, 221 times as much.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### A systolic array, tick by tick

    Two matrices of 4 by 4, multiplied in a systolic array of 4 by 4 cells:

    `A = [[1, 2, 0, 1], [0, 1, 3, 2], [2, 0, 1, 1], [1, 3, 0, 2]]` and `B = [[2, 0, 1, 1], [1, 1, 0, 2], [0, 2, 1, 0], [1, 0, 2, 1]]`

    The large number in each cell is its sum. A shaded cell is busy: it shows in small print the pair it multiplies at this tick. At the left and on top stand the numbers that enter at the next tick. Choose the tick.
    """)
    return


@app.cell(hide_code=True)
def demo_tick():
    L.explore("tick", "tick", lambda _v: C.frame(_v, L.lang), start=0, values=C.DEMO_TICKS, role="",
              task="Go from tick 0 to tick 10: when are the most cells busy at once, and how many?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    The busy cells form a diagonal wave, from the top left to the bottom right. At ticks 5 and 6, 12 of the 16 cells are busy at once, and never all 16: the array fills up and empties again. In 10 ticks its cells could have done 160 multiply-adds, and did 64: 40%. A large array stays busier when the next matrices follow right behind, so that one wave starts while the other ends.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flex():
    mo.md(r"""
    ### Exercise 4. What a TPU cannot do

    The first TPU did 92 TOPS at about 40 watts, many times more operations per watt than the GPUs and CPUs of its day.
    """)
    return


@app.cell(hide_code=True)
def choice_flex_cell():
    choice_flex = L.choice(
        "flex",
        question="Why can a TPU not replace the CPU and the GPU of a computer?",
        options={
            "right": "It is built for matrix multiplications and a few steps around them, and cannot run other programs",
            "int8": "It can only compute in INT8",
            "slow": "Its clock of 700 MHz is too slow for anything else",
            "watts": "It needs too much power for a computer, as it does 92 trillion operations per second and every operation costs energy",
        },
        correct="right",
        why={
            "right": "The first TPU sits on a card in a server, like a GPU, and gets its instructions from the CPU: read weights, multiply matrices, apply an activation function, write results back. A program with branches, files or a screen needs a CPU. Later TPUs also train, in BF16, and still do only the matrix work of neural networks.",
            "int8": "The first TPU computed in INT8, and later TPUs compute in BF16 as well. Would a TPU in FP32 run a browser?",
            "slow": "700 MHz is slow next to a CPU of 3 GHz, and the TPU makes up for it with 65,536 cells at once. What could a faster clock still not give it?",
            "watts": "The first TPU used about 40 watts while busy, less than many GPUs. What does it have no instructions for?",
        },
    )
    choice_flex
    return (choice_flex,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A systolic array is the matrix multiplication of [A whole batch at once: matrix multiplication](/course/open/math-matrix-multiply?lang=en), done as a wave of multiply-adds through a grid of cells. The GPUs of [GPU generations: from Volta to Blackwell](/course/open/sys-gpu-generations?lang=en) do the same work with parts that can also run other programs, and the INT8 and BF16 of [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en) are the formats TPUs and NPUs compute in. The next lesson is *Who makes the chips: the supply chain and the software around it*: the few companies that can make such chips, and the software that makes them usable.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_flex, result_energy, result_peak, result_systolic):
    L.wrap_up(result_peak, result_systolic, result_energy, choice_flex)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
