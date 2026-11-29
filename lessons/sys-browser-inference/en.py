# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-browser-inference. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-browser-inference", "en")
    C = L.checks   # the browsers, the models, the runs, the demo and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_runtime():
    quick_runtime = L.choice(
        "quick-runtime",
        question="An app for iPhone, iPad and Mac runs its model with the runtime that Apple makes. Which runtime, with which file?",
        options={
            "litert": "LiteRT, with a .tflite file, as Apple made it for its own devices",
            "right": "Core ML, with a .mlpackage file",
            "pte": "ExecuTorch, with a .pte file",
            "onnx": "ONNX, with an .onnx file",
        },
        correct="right",
        why={
            "right": "Core ML is Apple's runtime for iPhone, iPad and Mac, and wants a `.mlpackage`. In this lesson, a model runs in a web page instead: on every device with a browser.",
            "litert": "LiteRT is Google's runtime, with a `.tflite` file. Which runtime does Apple make? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
            "pte": "ExecuTorch is the runtime of PyTorch; on an iPhone it hands the model to Apple's runtime. Which one is that? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
            "onnx": "ONNX is a format for model files that many runtimes read, and Apple did not make it. Which runtime does Apple make? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
        },
    )
    quick_runtime
    return (quick_runtime,)


@app.cell(hide_code=True)
def quick_check_memory():
    quick_memory = L.choice(
        "quick-memory",
        question="On the made-up phone, Qwen3-0.6B in INT4 gave 167.8 tokens a second on the GPU and on the NPU, though the NPU computes 4 times as fast. Why the same number?",
        options={
            "heat": "The NPU gets warm and slows down to the speed of the GPU",
            "ops": "Both chips wait for the CPU, which runs every operation they do not know, with a copy at every switch",
            "right": "Reading the 298.0 MB of weights takes 6.0 ms for every token",
            "format": "The NPU does not run INT4, so the runtime ran the model on the GPU",
        },
        correct="right",
        why={
            "right": "Both chips compute a token in less time than reading the weights takes, so the memory sets the pace. In a browser, the model first has to come over the network: in this lesson, you compute how long that takes.",
            "heat": "A real phone does slow down when it gets warm, but the numbers of the made-up phone leave heat out. What sets the pace of a language model? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
            "ops": "Qwen3-0.6B ran every operation on one chip, without switches. What does a chip do for every token, besides computing? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
            "format": "The NPU of the made-up phone runs 16 bits or fewer, INT4 too. What else does a chip need for every token? See [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en).",
        },
    )
    quick_memory
    return (quick_memory,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A web page with a model in it needs no install: whoever opens the link has it, on a laptop, a phone or a tablet. What a visitor types or shows the page stays on the device, and the computing costs you no server. But the page does not know where it will run. One browser offers the graphics card, another only the processor, and a third can hand the work to an NPU. And before the first answer, the model has to come over the network. This lesson shows the three ways a browser can compute a model, how a page picks one, and how long a visitor waits.

    **An everyday example.** Some web pages remove the background of a photo right in the page. The photo does not leave your computer: a small model runs in the browser itself, in one of the ways of this lesson.
    """)
    return


@app.cell(hide_code=True)
def predict_download():
    guess_download = L.guess(
        "download",
        question="Qwen3-0.6B in INT4 takes 298.0 MB. A visitor opens your page for the first time, at home, on a connection of 100 Mbit/s. How long until the first answer, do you think?",
        options={
            "bytes": "About 3 seconds",
            "right": "About 24 seconds",
            "token": "About 25 ms: as long as one token takes",
            "minutes": "About 4 minutes",
        },
        reveal="**About 24 seconds**: a connection counts in Mbit, bits, and a file in MB, bytes, and a byte has 8 bits. So 298.0 MB are 2,384 Mbit, and at 100 Mbit/s they take 23.8 seconds; the first token then takes 25 ms on a made-up laptop. You compute it in exercise 2.",
    )
    guess_download
    return (guess_download,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **JavaScript, and three more ways.** Every web page runs JavaScript, the language of the browser. For the millions of multiplications of a neural network, it is slow. A browser can compute a model in three more ways:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Way | What the page hands over | Runs on | In browsers (November 2026) |
        |---|---|---|---|
        | **WebAssembly** | compiled code, such as a runtime written in C++ | the CPU | in the four major browsers since November 2017; with SIMD, several numbers in one instruction, since March 2023 |
        | **WebGPU** | compute shaders: small programs in WGSL that run thousands of times at once | the GPU | Chrome since May 2023, on Android since January 2024; Firefox on Windows since July 2025; Safari 26 since September 2025; on Linux not yet everywhere |
        | **WebNN** | a whole graph of operations, such as `matmul`, `add` and `relu` | whichever chip the system chooses: CPU, GPU or NPU | a draft of the W3C; in Chrome and Edge only behind a switch |

        WebAssembly, Wasm for short, is a compact format for programs: a program in C++ or Rust, compiled to it, runs in the page nearly as fast as an installed program. ONNX Runtime Web runs models this way, and Pyodide runs Python. WebGPU gives a page the graphics card: a compute shader works out one number of a layer's output, thousands of times at once. WebNN gets no code at all: the page describes the network as a graph, and the browser hands it to the system, to Windows ML on Windows 11, to Core ML on Apple's devices, and to LiteRT on ChromeOS, Linux and Android. That way, a page can reach the NPU, which neither of the others can.

        **Ask the browser first.** Every browser has a different set. A page asks before it chooses: WebAssembly is there when the object `WebAssembly` exists, WebGPU when `navigator.gpu.requestAdapter()` gives an adapter, and WebNN when `navigator.ml` exists. Then it takes the first way of its own order that the browser has. A library can do that for you: ONNX Runtime Web takes a list in order, such as `executionProviders: ["webgpu", "wasm"]`, and Transformers.js takes `device: "webgpu"`, with `"wasm"` when you give none. Exercise 1 picks the way, in Python.

        **The download comes first.** On a server the model is there already. In a page, it comes over the network the first time a visitor opens it. A connection counts in Mbit a second, a file in MB, and a byte has 8 bits:
        """),
        L.formula(r"\text{seconds of the download} = \frac{\text{MB} \times 8}{\text{Mbit a second}}"),
        mo.md(r"""
        After the first visit, the browser can keep the model in its storage, so that the visitor downloads it once: Transformers.js keeps it in the Cache API of the browser. Chrome and Safari give a site up to about 60% of the disk, Firefox at most 10%, and `navigator.storage.estimate()` tells a page how much it may still use. When the disk gets full, the browser may empty that storage again.

        **Time it fairly.** The first run of a way does more than compute: WebAssembly compiles its code, WebGPU compiles its shader and sets up its buffers, and WebNN builds its graph for the chip. Time several runs, and leave the first one out:
        """),
        L.formula(r"\text{typical} = \frac{t_2 + t_3 + \dots + t_n}{n - 1}"),
        mo.md(r"""
        And compare the answers: every way computes the same network, so every way should give the same numbers, up to small rounding.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **WebAssembly** | "web assembly", or "wasm" | a compact format for programs that a browser runs nearly as fast as an installed program | `WebAssembly.instantiate(data)` |
        | **WebNN** | "web N N" | a way for a web page to hand a whole neural network to the system, which runs it on the CPU, the GPU or the NPU | `navigator.ml.createContext()` |
        """),
        L.watch_out("WebNN is a draft. In November 2026, no browser had it switched on by default, and its API still changes: in 2024, `compute()` made way for `dispatch()`. Use it through a library, and keep a way back to WebGPU and WebAssembly."),
        L.watch_out("WebGPU and WebNN only work on a secure page: one served over HTTPS, or from your own computer. On a page served over plain HTTP, the browser hides them."),
        L.watch_out("The browsers, models and runs of the exercises are made up, of a realistic size. The same page runs at a different speed in every browser and on every computer: the demo measures yours."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To run a model in a web page:

    1. Ask the browser which ways it has, and take the first of your order: WebNN, WebGPU, WebAssembly. A library such as ONNX Runtime Web or Transformers.js can do it for you.
    2. Compute how long a first visit waits: MB × 8 / Mbit a second for the download, plus the answer itself.
    3. Keep the model in the storage of the browser, so that a visitor downloads it once.
    4. Time several runs of each way, leave out the first one, and take the mean of the rest.
    5. Check that each way gives the same answers.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Made-up typical times of one network on a laptop, in ms: how many times as fast as JavaScript is each way? `round(x, 1)` rounds a number to 1 decimal. Run the cell.
    """)
    return


@app.cell
def example_speedup():
    typical = {"JavaScript": 40.0, "WebAssembly": 12.0, "WebGPU": 2.5}
    base = typical["JavaScript"]
    for way in typical:
        ms = typical[way]
        print(way, ms, "ms:", round(base / ms, 1), "times as fast as JavaScript")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    WebAssembly is 3.3 times as fast as JavaScript here, and WebGPU 16 times. A real network gives other numbers in every browser and on every computer: the demo below measures yours.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The first way the browser has

        `pick_backend(order, available)` gets a list of ways in the order you want them, and a dict that says for each way whether the browser has it: `True` or `False`. It should give back the first way of `order` that the browser has, or `"none"` when it has none of them. The loop goes over the names in `order`, one `name` at a time. Replace the `...` with two lines: a test whether the browser has `name`, and under it a `return` that gives `name` back. The function stops at that `return`, so it gives the first way the browser has. The check calls `pick_backend(["webnn", "webgpu", "wasm"], {"webnn": False, "webgpu": True, "wasm": True})`, which should give `"webgpu"`, and tries the browsers of the picture.
        """),
        L.task("Give back the first name the browser has."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=5)
    box_pick
    return (box_pick,)


