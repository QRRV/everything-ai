# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-onnx. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-onnx", "en")
    C = L.checks   # the digit reader, its ONNX file, the demo and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en) and [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_package():
    quick_package = L.choice(
        "quick-package",
        question="You hand someone only the safetensors file of the digit reader. What else do they need before PyTorch can read digits with it?",
        options={
            "nothing": "Nothing: the header names every tensor, so PyTorch can build the network from it",
            "right": "The class of the model, with its forward: the file holds only weights",
            "gpu": "A GPU of the same kind as the one it learned on",
            "version": "Only the version of the weights, from the model registry",
        },
        correct="right",
        why={
            "right": "The file holds 10 tensors by name and nothing else: what the network does with them is in the class, in its forward. An ONNX file, in this lesson, holds the operations as well.",
            "nothing": "The header gives each tensor its name, dtype and shape. Does it say what the network does with them? See [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en).",
            "gpu": "The weights are numbers that any computer can read. What is missing to compute with them? See [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en).",
            "version": "A version says which weights these are. What says how to compute with them? See [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en).",
        },
    )
    quick_package
    return (quick_package,)


@app.cell(hide_code=True)
def quick_check_shape():
    quick_shape = L.choice(
        "quick-shape",
        question="The MLP of the project gets a batch of 32 handwritten digits. What shape does the tensor that goes in have?",
        options={
            "square": "(32, 28, 28): a square of pixels for each digit",
            "right": "(32, 784): one row of 784 pixels for each digit",
            "turned": "(784, 32): one column of pixels for each digit, as a matrix wants it",
            "scores": "(32, 10): a score for each of the 10 digits",
        },
        correct="right",
        why={
            "right": "`nn.Linear(784, hidden)` wants each digit as one row of 784 numbers, and a batch puts 32 rows under each other. In this lesson, the file you export takes digits in that shape.",
            "square": "The images are 28 by 28, but the first layer of the MLP is `nn.Linear(784, hidden)`. What does it want for each digit? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "turned": "In PyTorch, the batch comes first: one row for each example. Which way round does that make the tensor? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
            "scores": "(32, 10) is what comes out: 10 scores for each digit. What goes in? See [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en).",
        },
    )
    quick_shape
    return (quick_shape,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    [At the edge: devices, sensors and the cloud](/course/open/sys-edge-iot?lang=en) put a model on the edge gateway of a pumping station. That model learned in PyTorch, on a laptop with Python. The gateway runs one program, written in C++, without Python, and PyTorch takes hundreds of megabytes on disk, often more than a gigabyte. What the gateway needs is the network itself, its operations and its weights, in a file that a small program can run. This lesson writes the digit reader to such a file, looks inside it, and runs it without PyTorch.

    **An everyday example.** A letter written in a word processor may look different, or not open at all, on a computer without that program. Saved as a PDF, it looks the same everywhere: a PDF describes each page in a standard way, and many programs can show it. An ONNX file does the same for a network: it describes each step of the computation in a standard way, and many programs can run it.
    """)
    return


@app.cell(hide_code=True)
def predict_size():
    guess_size = L.guess(
        "size",
        question="The digit reader as a safetensors file is 207,424 bytes. Exported to ONNX, the file holds the same weights, and also every operation of the network, in order. How big is the ONNX file, do you think?",
        options={
            "smaller": "Smaller: ONNX packs the weights tighter",
            "right": "A little bigger: about 220,000 bytes",
            "double": "About twice as big: about 415,000 bytes",
            "ten": "About ten times as big: describing every operation takes much more room than the weights",
        },
        reveal="**A little bigger: about 220,000 bytes**, about 6 % more. Almost all of it is the 51,648 weights, 4 bytes each: 206,592 bytes, as in the safetensors file. The 12 operations, with their names and notes on where in the code of PyTorch each one came from, take about 13,000 bytes. The exact size differs a little per computer, as those notes name the folders of the code. In exercise 1 you write the file yourself.",
    )
    guess_size
    return (guess_size,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Export.** `torch.onnx.export` runs the network once on an example input, the way PyTorch would, and writes down each operation it does, in order, with the weights each one uses. That is the computational graph of *Backpropagation by hand on a tiny graph*, now of a whole network. Writing a trained model out of the framework it learned in, to a file that other programs can run, is **model export**.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **ONNX.** The file follows ONNX, the Open Neural Network Exchange: a list of about 200 standard operations, each with a fixed meaning. `Gemm` multiplies by a matrix of weights and adds a bias, which is what a linear layer does; `Relu` makes every negative number 0; `Conv` is a convolution, the kind of layer for images that *Using a pretrained model* named, and `MaxPool` makes a picture smaller; a later lesson explains both. A file says which version of that list it uses, its opset: the PyTorch of this course writes opset 20.

        **Inside the file.** `onnx.load(path)` reads an ONNX file, and `model.graph.node` lists its operations in order: the nodes of the graph. Each node has an `op_type`, the name of its operation, such as `"Gemm"`; a `name` that the export makes up, such as `"node_linear"`; and the lists `input` and `output`, with the names of what it reads and what it writes. The weights are in `model.graph.initializer`.

        **Running it.** **ONNX Runtime** is a program that runs ONNX files: open source, from Microsoft, for Python, C++, C#, Java and JavaScript, on servers, on phones and in browsers. In Python, `onnxruntime.InferenceSession(path)` reads the file once, `session.get_inputs()` gives the name and shape of each input, and `session.run(None, feed)` computes. `feed` is a dict with the name of each input as a key and its numbers as the value, as a NumPy array; `None` asks for every output, and `run` gives back a list with one array for each output. `x.numpy()` gives the numbers of a tensor `x` as a NumPy array.

        **The batch.** The example input of an export has a batch of one. On its own, the file then takes only that shape: one row at a time. `dynamic_shapes=({0: "batch"},)` marks dimension 0 of the input as free, under the name `batch`: the file then takes any number of rows at once.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **model export** | "MOD-el EK-sport" | writing a trained model out of the framework it learned in, to a file that other programs can run, such as an ONNX file | `torch.onnx.export(model, (example,), path)` |
        | **ONNX Runtime** | "ON-iks RUN-time" | a program from Microsoft that runs ONNX files, from Python, C++, C#, Java and JavaScript, on servers, on phones and in browsers | `onnxruntime.InferenceSession(path)` |
        """),
        L.watch_out("Not every network exports as it is. The export follows the one path the example input takes through `forward`: a network whose Python code takes another path for other inputs, such as an `if` on the numbers in a tensor, is written down for the path of the example only. Compare the file with PyTorch on real inputs, as exercise 3 does."),
        L.watch_out("The file holds the network, not what has to happen before it. The digit reader wants pixels from 0 to 1 with the ink at 1, and that is still nowhere in the file: it goes in `config.json`, beside it, as in [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en)."),
        L.watch_out("One ONNX file holds at most 2 GB, a limit of Protocol Buffers, the format it is stored in. For a larger model, `torch.onnx.export` keeps the weights in a second file with `.data` at the end of its name, and that is what it does unless you give `external_data=False`. Keep the two files together."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To run a network from PyTorch without PyTorch:

    1. Put the network in eval mode, with `model.eval()`.
    2. Make an example input with the shape of one batch, as the network gets it in PyTorch. Its numbers do not matter, only its shape.
    3. Export it with `torch.onnx.export`, with the batch dimension free and everything in one file.
    4. Look inside: read the file with `onnx.load`, and list the operation of each node.
    5. Run the file with ONNX Runtime on real inputs, and compare its answers with those of PyTorch.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A tiny network: one linear layer from 3 numbers to 2, with `torch.relu` after it. The cell exports it to `C.onnx_path("tiny.onnx")`, a file in your work folder, prints the graph of the file as text with `onnx.printer.to_text`, and runs the file with ONNX Runtime on two rows, next to the network in PyTorch. Run the cell.
    """)
    return


@app.cell
def example_tiny():
    import onnx
    import onnxruntime
    import torch
    from torch import nn

    class Tiny(nn.Module):
        def __init__(self):
            super().__init__()
            self.layer = nn.Linear(3, 2)

        def forward(self, x):
            return torch.relu(self.layer(x))

    torch.manual_seed(0)
    tiny = Tiny()
    tiny.eval()
    path = C.onnx_path("tiny.onnx")                    # work/onnx/tiny.onnx
    torch.onnx.export(tiny, (torch.zeros(1, 3),), path, dynamic_shapes=({0: "batch"},),
                      external_data=False, verbose=False)
    print(onnx.printer.to_text(onnx.load(path).graph))
    rows = torch.tensor([[1.0, 2.0, 3.0], [3.0, 2.0, 1.0]])
    session = onnxruntime.InferenceSession(path)
    print("ONNX Runtime:", session.run(None, {"x": rows.numpy()})[0].round(4))
    with torch.no_grad():
        print("PyTorch:", tiny(rows))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The text is the whole graph. Its input is `x`, with the shape `batch` by 3: the name comes from the argument of `forward`. Then come the weights `layer.weight` and `layer.bias`, with their numbers, and two nodes: `Gemm` for the linear layer, and `Relu` after it. ONNX Runtime and PyTorch give the same numbers, 0.0526 and 0.1198, and 0 where the Relu turns a negative number into 0.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_export():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Export the digit reader

        `export_reader(model, path)` gets a network and the path of the file to write. It should export the network to that file, and give back `path`. `model.eval()` puts the network in eval mode. `torch.onnx.export(model, (example,), path, ...)` runs `model` once on `example`, and writes the file: `batch = {0: "batch"}` with `dynamic_shapes=(batch,)` makes dimension 0 free, `external_data=False` keeps the weights in the same file, and `verbose=False` keeps the export from printing its progress. Replace the `...` with `example`: one input of the reader, a batch with one digit; its numbers do not matter, only its shape. The check calls `export_reader(C.READER, C.onnx_path("my-reader.onnx"))`, with `C.READER` the digit reader, and gives the file the first 8 test digits with ONNX Runtime. Then it does the same with a small MLP, `C.MLP`.
        """),
        L.task("Give the export an example input of the right shape."),
    ])
    return


