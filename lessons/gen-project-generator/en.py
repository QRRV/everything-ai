# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-project-generator. Route: course/route/lessen/generatief.yaml. Checks, the course's recorded run, the stand-in pipeline and the pictures: checks.py; the file the course puts in your project: project/gen/png.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai import draw, imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-project-generator", "en")
    C = L.checks   # the course's recorded run, the stand-in pipeline, the demo and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en) and [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="The course's pipeline makes a picture in 4 steps. Which part of Stable Diffusion runs at every step?",
        options={
            "right": "The denoiser, on the latent",
            "encoder": "The text encoder, on the prompt",
            "decoder": "The decoder, which makes the pixels",
            "all": "All three, once per step",
        },
        correct="right",
        why={
            "right": "The text encoder runs once, before the steps, and the decoder once, after them. The denoiser takes every step, so a picture with more steps takes longer: in this lesson you see how much longer.",
            "encoder": "The prompt stays the same during the steps. How often did the text encoder run in the loop of `make`? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "decoder": "The decoder made the pixels from the last latent. Where in the loop of `make` did it run? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "all": "In the loop of `make`, one part ran inside the loop and two outside it. Which one ran inside? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="Your project folder holds the file `work/projects/gen/png.py`, with a function `save_png` in it. Which line lets the code of a lesson use that function?",
        options={
            "right": "`from gen.png import save_png`",
            "inner": "`from png import save_png`",
            "bare": "`import save_png`",
            "open": "`open(\"work/projects/gen/png.py\")`",
        },
        correct="right",
        why={
            "right": "`gen` is the package, the folder with an `__init__.py`; `png` is the module, the file in it. The course puts `work/projects` on the path Python searches, so `from gen.png import save_png` finds the function.",
            "inner": "The module `png` is inside a folder. What does the name of the import start with when a module is in a package? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "bare": "`import` takes a module, not a function inside one. Which module holds `save_png`, and in which package? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
            "open": "`open` gives the text of the file, not the function in it. Which statement makes the code of a module usable? See [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) and [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en) you made pictures with the course's pipeline. A picture you like is worth little when you cannot make it again: to change one word of the prompt, to make it with more steps, or to show someone how you made it. People who work with image generators keep the settings of every picture. The AUTOMATIC1111 web UI, a widely used program for Stable Diffusion, writes them into the PNG file itself, in a text field called `parameters`: the prompt, the negative prompt, the steps, the seed and more. To choose, they lay pictures out side by side: the web UI's script *X/Y/Z plot* makes a sheet with, for example, a column per seed and a row per number of steps.

        In this project you build both, in your own project folder: a `make` that saves every picture with its settings, an `again` that makes a picture again from its settings and counts what differs, and a `sheet` that lays pictures out to choose from. In the second step, *Project: let CLIP pick the best picture*, your generator learns to judge its own pictures.

        **An everyday example.** A baker tries out a new cake. Beside every cake that turns out well goes a card: the amounts, the oven, the time. With the card the next cake comes out the same, and anyone else can bake it too. And to find the best time in the oven, the baker bakes a tray of small test cakes and takes one out every five minutes: side by side, they show at a glance which time works.
        """),
        draw.project_steps(["Your image generator", "Let CLIP pick the best picture"], 0,
                           here_label="← today", title="Where your project stands: gen"),
    ])
    return


@app.cell(hide_code=True)
def predict_again():
    guess_again = L.guess(
        "again",
        question="The course made the lighthouse at seed 0 and 4 steps, and then made it a second time with the same settings, on the same computer. A picture of 512 by 512 pixels has 786,432 numbers. How many of them differed between the two, do you think?",
        options={
            "right": "0",
            "few": "A few hundred, from rounding",
            "half": "About half",
            "all": "Nearly all, since the model draws new noise at every step",
        },
        reveal="**0.** The seed fixes every random number the pipeline draws: the starting noise, and the fresh noise of each step. With the same prompt, negative prompt, seed and number of steps, the same computer makes every one of the 786,432 numbers again. The course's run also gave exactly the numbers of the lighthouse of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en), made by an earlier run. On another computer that is not certain: see *The same picture on another computer?* below.",
    )
    guess_again
    return (guess_again,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The settings fix the picture.** The pipeline has no randomness of its own: every random number it draws comes from the seed. So the **settings** of a picture, the prompt, the negative prompt, the seed and the number of steps, fix it completely, on one computer with one version of the software. A result that comes out the same when you run it again with the same settings is **reproducible**. Keep the settings beside a picture, and you can make it again at any time; lose them, and the picture is a lucky find you cannot repeat.

        **A file for the settings.** Your `make` saves a picture as a **PNG** file, a kind of file for pictures that keeps every number exactly, and writes its settings to a text file with the same name: `lighthouse.png` and `lighthouse.txt`. The text file has a line for each setting: the name, a colon and the value. Your `again` reads the four lines back, makes the picture with them, and compares it with the PNG, number by number:
        """),
        mo.Html(C.idea_html("en")),
        mo.md(r"""
        Everything in a text file is text: the line `seed: 2` gives the text `"2"`, and `int` turns it back into the whole number 2. A prompt may hold a colon of its own, as in *a travel poster: mountains*, so each line is split at its first colon only.

        **A sheet to choose from.** Which seed, and how many steps? Making a few and looking at them side by side is quicker than guessing. A **sheet** lays pictures out in rows and columns, each with other settings; in this lesson a row per number of steps and a column per seed. More steps cost more time, since the denoiser runs once per step: in the course's run a picture took 15.5 seconds at 1 step, 21.8 at 2, 31.1 at 4 and 52.2 at 8, on a processor with four cores.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **settings** | everything a picture is made with: the prompt, the negative prompt, the seed and the number of steps | `seed: 2` |
        | **reproducible** | a result is reproducible when the same settings give it again | the lighthouse at seed 0 and 4 steps, made twice: 0 numbers differ |
        | **sheet** | pictures side by side in rows and columns, each with other settings, to choose from | 4 seeds by 4 numbers of steps |
        | **PNG** | a kind of file for pictures that keeps every number as it is | `lighthouse.png` |
        | `open(path, "w")` | opens a file for writing: a new, empty file, or an old one emptied first | `open("pictures/lighthouse.txt", "w")` |
        | `f.write(text)` | writes text to an open file; a new line starts only where the text has `\n` | `f.write("seed: 2\n")` |
        | `line.split(":", 1)` | splits a text at its first colon only, into two pieces | `"prompt: a: b".split(":", 1)` gives `['prompt', ' a: b']` |
        | `(a != b).sum()` | how many numbers of two arrays differ: `!=` gives `True` or `False` at every place, and `sum` counts the `True`s | 0 for two equal pictures |
        | `out[r0:r1, c0:c1] = picture` | copies a picture into a part of a larger array: the rows `r0` up to `r1`, the columns `c0` up to `c1` | a picture into its place on a sheet |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To make pictures you can make again, and choose from:

    1. Make the picture with the four settings: `pipeline.make(prompt, negative, seed=seed, steps=steps)` gives an array of 512 by 512 by 3 numbers.
    2. Save it under a name, twice: the picture as `name.png`, and the settings as `name.txt`, one line `name: value` for each.
    3. To make it again, read the lines back, split each at its first colon, turn the seed and the steps back into whole numbers with `int`, make the picture, and count the numbers that differ from the saved one.
    4. For a sheet, make an empty array as high as all rows and as wide as all columns, and copy every picture into its place: row `r` starts `r` pictures down, column `c` starts `c` pictures across.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 3 of the recipe, on a line with a colon in its prompt and on two small arrays. `split(":", 1)` cuts the line at its first colon, `strip()` takes the spaces and the newline around the value away, and `int` turns a text into a whole number, spaces and newline included. `np.array` makes two small arrays of 2 by 2 numbers, `a != b` compares them place by place, and `sum()` counts where they differ. Run the cell.
    """)
    return


@app.cell
def example_split():
    line = "prompt: a travel poster: mountains and a lake\n"
    name, value = line.split(":", 1)    # at the first colon only
    print(name)
    print(value.strip())
    print(int(" 2\n") + 1)              # int skips the space and the newline
    a = np.array([[0, 255], [128, 64]])
    b = np.array([[0, 255], [128, 65]])
    print(a != b)
    print((a != b).sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The name is `prompt`, and the value keeps its own colon: *a travel poster: mountains and a lake*. `int(" 2\n")` is 2, so 3 comes out. The two arrays differ at one place, at the bottom right, where 64 became 65: `a != b` is `True` there only, and the sum of one `True` and three `False`s is 1. Two pictures of 512 by 512 pixels are compared the same way, at 786,432 places.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_make():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Make a picture and save it with its settings

        `make(pipeline, path, prompt, negative, seed, steps)` makes a picture and saves it with its settings, under `path`, a name without an ending such as `"pictures/lighthouse"`. `pipeline.make(prompt, negative, seed=seed, steps=steps)` gives the picture. `save_png(pixels, f"{path}.png")`, from the file `work/projects/gen/png.py` that the course put in your project, saves it. Then `with open(f"{path}.txt", "w") as f:` opens the settings file, and each `f.write` writes text into it: write the four lines `prompt: …`, `negative: …`, `seed: …` and `steps: …`, each ending with `\n`. Replace the two `...`.

        The check gives a stand-in `pipeline` that runs no model: it plays back the pictures of the course's run, 96 by 96 pixels. It calls `make(pipeline, "pictures/lighthouse", "a lighthouse on a rocky coast, watercolor, at sunset", "", 2, 4)` in a folder of its own, and looks at what comes back and at the files in `pictures/`: `lighthouse.png` should hold the picture of seed 2 at 4 steps, and `lighthouse.txt` the four settings. Then three more pictures: one with a negative prompt, one with a colon in its prompt, and one at 1 step. When it is right, the check saves your function in your project, as `work/projects/gen/make.py`.
        """),
        L.task("Make the picture with the four settings, and write the settings to the file, one line each."),
    ])
    return


@app.cell(hide_code=True)
def exercise_make():
    box_make = L.code_box("make", lines=12)
    box_make
    return (box_make,)


@app.cell(hide_code=True)
def check_make(box_make):
    result_make = L.check("make", box_make.value)
    result_make
    return (result_make,)


@app.cell(hide_code=True)
def hints_make():
    L.hints(
        "make",
        [
            "Steps 1 and 2 of the recipe. `pipeline.make` takes the prompt and the negative prompt first, and the seed and the steps by name.",
            "Each `f.write` writes text, no more: `f.write(f\"prompt: {prompt}\\n\")` writes one line, with `\\n` at its end. Without `\\n`, the four lines run together.",
            "`    pixels = pipeline.make(prompt, ___, seed=seed, steps=___)` and, for each setting, a line such as `        f.write(f\"seed: {___}\\n\")`",
        ],
        why="`pipeline.make(prompt, negative, seed=seed, steps=steps)` makes the picture, `save_png` saves it as `pictures/lighthouse.png`, and four lines such as `f.write(f\"seed: {seed}\\n\")` write `pictures/lighthouse.txt`. The two files together hold everything the picture needs: the numbers, and the recipe to make them again.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_again(result_make):
    result_make  # made again after the check of exercise 1, which saves your make
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The same settings, the same picture

        `again(pipeline, path)` makes the picture of `path` again from its settings file, and counts how many of its numbers differ from the saved picture. `with open(f"{path}.txt") as f:` opens the settings file to read, and the `for` loop goes through its lines: split each at its first colon, with `line.split(":", 1)`, and put the value, stripped of the spaces and the newline around it, in `settings` under its name. Then make the picture with the four settings, with `int` around the seed and the steps, and give back `(pixels != read_png(f"{path}.png")).sum()`. Replace the three `...`.

        The check saves `pictures/lighthouse.png` and `pictures/lighthouse.txt` as the course's `make` does, for seed 2 and 4 steps, and calls `again(pipeline, "pictures/lighthouse")`: 0 should come back. Then four more saved pictures: a prompt with a colon in it and a negative prompt, a harbor at 2 steps, a picture changed by hand in a square of 5 by 5 pixels, and a settings file whose seed was changed by hand. When it is right, the check saves your function in your project, as `work/projects/gen/again.py`.
        """),
        L.task("Read the settings back, make the picture with them, and count the numbers that differ."),
    ])
    return


