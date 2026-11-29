# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-mobile-runtimes. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-mobile-runtimes", "en")
    C = L.checks   # the made-up phone, the models, the demo and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en) and [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bits():
    quick_bits = L.choice(
        "quick-bits",
        question="A model has 100 million parameters, and you store each of them in INT8. How many MB does the model take? A MB is 1,000,000 bytes.",
        options={
            "bits": "800 MB: 8 for each parameter",
            "right": "100 MB: one byte for each parameter",
            "same": "400 MB: INT8 changes how precise a number is, not how big",
            "tiny": "12.5 MB: one bit each",
        },
        correct="right",
        why={
            "right": "INT8 stores each parameter in 8 bits, one byte: 100 million bytes, 100 MB. In this lesson, you compute whether a model fits on a phone.",
            "bits": "INT8 gives each parameter 8 bits. How many bits go into a byte? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
            "same": "400 MB is the size in FP32, with 32 bits for each parameter. How many bits does INT8 give each one? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
            "tiny": "One bit for each parameter would be a format of 1 bit. How many bits does INT8 have? See [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en).",
        },
    )
    quick_bits
    return (quick_bits,)


@app.cell(hide_code=True)
def quick_check_npu():
    quick_npu = L.choice(
        "quick-npu",
        question="A phone has a CPU, a GPU and an NPU. Which job suits the NPU best?",
        options={
            "train": "Training a large language model",
            "os": "Running the operating system and the apps",
            "games": "Drawing a game at full speed, many pictures a second, with every core it has",
            "right": "Running a neural network for a long time on little energy",
        },
        correct="right",
        why={
            "right": "An NPU is a small accelerator for neural networks, built to use little energy. In this lesson, you see which runtime hands a model to it, and when it really answers faster.",
            "train": "Training a large model needs thousands of GPUs for weeks. What is the NPU of a phone built for? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
            "os": "The operating system and the apps run on the CPU, which can run any program. What does the NPU do? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
            "games": "Drawing a game is the job of the GPU, which grew out of chips for games. What is the NPU built for? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
        },
    )
    quick_npu
    return (quick_npu,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A note app turns what you say into text. On a server, every recording leaves the phone, and in a plane the app stops working. On the phone itself, the recording stays private and the text comes without a network, as on the device of *At the edge: devices, sensors and the cloud*. But a phone has a few GB of memory that it shares with every other app, a battery, and three chips: a CPU, a GPU and an NPU. And PyTorch does not run on a phone: a smaller program, a runtime, runs the model there, and each runtime wants the model in a file of its own. This lesson shows the three runtimes most phones use, and how you compute whether your model fits and how fast it can answer.

    **An everyday example.** Your phone's keyboard suggests the next word while you type. That small language model runs on the phone itself, through a runtime like the ones in this lesson, so what you type does not have to leave the phone for it.
    """)
    return


@app.cell(hide_code=True)
def predict_tokens():
    guess_tokens = L.guess(
        "tokens",
        question="Qwen3-0.6B, a small language model, runs in INT4 on a phone. The NPU of the phone computes 40 times as fast as its CPU. How many more tokens a second does the NPU give, do you think?",
        options={
            "forty": "About 40 times as many: it computes 40 times as fast",
            "ten": "About 10 times as many",
            "right": "About twice as many",
            "same": "Exactly as many as the CPU",
        },
        reveal="**About twice as many**: on the made-up phone of this lesson, reading the 298.0 MB of weights takes 6.0 ms for every token, on every chip. The CPU needs 11.9 ms to compute a token, and gives 83.9 tokens a second; the NPU computes a token in 0.3 ms, then waits for the memory, and gives 167.8. You compute both in exercise 2.",
    )
    guess_tokens
    return (guess_tokens,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A runtime of its own.** On a server, PyTorch runs a model. On a phone, a smaller program does: a runtime, made only to run trained models on one kind of device, with little memory and energy. Three runtimes run most models on phones:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Runtime | Made by | Runs on | File | Chips |
        |---|---|---|---|---|
        | **LiteRT** | Google; called TensorFlow Lite until 4 September 2024 | Android, iOS and small devices | `.tflite` | CPU, GPU and NPU |
        | **Core ML** | Apple | iPhone, iPad and Mac | `.mlpackage` | CPU, GPU and Neural Engine |
        | **ExecuTorch** | PyTorch; version 1.0 on 22 October 2025 | iOS, Android, small devices and laptops | `.pte` | CPU, GPU and NPU, through a backend for each chip |

        Each wants the model in its own file, converted from the framework it learned in. LiteRT takes models from TensorFlow, Keras, JAX and PyTorch. Apple's Python package coremltools converts a PyTorch model to Core ML. ExecuTorch starts from `torch.export.export`, which writes down the graph of a PyTorch model, much like the export of [One file for every runtime: ONNX](/course/open/sys-onnx?lang=en); it hands each part to a backend, such as XNNPACK for the CPU, Core ML on Apple's devices, or the NPUs of Qualcomm, MediaTek and Samsung, and writes one `.pte` file. ONNX Runtime runs on phones too. Google counted LiteRT in more than 100,000 apps on 2.7 billion devices (September 2024); Meta runs ExecuTorch in Instagram, WhatsApp, Messenger and Facebook (October 2025).

        **Not every operation.** An NPU only runs the operations and formats its maker built it for. The runtime splits the model: what the NPU knows goes to the NPU, the rest to the CPU. Every switch from one chip to the other costs time, as the data has to be copied, and often put in a different order. A model with one unknown operation in every block can be slower with the NPU than on the CPU alone: exercise 3 counts it.

        **The made-up phone.** The numbers of this lesson come from a made-up phone of a realistic size. It has 8 GB of memory, of which an app may use 3,000 MB for its model, and the memory delivers 50 GB/s, shared by three chips. Each chip computes as fast in every format it runs:

        | Chip | FLOP/s | Formats |
        |---|---|---|
        | CPU | 0.1 trillion | 32 bits or fewer |
        | GPU | 1 trillion | 32 bits or fewer |
        | NPU | 4 trillion | 16 bits or fewer |

        **Does it fit?** Every parameter takes as many bits as its format gives it, and a byte has 8 bits:
        """),
        L.formula(r"\text{MB} = \frac{\text{parameters} \times \text{bits}}{8 \times 1{,}000{,}000}"),
        mo.md(r"""
        Qwen3-0.6B has 596,049,920 parameters: in FP32 it takes 2,384.2 MB, and fits. A language model of 7 billion parameters does not fit, not even in INT4.

        **How fast?** For every answer, a chip computes the FLOPs of the model, and reads every weight from memory once. It computes while the next weights come in, so the slower of the two sets the pace:
        """),
        L.formula(r"\text{answers a second at most} = \frac{1}{\max\left(\dfrac{\text{FLOPs}}{\text{FLOP/s}},\ \dfrac{\text{MB}}{1{,}000 \times \text{GB/s}}\right)}"),
        mo.md(r"""
        The NPU computes 4 trillion FLOPs a second, and the memory delivers 50 billion bytes: 80 FLOPs for every byte. A model that does fewer than 80 FLOPs for each byte it reads leaves the NPU waiting for the memory. The CPU computes 0.1 trillion FLOPs a second: 2 FLOPs for every byte. A language model does about 2 FLOPs for each parameter for every token, and reads every parameter for every token: in INT4, that is 4 FLOPs for each byte.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **LiteRT** | "lite R T" | Google's runtime for phones and small devices; called TensorFlow Lite until 2024 | `"model.tflite"` |
        | **Core ML** | "core M L" | Apple's runtime for models on iPhone, iPad and Mac, which uses the CPU, the GPU and the Neural Engine | `"model.mlpackage"` |
        | **ExecuTorch** | "ex-ZEK-you-torch" | the runtime of PyTorch for phones, small devices and laptops | `"model.pte"` |
        """),
        L.watch_out("The phone and its numbers are made up, of a realistic size. The FLOP/s of an NPU on a spec sheet is the most it can do, often counted in INT8; a real model reaches less, and every phone differs. Measure on the phones of your users."),
        L.watch_out("A phone that computes at full speed gets warm, and after a minute or so slows itself down to cool off. A test of a few seconds is quicker than an app that runs for an hour."),
        L.watch_out("Every runtime converts the model in its own way, and a converted model can lack an operation or give slightly different answers. Compare its answers with PyTorch on real input, as with the ONNX file of [One file for every runtime: ONNX](/course/open/sys-onnx?lang=en)."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether a model runs well on a phone:

    1. Count the parameters of the model, and compute its MB in the format you choose: parameters × bits / 8 / 1,000,000. Does it fit in what an app may use?
    2. Count the FLOPs of one answer, and compute for each chip how long it computes: FLOPs / FLOP/s; and how long reading the weights takes: MB / 1,000 / GB/s.
    3. The slower of the two sets the pace: at most 1 / that time answers a second.
    4. Check which operations the NPU knows. Every switch to the CPU and back costs a copy: count them.
    5. Choose the runtime of the phone: Core ML on Apple's devices, LiteRT on Android, or ExecuTorch for a PyTorch model on both. Convert the model to its file, and test it on a real phone.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    One linear layer of 784 inputs and 10 outputs, in FP32, on the CPU of the made-up phone: how many parameters does it have, how many MB does it take, and at most how many answers a second does it give? The layer multiplies and adds once for each weight: 2 FLOPs. `round(x, 3)` rounds a number to 3 decimals. Run the cell.
    """)
    return


@app.cell
def example_layer():
    from torch import nn

    layer = nn.Linear(784, 10)
    count = 0
    for p in layer.parameters():
        count = count + p.numel()
    size_mb = count * 4 / 1000000          # FP32: 4 bytes for each parameter
    flops = 2 * 784 * 10                   # a multiplication and an addition for each weight
    compute_s = flops / 100000000000       # the CPU of the made-up phone: 0.1 trillion FLOP/s
    read_s = size_mb / 1000 / 50           # its memory: 50 GB/s
    print("parameters:", count, "  MB:", size_mb)
    print("compute:", round(compute_s * 1000000, 3), "µs   reading:", round(read_s * 1000000, 3), "µs")
    print("answers a second at most:", round(1 / max(compute_s, read_s)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The layer has 7,850 parameters: 0.0314 MB in FP32. The CPU computes an answer in 0.157 µs, and reading the weights takes 0.628 µs, four times as long. So the layer gives at most 1,592,357 answers a second, and the CPU waits three quarters of the time. A model this small fits in the cache, where a real phone reads it faster.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_size():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The MB of a model

        `model_megabytes(model, bits)` gets a PyTorch model and how many bits each of its parameters takes. It should give back how many MB the model takes. The loop goes over `model.parameters()`, and `p.numel()` counts the numbers in each tensor `p`, so `parameters` ends as the number of parameters. Replace the `...` so that the function gives back the MB: a byte has 8 bits, and a MB is 1,000,000 bytes. The check calls `model_megabytes(C.READER, 32)`, the digit reader in FP32, which should give `0.206592`, and tries other models and formats. `C.LAYER` is one linear layer of 784 inputs and 10 outputs. `C.IMAGE`, `C.QWEN` and `C.BIG` stand in for an image model made for phones, Qwen3-0.6B and a language model of 7 billion parameters: they have as many parameters, without their numbers, so they take no memory.
        """),
        L.task("Give back the MB of the parameters of the model."),
    ])
    return