@app.cell(hide_code=True)
def exercise_export():
    box_export = L.code_box("export", lines=10)
    box_export
    return (box_export,)


@app.cell(hide_code=True)
def check_export(box_export):
    result_export = L.check("export", box_export.value)
    result_export
    return (result_export,)


@app.cell(hide_code=True)
def hints_export():
    L.hints(
        "export",
        [
            "Step 2 of the recipe: `example` is one input as the reader gets it in PyTorch, a batch of digits, each a row of 784 pixels. Its numbers do not matter, only its shape: a tensor of zeros from `torch.zeros` will do.",
            "For the tiny network of the worked example, with rows of 3 numbers, the example was `torch.zeros(1, 3)`: a batch of 1 row of 3 numbers.",
            "`    example = torch.zeros(___)`",
        ],
        why="`example = torch.zeros(1, 784)`: a batch of 1 digit of 784 pixels. The export writes the graph for rows of 784 numbers, and `dynamic_shapes` leaves the number of rows free, so the file takes 8 digits, or 1,000.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ops():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The operations in the file

        `operations(path)` gets the path of an ONNX file. It should give back the names of its operations, in order. `model = onnx.load(path)` reads the file, `ops` begins as an empty list, and the loop `for node in model.graph.node` goes through the nodes in order. Replace the `...` with a line that adds the name of the operation of each `node` to `ops`. The check calls `operations(C.onnx_path("reader.onnx"))`, the file the course exported from the digit reader in the same way when this lesson opened, which should give `["Reshape", "Conv", "Relu", "MaxPool", "Conv", "Relu", "MaxPool", "Reshape", "Gemm", "Relu", "Gemm", "Gemm"]`, and tries three other files.
        """),
        L.task("Add the name of the operation of each node to the list."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ops():
    box_ops = L.code_box("ops", lines=10)
    box_ops
    return (box_ops,)


@app.cell(hide_code=True)
def check_ops(box_ops):
    result_ops = L.check("ops", box_ops.value)
    result_ops
    return (result_ops,)


@app.cell(hide_code=True)
def hints_ops():
    L.hints(
        "ops",
        [
            "Step 4 of the recipe: each `node` has a field with the name of its operation, such as `\"Gemm\"`, and the idea above names that field. `ops.append` adds it to the list.",
            "For the tiny network of the worked example, the list would be `[\"Gemm\", \"Relu\"]`: in the printed graph, the operation of each node comes after the `=`.",
            "`        ops.append(___)`",
        ],
        why="`ops.append(node.op_type)`. The reader holds 12 operations: `Conv`, `Relu` and `MaxPool` twice for the image layers, `Gemm` three times for the linear layers, a `Relu` after the first of them, and two `Reshape`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Inside the file

    The demo goes through the 12 operations of the course's `reader.onnx`, one at a time. The list gives the shape of what comes out of each operation, with `batch` for the free number of digits, and how many weights it holds. Under it: what the chosen operation does, what goes in, and what comes out. The bar shows its share of all weights in the file.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_node = mo.ui.slider(1, 12, value=1, label="Operation", show_value=True)
    mo.vstack([
        demo_node,
        L.task("Start at operation 1, and go through all 12. Where do the rows of 784 pixels become squares of 28 by 28, and where one row again? Which operation holds almost all of the weights?"),
    ])
    return (demo_node,)


@app.cell(hide_code=True)
def demo_picture(demo_node):
    mo.Html(C.demo_picture(demo_node.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    The first `Reshape` turns each row of 784 pixels into a square of 28 by 28, the shape the image layers want; the second turns the 16 small squares of 7 by 7 back into one row of 784 numbers. Only `Conv` and `Gemm` hold weights, and the first `Gemm`, the layer `hidden`, holds 50,240 of the 51,648: 97.3 %. `Relu`, `MaxPool` and `Reshape` have no weights of their own: the file only says which operation to do.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Run the file

        `predict(path, pixels)` gets the path of an ONNX file and the pixels of some digits, one row of 784 for each digit. It should give back the digit the file reads in each row. `session = onnxruntime.InferenceSession(path)` reads the file, `name = session.get_inputs()[0].name` is the name of its input, and `scores` should hold the first output of the file: 10 scores for each digit. `scores.argmax(axis=1)` takes the digit with the highest score in each row. Replace the `...` with the scores: the first output of `session.run` for the pixels, under the name of the input, as in the worked example. The check calls `predict(C.onnx_path("reader.onnx"), C.PIXELS)`, with `C.PIXELS` the 1,000 test digits, from 0 to 1, which should give the digits 7, 2, 1, 0, 4 and so on, and tries other files and other digits.
        """),
        L.task("Give the session the pixels under the name of its input."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=9)
    box_predict
    return (box_predict,)