@app.cell(hide_code=True)
def exercise_again():
    box_again = L.code_box("again", lines=13)
    box_again
    return (box_again,)


@app.cell(hide_code=True)
def check_again(box_again):
    result_again = L.check("again", box_again.value)
    result_again
    return (result_again,)


@app.cell(hide_code=True)
def hints_again():
    L.hints(
        "again",
        [
            "Step 3 of the recipe. The line `seed: 2` with its newline splits at the first colon into `\"seed\"` and `\" 2\\n\"`; `strip()` takes the space and the newline away.",
            "`settings[\"seed\"]` is the text `\"2\"`, and `int(settings[\"seed\"])` the number 2. `pixels != read_png(...)` is `True` where two numbers differ, and `.sum()` counts the `True`s.",
            "`            name, value = line.split(\":\", ___)`, `            settings[name] = value.___()` and `    return (pixels != read_png(f\"{path}.png\")).___()`",
        ],
        why="`line.split(\":\", 1)` keeps a colon in the prompt where it belongs, `int` turns the seed and the steps back into numbers, and `(pixels != read_png(f\"{path}.png\")).sum()` counts the numbers that differ: 0 for the lighthouse, 75 for the square of 5 by 5 pixels with 3 numbers each, and 25,917 of the 27,648 numbers of the stand-in's small picture when the seed in the file was changed.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Make a picture with your own make

    The first button runs your `make` with the real Stable Diffusion 1.5 on your own computer, and saves the picture and its settings in your project, as `work/projects/gen/pictures/` and the name, with `.png` and `.txt`. Until your `make` passes its check, the course's takes its place. After every step you see the rough picture of TAESD, the small decoder of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en). The second button runs your `again` on the files with that name, or the course's until yours passes. Open the `.txt` file in a text editor, change the seed, save it and press the second button again: how many numbers differ now? If you downloaded Stable Diffusion in an earlier lesson, it is already on your computer; loading it took {C.number(C.recorded()["load_seconds"], "en", 1)} seconds in the course's run.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label="Download Stable Diffusion 1.5 (2.3 GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    imagegen.download_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5 is not on your computer yet. The button downloads it once from Hugging Face, at fixed versions, 2.3 GB: `stable-diffusion-v1-5/stable-diffusion-v1-5` under the CreativeML OpenRAIL-M license, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) under openrail++, and TAESD (`madebyollin/taesd`) under the MIT license.*",
        "busy": "**Downloading** {done} of {total} MB …",
        "no_net": "*The download did not work: Hugging Face could not be reached, or the connection broke off. Check your connection, and click again.*",
        "not_pinned": "*The download did not work: the file that came in is not the course's pinned file, so the course threw it away. Click again; if it happens again, report it on GitHub.*",
        "no_room": "*The download did not work: your disk has no room for 2.3 GB. Make room, and click again.*",
        "failed": "*The download did not work ({why}). Click again.*",
    })
    mo.md("*Stable Diffusion 1.5 is downloaded.*")
    return