@app.cell(hide_code=True)
def exercise_size():
    box_size = L.code_box("size", lines=6)
    box_size
    return (box_size,)


@app.cell(hide_code=True)
def check_size(box_size):
    result_size = L.check("size", box_size.value)
    result_size
    return (result_size,)


@app.cell(hide_code=True)
def hints_size():
    L.hints(
        "size",
        [
            "Step 1 of the recipe: every parameter takes `bits` bits, so all of them together take `parameters` times `bits` bits. Dividing by 8 turns bits into bytes, and dividing by 1000000 turns bytes into MB.",
            "A model of 1,000 parameters in FP16: 16,000 bits, 2,000 bytes, 0.002 MB.",
            "`    return ___ / 1000000`",
        ],
        why="`return parameters * bits / 8 / 1000000`. The digit reader has 51,648 parameters: 1,652,736 bits in FP32, 206,592 bytes, 0.206592 MB. In INT4 it takes 0.025824 MB.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Answers a second

        `most_answers_per_second(flops, megabytes, flops_per_second, gb_per_second)` gets the FLOPs of one answer, the MB of the model, the FLOP/s of a chip and the GB/s of the memory of the phone. `compute` is the seconds the chip computes for one answer, and `reading` the seconds it takes to read every weight once: a GB is 1,000 MB. The chip computes while the next weights come in, so the slower of the two sets the pace. Replace the `...` so that `slowest` is the slower time; the function then gives back `1 / slowest`, the most answers a second. The check calls `most_answers_per_second(2000000000, 500, 1000000000000, 50)`, a language model of 1 billion parameters in INT4 on the GPU of the made-up phone, which should give `100.0`, and tries the models of the picture.
        """),
        L.task("Make slowest the slower of the two times."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=6)
    box_speed
    return (box_speed,)


@app.cell(hide_code=True)
def check_speed(box_speed):
    result_speed = L.check("speed", box_speed.value)
    result_speed
    return (result_speed,)


@app.cell(hide_code=True)
def hints_speed():
    L.hints(
        "speed",
        [
            "Steps 2 and 3 of the recipe: the chip needs `compute` seconds and the memory `reading` seconds, and both happen at the same time, so an answer takes as long as the longer one. `max` gives the larger of two numbers, and `slowest` keeps it.",
            "A chip that computes an answer in 2 ms, while reading the weights takes 10 ms, waits 8 ms for every answer: it gives 1 / 0.010 = 100 answers a second.",
            "`    slowest = max(___)`",
        ],
        why="`slowest = max(compute, reading)`. For the language model of 1 billion parameters, the GPU computes a token in 0.002 seconds, and reading 500 MB at 50 GB/s takes 0.01 seconds: 100 tokens a second, however fast the chip computes.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Your model on the phone

    Choose a model and a format. The picture shows how many MB the model takes of the 3,000 MB an app may use, and for each chip of the made-up phone how long it computes an answer, how long reading the weights takes, and at most how many answers a second that gives. For a language model, an answer is one token. The longer of the two bars sets the pace.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    _w = C.DEMO_TEXT[L.lang]
    demo_model = mo.ui.radio(options={_w["models"][k]: k for k in C.MODELS}, value=_w["models"]["qwen"], label="Model",
                             inline=True)
    demo_bits = mo.ui.radio(options={_w["formats"][b]: b for b in C.BITS}, value=_w["formats"][4], label="Format",
                            inline=True)
    mo.vstack([
        demo_model,
        demo_bits,
        L.task("Start with Qwen3-0.6B in INT4: how many tokens a second does each chip give? Then choose FP16. Choose the image model, and compare the NPU with the CPU. Which formats of the language model of 7 billion parameters fit?"),
    ])
    return demo_bits, demo_model


@app.cell(hide_code=True)
def demo_picture(demo_bits, demo_model):
    mo.Html(C.demo_picture(demo_model.value, demo_bits.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Qwen3-0.6B in INT4 takes 298.0 MB, and gives 83.9 tokens a second on the CPU and 167.8 on the GPU and on the NPU: reading takes 6.0 ms for every token. In FP16 it takes 1,192.1 MB, and every chip gives 41.9 tokens a second: four times the bytes, and on the GPU and the NPU a quarter of the tokens. The image model in INT8 does 176 FLOPs for every byte it reads, and gives 166.7 pictures a second on the CPU and 6,666.7 on the NPU: here the chip that computes fastest wins. In FP32 the NPU does not run it. The language model of 7 billion parameters takes 3,500 MB even in INT4: too big for the app.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_split():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A copy at every switch

        `answer_ms(op_ms, chips, copy_ms)` gets two lists with one entry for each operation of a model, in order: the ms each operation takes, and the chip it runs on. Each time an operation runs on a chip that differs from the chip of the operation before it, the data has to move, which costs `copy_ms`. The loop `for k in range(len(op_ms))` goes over the operations and adds the ms of operation `k` to `total`. Replace the `...` with the test of a switch, so that `total` gets `copy_ms` there. The first operation has no operation before it. The check calls `answer_ms([0.4, 0.5, 0.4, 0.1], ["npu", "cpu", "npu", "npu"], 2)`, which should give `5.4`, and tries other models.
        """),
        L.task("Make the test true where the chip changes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_split():
    box_split = L.code_box("split", lines=8)
    box_split
    return (box_split,)


@app.cell(hide_code=True)
def check_split(box_split):
    result_split = L.check("split", box_split.value)
    result_split
    return (result_split,)


@app.cell(hide_code=True)
def hints_split():
    L.hints(
        "split",
        [
            "Step 4 of the recipe: operation `k` costs a copy when `chips[k]` differs from the chip before it, `chips[k - 1]`. Only from the second operation on is there a chip before it, so the test also needs `k > 0`. `!=` is true when two values differ.",
            "On the chips `[\"npu\", \"npu\", \"cpu\", \"npu\"]`, the third operation switches from the NPU to the CPU, and the fourth switches back: 2 copies.",
            "`        if k > 0 and ___:`",
        ],
        why="`if k > 0 and chips[k] != chips[k - 1]:`. On the chips `[\"npu\", \"cpu\", \"npu\", \"npu\"]`, the second and the third operation switch, so the 1.4 ms of the operations get 2 copies of 2 ms: 5.4 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_runtime():
    mo.md(r"""
    ### Exercise 4. One app, two kinds of phone

    A team trained a model in PyTorch for a note app. The app runs on Android phones and on iPhones, and the team wants one way from its PyTorch code to both, using the NPU of each phone where it can.
    """)
    return


@app.cell(hide_code=True)
def choice_runtime_cell():
    choice_runtime = L.choice(
        "runtime",
        question="Which runtime fits best?",
        options={
            "right": "ExecuTorch: from PyTorch to a .pte file, with a backend for each phone",
            "coreml": "Core ML: one file that every phone can run",
            "litert": "LiteRT, as only a runtime of Google can use the NPU of a phone",
            "cloud": "None: send every note to a server, as a phone is too small for a model and too slow for an answer",
        },
        correct="right",
        why={
            "right": "ExecuTorch starts from `torch.export`, and hands the model to Core ML on the iPhone and to the backend of the chip maker on Android: one way from PyTorch to both.",
            "coreml": "Core ML runs on Apple's devices: iPhone, iPad and Mac. Which runtime runs on Android as well?",
            "litert": "Core ML uses the Neural Engine of the iPhone, and ExecuTorch has backends for the NPUs of several chip makers. Which runtime starts from PyTorch?",
            "cloud": "The keyboard of your phone already runs a language model on the phone. Which runtime takes a PyTorch model to both kinds of phone?",
        },
    )
    choice_runtime
    return (choice_runtime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [One file for every runtime: ONNX](/course/open/sys-onnx?lang=en) exported a model to one file; on a phone, each runtime wants a file of its own, and ONNX Runtime is one of the options. [How many bits per number: from FP32 to INT4](/course/open/sys-bits-per-number?lang=en) made a model smaller with fewer bits; here fewer bits decide whether a model fits, and how fast a language model answers. [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en) introduced the NPU; here it only wins for a model that computes a lot for every byte it reads, and runs every operation on the NPU. The next lesson is *In the browser: WebAssembly, WebGPU and WebNN*: running a model in a web page.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_runtime, result_size, result_speed, result_split):
    L.wrap_up(result_size, result_speed, result_split, choice_runtime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