@app.cell(hide_code=True)
def check_predict(box_predict):
    result_predict = L.check("predict", box_predict.value)
    result_predict
    return (result_predict,)


@app.cell(hide_code=True)
def hints_predict():
    L.hints(
        "predict",
        [
            "Step 5 of the recipe: `session.run` wants as its second argument a dict, with the name of each input as a key and its numbers as the value. The name of the one input of the file is in `name`, and its numbers are `pixels`; `scores` is then the first array that `run` gives back.",
            "For the tiny network of the worked example, the second argument was `{\"x\": rows.numpy()}`: its input is called `x`.",
            "`    scores = session.run(None, ___)[0]`",
        ],
        why="`scores = session.run(None, {name: pixels})[0]`. For the reader, `name` is `\"x\"`, and for the small MLP it is `\"images\"`: reading the name from the file makes the function work for any file.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_colleague():
    mo.md(r"""
    ### Exercise 4. The app of a colleague

    A colleague runs your `reader.onnx` with ONNX Runtime, in an app written in C#. The app reads photos of digits on paper: pixels from 0 to 255, with dark ink on light paper. The file runs without errors, but it reads most digits wrong.
    """)
    return


@app.cell(hide_code=True)
def choice_colleague_cell():
    choice_colleague = L.choice(
        "colleague",
        question="What is the most likely reason?",
        options={
            "csharp": "ONNX Runtime in C# computes differently from ONNX Runtime in Python",
            "right": "The pixels do not go in as the reader learned them: from 0 to 1, with the ink at 1",
            "export": "The export rounded the weights: an ONNX file keeps fewer digits of each weight than PyTorch does",
            "python": "An ONNX file only works in Python: C# needs a file of its own",
        },
        correct="right",
        why={
            "right": "The file holds the operations and the weights, not what has to happen to the pixels before them. The app has to scale them to 0 to 1 and turn them around, so that the ink is at 1; that belongs in `config.json`, beside the file.",
            "csharp": "Every ONNX Runtime does the same operations from the same list, in C# as in Python. What is different about the pixels of the app?",
            "export": "The file keeps every weight as a float32 of 4 bytes, as PyTorch does: in exercise 3 it gave the same digits as PyTorch for all 1,000. What is different about the pixels of the app?",
            "python": "The file runs in the app, without errors: ONNX Runtime exists for C# as well. What is different about the pixels of the app?",
        },
    )
    choice_colleague
    return (choice_colleague,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Packing a model: weights, settings and a safe format](/course/open/sys-model-package?lang=en) wrote the weights to a safetensors file, which needs the class of the model before anyone can use it; an ONNX file holds the operations as well, so it runs without the class, and without PyTorch. What has to happen to the input still goes beside it. [At the edge: devices, sensors and the cloud](/course/open/sys-edge-iot?lang=en) chose where a model runs; an ONNX file is how the model gets onto a gateway. [Project: an MLP that reads handwritten digits](/course/open/torch-mlp-digits?lang=en) trained an MLP; exported, an MLP is `Gemm`, `Relu` and `Gemm`, as the file `mlp.onnx` of exercise 2 showed. The next lesson is *On a phone: LiteRT, Core ML and ExecuTorch*: the runtimes of phones, which each want the model in a file of their own.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_colleague, result_export, result_ops, result_predict):
    L.wrap_up(result_export, result_ops, result_predict, choice_colleague)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