@app.cell(hide_code=True)
def check_pick(box_pick):
    result_pick = L.check("pick", box_pick.value)
    result_pick
    return (result_pick,)


@app.cell(hide_code=True)
def hints_pick():
    L.hints(
        "pick",
        [
            "Step 1 of the recipe: `available` is a dict, so `available[\"webgpu\"]` gives `True` when the browser has WebGPU. Inside the loop, `name` is the way the loop is at, and `if` lets the function give it back when the test is true.",
            "With the order `[\"webnn\", \"wasm\"]` and a browser that has only WebAssembly, the test is false for `\"webnn\"` and true for `\"wasm\"`: the function gives back `\"wasm\"`.",
            "`        if ___:`",
        ],
        why="`if available[name]:` and `return name` under it. This browser has no WebNN, so the test is false for `\"webnn\"` and true for `\"webgpu\"`, where the function gives back `\"webgpu\"` and stops.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_download():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The wait for the first answer

        `first_answer_seconds(megabytes, mbit_per_second, answer_ms)` gets the MB of a model, the Mbit a second of a connection and the ms of one answer. It should give back how many seconds a first visit waits for the first answer: the download, then the answer. Replace the `...` so that `download` is the seconds of the download: a byte has 8 bits, a MB is 1,000,000 bytes and a Mbit 1,000,000 bits. The function then adds the answer, in seconds. The check calls `first_answer_seconds(298, 100, 25)`, Qwen3-0.6B at home, which should give `23.865`, and tries the models and connections of the picture.
        """),
        L.task("Make download the seconds of the download."),
    ])
    return


@app.cell(hide_code=True)
def exercise_download():
    box_download = L.code_box("download", lines=4)
    box_download
    return (box_download,)


@app.cell(hide_code=True)
def check_download(box_download):
    result_download = L.check("download", box_download.value)
    result_download
    return (result_download,)


@app.cell(hide_code=True)
def hints_download():
    L.hints(
        "download",
        [
            "Step 2 of the recipe: `megabytes` times 8 gives the Mbit of the model, and dividing those by `mbit_per_second` gives seconds. `download` keeps them.",
            "A model of 50 MB is 400 Mbit; over 20 Mbit/s, that takes 20 seconds.",
            "`    download = ___ / mbit_per_second`",
        ],
        why="`download = megabytes * 8 / mbit_per_second`. The 298 MB of Qwen3-0.6B are 2,384 Mbit: 23.84 seconds at 100 Mbit/s, and with the 0.025 seconds of the answer, the function gives `23.865`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### The ways of your browser

    The demo builds one network of 784, 512, 512 and 10 numbers, with weights from a seeded generator, and gives it 64 inputs at once. It first asks your browser which ways it has. Press the button: it runs the network 6 times in each of those ways, and shows the first run, the typical time of runs 2 to 6, how many times as fast as JavaScript that is, and whether the answers are the same as those of JavaScript. Everything happens in your own browser: nothing leaves your computer.
    """)
    return