@app.cell(hide_code=True)
def prompt_box_cell():
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Your prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=2, label="Seed")
    steps_box = mo.ui.number(start=1, stop=8, value=4, label="Steps")
    name_box = mo.ui.text(value="lighthouse", label="Name of the files")
    make_button = mo.ui.run_button(label="Make and save with my make")
    again_button = mo.ui.run_button(label="Make again with my again")
    mo.vstack([prompt_box, negative_box, mo.hstack([seed_box, steps_box, name_box], justify="start"),
               mo.hstack([make_button, again_button], justify="start")])
    return again_button, make_button, name_box, negative_box, prompt_box, seed_box, steps_box


@app.cell(hide_code=True)
def demo_make(box_make, make_button, name_box, negative_box, prompt_box, result_make, seed_box, steps_box):
    if not imagegen.downloaded():
        _out = mo.md("*Download Stable Diffusion 1.5 first, with the button above.*")
    elif not make_button.value:
        _out = mo.md("*Press the first button to make the picture with your `make`.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Write a prompt in the box first.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Give the files a name of letters, digits, `-` and `_`, such as `lighthouse`.*")
    else:
        _mine = result_make.state == "correct"
        _make = C.learner_function(box_make.value, "make") if _mine else C.course_function("make")
        _who = "your `make`" if _mine else "the course's `make`, since yours does not pass its check yet"
        _picture = mo.Html(C.demo_make(_make, prompt_box.value, negative_box.value, int(seed_box.value),
                                       int(steps_box.value), name_box.value,
                                       lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Made with {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def demo_again(again_button, box_again, name_box, result_again):
    if not imagegen.downloaded():
        _out = mo.md("")
    elif not again_button.value:
        _out = mo.md("*Press the second button to make the picture again with your `again`, from its settings file.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Give the files a name of letters, digits, `-` and `_`, such as `lighthouse`.*")
    else:
        mo.output.replace(mo.md("*Making the picture again …*"))
        _mine = result_again.state == "correct"
        _again = C.learner_function(box_again.value, "again") if _mine else C.course_function("again")
        _who = "your `again`" if _mine else "the course's `again`, since yours does not pass its check yet"
        _out = mo.vstack([mo.Html(C.demo_again(_again, name_box.value, L.lang)), mo.md(f"*Made again with {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_other_computer():
    mo.md(r"""
    ### The same picture on another computer?

    On your own computer `again` gives 0, every time. On another computer that is not certain. PyTorch's own documentation says that completely reproducible results are not guaranteed across PyTorch releases or platforms, nor between a processor and a graphics card, even with the same seed. A computer rounds after every addition, so the order of a sum changes its last digit: `(0.1 + 0.2) + 0.3` gives 0.6000000000000001 and `0.1 + (0.2 + 0.3)` gives 0.6. Another processor or another version of PyTorch may add up the 860 million parameters of the denoiser in another order, and over the steps such small differences can change a few pixels, or now and then more. So beside the settings, keep which model made the picture, and with which version of the software: the PNG files of the AUTOMATIC1111 web UI hold a hash of the model, a short fingerprint of its file, beside the seed.

    ### Exercise 3. On another computer
    """)
    return


@app.cell(hide_code=True)
def choice_computer_cell():
    choice_computer = L.choice(
        "computer",
        question="A friend makes your lighthouse again from your settings file, on a laptop with another processor and a newer PyTorch. 312 of the 786,432 numbers differ, each by 1 or 2. What is the most likely cause?",
        options={
            "right": "Rounding: the sums run in another order, so the last digits differ",
            "seed": "The seed gives other random numbers on every computer, so the noise differs",
            "png": "The PNG file lost numbers when it was copied",
            "model": "The model learned something new since your picture",
        },
        correct="right",
        why={
            "right": "Other sums round a little differently, and that changes a few numbers by 1 or 2. Other random numbers would change nearly all of them, as the seed changed by hand did in the check of exercise 2: 25,917 of the 27,648 numbers of a small picture of the stand-in.",
            "seed": "With other starting noise the picture would be a different one: how many numbers differed when the seed in the file was changed by hand?",
            "png": "PNG keeps every number as it is, and a copy of a file is the same file. Where else can two runs of the same settings differ?",
            "model": "A downloaded model stays the same file: it learns nothing while it makes pictures. What else changed, with the laptop and the newer PyTorch?",
        },
    )
    choice_computer
    return (choice_computer,)


@app.cell(hide_code=True)
def text_exercise_sheet():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. A sheet to choose from

        `sheet(rows)` gets pictures in rows: `rows[r][c]` is the picture in row `r` and column `c`, all of the same size, `height` by `width` pixels with `channels` numbers each. It makes one picture of them: an array of `np.zeros`, as high as all rows and as wide as all columns, with every picture copied into its place, which starts at row `r * height` and column `c * width` of `out`. The first line takes `height, width, channels` from `rows[0][0].shape`, `dtype=rows[0][0].dtype` gives the sheet the same kind of numbers as the pictures, and the loops go with `range(len(rows))` through the rows and with `range(len(rows[r]))` through the pictures of a row. Replace the `...`.

        `small_rows`, the course's `SMALL_ROWS`, holds 2 rows of 3 pictures of 2 by 2 pixels, each of one color: every number of the first is 10, of the second 20, up to 60. The check calls `sheet(small_rows)`, which should give an array of the shape (4, 6, 3), with in its first channel `[[10, 10, 20, 20, 30, 30], [10, 10, 20, 20, 30, 30], [40, 40, 50, 50, 60, 60], [40, 40, 50, 50, 60, 60]]`. Then four sheets of its own: one picture 3 pixels high and 2 wide (`one_tall`), 3 rows of 2 pictures 2 high and 3 wide (`wide_3x2`), one row of 4 pictures 3 high and 2 wide (`tall_1x4`), and 4 rows of 4 pictures of one pixel (`tiny_4x4`). When it is right, the check saves your function in your project, as `work/projects/gen/sheet.py`.
        """),
        L.task("Make an empty array for the whole sheet, and copy every picture into its place."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sheet():
    box_sheet = L.code_box("sheet", lines=9)
    box_sheet
    return (box_sheet,)


@app.cell(hide_code=True)
def check_sheet(box_sheet):
    result_sheet = L.check("sheet", box_sheet.value)
    result_sheet
    return (result_sheet,)


@app.cell(hide_code=True)
def hints_sheet():
    L.hints(
        "sheet",
        [
            "Step 4 of the recipe. With 2 rows of 3 pictures of 2 by 2 pixels, the sheet is 2 · 2 = 4 pixels high and 3 · 2 = 6 wide.",
            "`len(rows)` is the number of rows, `len(rows[0])` the number of pictures in a row. The picture in row `r` and column `c` goes to the rows `r * height` up to `(r + 1) * height` of `out`, and the columns `c * width` up to `(c + 1) * width`.",
            "`    out = np.zeros((len(rows) * height, ___ * width, channels), dtype=rows[0][0].dtype)` and `            out[r * height:(r + 1) * height, ___] = rows[r][c]`",
        ],
        why="`np.zeros((len(rows) * height, len(rows[0]) * width, channels), dtype=rows[0][0].dtype)` makes room for every picture, with the same kind of numbers, and `out[r * height:(r + 1) * height, c * width:(c + 1) * width] = rows[r][c]` copies each into its place. The course's sheet of 16 pictures of 96 by 96 pixels becomes one picture of 384 by 384.",
    )
    return


@app.cell(hide_code=True)
def text_after_sheet(box_sheet, result_sheet):
    mo.vstack([
        mo.md(rf"""
        The sheet of the course's run, the lighthouse at 4 seeds and 4 numbers of steps, laid out by your `sheet` once it passes its check, and by the course's until then. Making these 16 pictures took {C.number(C.sheet_seconds() / 60, "en", 1)} minutes:
        """),
        mo.Html(C.framed_sheet(C.learner_sheet(box_sheet.value if result_sheet.state == "correct" else None), L.lang)),
        mo.md(r"""
        Look down a column: every seed keeps its own layout, at every number of steps. Seed 0 has its coast on the left, seeds 1 and 2 a small island in the middle, seed 3 rocks on the right. The steps finish that layout. At 1 step the picture is a blur of streaks, at 2 the shapes are there but soft, and at 4 the lighthouse is sharp. 8 steps take 52 seconds instead of 31, and give a picture that is not better, only a little different: seed 0 gets a second tower, and on the rocks of seed 3 a lighthouse appears.

        ### Exercise 5. What the sheet shows
        """),
    ])
    return


@app.cell(hide_code=True)
def choice_layout_cell():
    choice_layout = L.choice(
        "layout",
        question="What does the sheet of the course's run show about the seed and the number of steps?",
        options={
            "right": "The seed sets the layout; more steps finish that same layout",
            "more": "More steps always make a better picture",
            "colors": "The steps set the layout, and the seed sets nothing but the colors",
            "one": "1 step is enough for a finished picture",
        },
        correct="right",
        why={
            "right": "The seed fixes the starting noise, and the starting noise already holds where the coast and the sea will be. The steps take that noise away; with LCM-LoRA 4 are enough, and 8 only change details. So a sheet of many seeds at few steps is a quick way to find a layout, which you then make at 4 steps.",
            "more": "Compare the rows of 4 and 8 steps: is the picture at 8 better, or only a little different, for 52 seconds instead of 31?",
            "colors": "Look down one column: does the coast move when the steps change, or when the seed changes?",
            "one": "Look at the top row: can you see the lighthouse at 1 step?",
        },
    )
    choice_layout
    return (choice_layout,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The pipeline of [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en) draws all its random numbers from the seed, so the settings of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) fix a picture completely, and your `again` showed it: 0 numbers differ. Your three functions live in your own package `gen`, as the modules of [Your own module: keeping project code in a file](/course/open/py-own-modules?lang=en) do, and the files they write are text and pictures you can open yourself. The next lesson, *Steering with a sketch: ControlNet and adapters*, gives the pipeline a second input beside the prompt, a sketch that sets the layout, where in this lesson only the seed did. In *Project: let CLIP pick the best picture*, your generator makes several seeds and lets CLIP choose.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_computer, choice_layout, result_again, result_make, result_sheet):
    L.wrap_up(result_make, result_again, choice_computer, result_sheet, choice_layout)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