@app.cell(hide_code=True)
def demo_bench():
    mo.vstack([
        mo.ui.anywidget(C.bench(L.lang)),
        L.task("Press the button. Which ways does your browser have, and which is fastest? Press again: is the first run shorter the second time?"),
    ])
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Your numbers are your own: they depend on your browser, your processor and your graphics card. WebAssembly runs the same loops as JavaScript, compiled before they run. Is the first run of WebGPU much longer than its typical time? Then most of it went to compiling the shader and setting up the buffers. For a small network, WebGPU can lose to WebAssembly: sending the numbers to the GPU and back takes time too. WebNN only shows up in a browser where it is switched on.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_typical():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The typical time

        `typical_ms(times)` gets the ms of several runs of one way, in order. The first run gets everything ready, so it should not count: the function should give back the mean of every run after the first. Replace the `...` so that `rest` holds every run after the first. The loop then adds each `t` of `rest` to `total`, and the function divides by `len(rest)`. The check calls `typical_ms([180.0, 2.0, 3.0, 2.5, 2.5])`, which should give `2.5`, and tries the runs of the picture.
        """),
        L.task("Make rest every run after the first."),
    ])
    return


@app.cell(hide_code=True)
def exercise_typical():
    box_typical = L.code_box("typical", lines=7)
    box_typical
    return (box_typical,)


@app.cell(hide_code=True)
def check_typical(box_typical):
    result_typical = L.check("typical", box_typical.value)
    result_typical
    return (result_typical,)


@app.cell(hide_code=True)
def hints_typical():
    L.hints(
        "typical",
        [
            "Step 4 of the recipe: a slice of `times` keeps a part of the list. `times[2:4]` keeps the runs at places 2 and 3; leave out the number before the colon and the slice starts at the beginning, leave out the number after it and the slice goes to the end. `rest` keeps the slice.",
            "The list `[9.0, 1.0, 2.0]` without its first run is `[1.0, 2.0]`: a mean of 1.5.",
            "`    rest = times[___]`",
        ],
        why="`rest = times[1:]`. Without the first run of 180 ms, the runs 2.0, 3.0, 2.5 and 2.5 give 10.0 together: 2.5 ms each.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cache():
    mo.md(r"""
    ### Exercise 4. Visitors who come back

    A page runs Qwen3-0.6B in INT4, 298.0 MB, with WebGPU. Most visitors come back every day, on their phones, over a phone network of 20 Mbit/s.
    """)
    return


@app.cell(hide_code=True)
def choice_cache_cell():
    choice_cache = L.choice(
        "cache",
        question="What helps these visitors most?",
        options={
            "right": "Keep the model in the storage of the browser after the first visit",
            "webnn": "Switch to WebNN, which computes each token faster",
            "first": "Time only the first run, as that is the run a visitor waits for",
            "fp32": "Store the model in FP32, so that its answers are more precise and every visitor gets the best version there is",
        },
        correct="right",
        why={
            "right": "Then a visitor downloads the 298.0 MB once: 2 minutes on the first day, and nothing on the days after. The browser may still empty its storage when the disk gets full, so the page checks for the model before it uses it.",
            "webnn": "WebNN is in no browser by default, and the download takes far longer than a token: 2 minutes over the phone network. What spares a visitor that download the next day?",
            "first": "Timing changes nothing for the visitor, and the first run includes getting everything ready. What spares a visitor the 298.0 MB the next day?",
            "fp32": "FP32 takes 8 times the bytes of INT4: 2,384.2 MB, almost 16 minutes over the phone network. What spares a visitor the download the next day?",
        },
    )
    choice_cache
    return (choice_cache,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [On a phone: LiteRT, Core ML and ExecuTorch](/course/open/sys-mobile-runtimes?lang=en) ran a model with the runtime of each phone; in a browser, WebNN hands the model to those same runtimes, Core ML on Apple's devices and LiteRT on Android. There, the memory set the pace of a language model; in a browser, the network comes first, as the model has to arrive before it can answer. In *Your model in the browser*, a small network reads digits in the browser with plain JavaScript; WebAssembly, WebGPU and WebNN are the faster ways for a bigger model. This is the last lesson of the basis of ML systems: from how fast a computer computes to a model on a server, a phone and a web page. Beyond the basis, this domain goes into the kernels that make a GPU fast, and into training on many GPUs at once.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_cache, result_download, result_pick, result_typical):
    L.wrap_up(result_pick, result_download, result_typical, choice_cache)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
