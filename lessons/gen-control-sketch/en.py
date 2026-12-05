# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-control-sketch. Route: course/route/lessen/generatief.yaml. Checks, the course's recorded run and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-control-sketch", "en")
    C = L.checks   # the course's recorded run of Stable Diffusion with a sketch, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unet():
    quick_unet = L.choice(
        "quick-unet",
        question="The denoiser of Stable Diffusion is a U-Net. What does a U-Net do with the latent it gets?",
        options={
            "right": "It makes it smaller step by step, then larger again",
            "vectors": "It turns it into 77 vectors of 768 numbers, one for each token",
            "pixels": "It makes it 8 times larger on each side, into pixels",
            "same": "It keeps its size, and adds noise at every level",
        },
        correct="right",
        why={
            "right": "Its way down makes the latent smaller in four levels, and its way up larger again, to a guess of the noise of the same size. In this lesson a second input goes into that way down.",
            "vectors": "That is what the text encoder does with the prompt. What does the denoiser do with the latent? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "pixels": "That is the decoder's job, once, at the end. What does the denoiser do at every step? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "same": "The noise comes from `torch.randn`, between the steps. What happens to the size of the latent inside the U-Net? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
        },
    )
    quick_unet
    return (quick_unet,)


@app.cell(hide_code=True)
def quick_check_cross():
    quick_cross = L.choice(
        "quick-cross",
        question="How does the denoiser of Stable Diffusion read the prompt?",
        options={
            "right": "Each place of the latent looks at the prompt's vectors: cross-attention",
            "noise": "The prompt is added to the starting noise, before step 1",
            "decoder": "The decoder reads the prompt at the end, after the last step",
            "again": "The text encoder runs again at every step, and changes the latent itself before the U-Net",
        },
        correct="right",
        why={
            "right": "At 16 places in the U-Net every place of the latent looks at the 77 vectors of the prompt and takes in what fits it. IP-Adapter, in this lesson, adds a second cross-attention beside each of those.",
            "noise": "The starting noise comes from the seed alone. Where in the denoiser does the prompt come in? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "decoder": "The decoder turns the last latent into pixels and reads no prompt. Which part reads the vectors at every step? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
            "again": "The text encoder runs once per picture. How does the denoiser use its vectors? See [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en).",
        },
    )
    quick_cross
    return (quick_cross,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A prompt says what should be in a picture, and hardly where. Words such as *on the left* or *low* are a few of the 77 tokens, and no prompt can say how tall a tower should be or at which height the horizon lies. People who design a poster, a room or a scene in a game often know the layout before the details. ControlNet and the smaller T2I-Adapter give Stable Diffusion a second input, such as a sketch, the edges in a photo or a depth map, that steers the layout while the prompt decides the rest; IP-Adapter takes an example picture as part of the prompt. In this lesson you draw a sketch with NumPy, work out where the adapter's output goes into the U-Net, write the line that adds it, and make pictures on your own computer that follow your own sketch.

    **An everyday example.** A coloring page gives the lines, and whoever colors it chooses the colors: the same page can become a lighthouse at sunset or a tower in the snow. The sketch is the coloring page, and the prompt chooses the rest.
    """)
    return


@app.cell(hide_code=True)
def predict_time():
    _r = C.recorded()
    _lo, _hi = C.step_range()
    guess_time = L.guess(
        "time",
        question="The T2I-Adapter has 77 million parameters, the U-Net 860 million. How much longer did a picture with a sketch take in the course's run, with its 4 steps?",
        options={
            "right": "Hardly longer: the adapter runs once, in under a second",
            "tenth": "About a tenth longer, as the adapter is about a tenth of the U-Net",
            "double": "About twice as long, as the U-Net now reads two inputs",
            "four": "About 4 times as long, since every step runs the adapter beside the U-Net and then the U-Net itself",
        },
        reveal=f"**Hardly longer: the adapter runs once, in under a second.** In the course's run the adapter took {C.number(_r['adapter_seconds'], 'en', 2)} seconds, once per picture: the sketch is the same at every step, so its four maps are made before the first step and added at each. Every step of the denoiser took between {C.number(_lo, 'en', 1)} and {C.number(_hi, 'en', 1)} seconds, with a sketch or without. A ControlNet costs more: its copy of the U-Net's way down, {C.millions('unet_down', 'en')} million parameters, runs at every step.",
    )
    guess_time
    return (guess_time,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A second input.** A **ControlNet**, a **T2I-Adapter** and an **IP-Adapter** each add a second input to a diffusion model that has already learned to make pictures. The model itself stays frozen: its parameters do not change, and only the new part learns, from pairs of a picture and its second input, such as a photo and the edges in it. So the new part is small and cheap to train, and one Stable Diffusion can take many of them. Such a small trained part on a frozen model is an adapter; LCM-LoRA, which lets the denoiser take 4 steps, is one too.
        """),
        mo.Html(C.ways_html("en")),
        mo.md(r"""
        - **ControlNet** (Lvmin Zhang, Anyi Rao and Maneesh Agrawala at Stanford, 2023) makes a trainable copy of the U-Net's way down, its 12 blocks and its middle block, and gives it the sketch beside the latent. The outputs of the copy are added to the frozen U-Net where its way down hands its features to the way up, each through a **zero convolution**: a convolution of 1 by 1 whose weights and bias start at 0. At the start of training the copy then adds exactly nothing, and the model makes the same pictures as before; training moves the zeros a little at a time. There is a ControlNet for each kind of input: edges, depth maps, straight lines, segmentation maps and sketches drawn by hand. The copy runs beside the U-Net at every step.
        - The **T2I-Adapter** (Chong Mou and colleagues at Peking University and Tencent, 2023) is a small network of its own, with 77 million parameters, about 300 MB. It turns the sketch into four maps, one for each level of the U-Net's way down and of the shape of the U-Net's features at that level, and the U-Net adds them to those features at every step. Since the sketch stays the same, the adapter needs one run per picture, and adapters for several inputs can be combined by adding their maps.
        - **IP-Adapter** (Hu Ye and colleagues at Tencent AI Lab, 2023) takes an example picture as part of the prompt: IP stands for image prompt. CLIP's image encoder turns the picture into vectors, and every cross-attention of the U-Net gets a second cross-attention beside it that looks only at those vectors: **decoupled cross-attention**. Only the new cross-attentions learn, 22 million parameters. An IP-Adapter can be combined with a ControlNet, which then adds the layout.

        **Strength.** The maps can be multiplied by a number before the U-Net adds them: the strength. At 0 the sketch does nothing, at 1 it steers with the whole map, and in between it steers less. Diffusers calls it `adapter_conditioning_scale`, with 1.0 as its default.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **ControlNet** | a trainable copy of the way down of a frozen U-Net that reads a second input, such as a sketch, and adds its outputs to the U-Net through zero convolutions | a ControlNet for edges |
        | **zero convolution** | a convolution of 1 by 1 whose weights and bias start at 0, so that a new part adds nothing at the start of training | where a ControlNet joins the U-Net |
        | **T2I-Adapter** | a small network that turns a second input into maps of the shapes of the U-Net's levels, which the U-Net adds to its way down | TencentARC's adapter for sketches, 77 million parameters |
        | **IP-Adapter** | an addition that takes an example picture as part of the prompt, through a second cross-attention beside each cross-attention | a photo of a teapot in new scenes |
        | **decoupled cross-attention** | a second cross-attention beside each cross-attention of the U-Net, which looks only at the vectors of the example picture | in IP-Adapter |
        | adapter | a small trained part on a frozen model, which can be added or left out | LCM-LoRA, a T2I-Adapter |
        | frozen | of a model: its parameters do not change while a new part learns | the U-Net of Stable Diffusion, beside a ControlNet |
        | sketch | here: white lines on a dark picture, 1 on a line and 0 elsewhere, as large as the picture | 512 by 512 numbers |
        | strength | the number the maps are multiplied by before the U-Net adds them | from 0 to 1; `adapter_conditioning_scale` in Diffusers |
        | `sketch[a:b, c:d] = 1.0` | sets the rows from `a` up to `b` and the columns from `c` up to `d` to 1, in the array itself | `sketch[318:322, :] = 1.0` |
        | `zip(a, b)` | goes through two lists side by side, a pair at a time | `for feature, map_ in zip(features, maps)` |

        The slider goes through the course's run of the lighthouse of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en), seed 0, with TencentARC's T2I-Adapter for sketches and the course's sketch: a horizon below the middle and the outline of a tower on the left. At each stop the maps are multiplied by a different strength.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_strength_cell():
    def _frame(s):
        return C.explore_frame(float(s), L.lang)

    explore_strength = L.explore("strength", "strength", _frame, start=0.0, values=list(C.STRENGTHS), role="",
                                 task="Go from strength 0 to 1. From which strength does the lighthouse stand inside the outline of the sketch?")
    explore_strength
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.vstack([
        mo.md(r"""
        At strength 0 the picture is the lighthouse of *Inside Stable Diffusion*, pixel for pixel: the maps times 0 add nothing. From 0.5 the horizon lies where the sketch draws it, and from 0.75 the lighthouse stands in the outline. The higher the strength, the more the picture follows the sketch and the less the prompt decides by itself: at 1 the cliff of the rocky coast is gone. The same sketch with two more prompts, and the tower moved to the right, at the strengths 0.75 and 1:
        """),
        mo.Html(C.prompts_html("en")),
        mo.md(r"""
        At 0.75 the outline becomes a tower of bricks on a snowy hill, a rocket on a dark plain, and a lighthouse on the right: the sketch says where, the prompt what. At 1 the stone tower and the rocket become dark blocks. A bare rectangle says nothing about windows or a point, and at full strength the picture keeps to the lines of the box, with little left for the prompt to decide. A sketch with more detail, or a lower strength, leaves more to the prompt. And the time it all takes:
        """),
        mo.Html(C.times_html("en")),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To steer a picture with a sketch through a T2I-Adapter:

    1. Draw the sketch, as large as the picture: 0 for dark, 1 on a line.
    2. Run the adapter once on the sketch: four maps, of the shapes of the four levels of the U-Net's way down.
    3. Make the picture as before. At every step, at the end of each level of its way down, the U-Net adds the map of that level, times the strength, to its features.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 of the recipe, with the horizon of the course's sketch. The cell makes a dark sketch of 512 by 512 with `np.zeros`, and sets 4 rows from row 318 to 1 with a slice: `sketch[318:322, :]` takes those rows, and the `:` after the comma takes every column. `sketch.sum()` adds up all numbers of the sketch. Run the cell.
    """)
    return


@app.cell
def example_horizon():
    import numpy as np

    sketch = np.zeros((512, 512))     # a dark sketch: 0 everywhere
    sketch[318:322, :] = 1.0          # the horizon: rows 318 to 321, every column
    print(sketch.shape, sketch.sum())
    print(sketch[316:324, 0])         # rows 316 to 323 of the first column
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The sum is 2,048: 4 rows of 512 ones. Rows 318 to 321 are 1, the rows above and below them 0: a slice stops one place before its second number, so `318:322` takes 4 rows. Row 318 lies at 62% of the height of the picture, a bit below the middle, where the horizon of the course's pictures lies from strength 0.5 on.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_outline():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The outline of the tower

        `outline(sketch, top, left, bottom, right, width)` draws the outline of a box in `sketch`: four strips of 1.0, each `width` pixels thick, inside the rows from `top` to `bottom` and the columns from `left` to `right`. As in a slice, `bottom` and `right` themselves lie just outside the box. The top edge is there already. In the other three lines, replace the `...` in `sketch[...]` with the rows and columns of that edge, and keep `return sketch` at the end.

        The check calls `outline(C.BLANK, 2, 3, 8, 10, 1)`: a dark sketch of 10 rows of 12 numbers, with a box from row 2 to 8 and from column 3 to 10. Then four more, among them the tower of the course's sketch, `outline(C.HORIZON, 120, 100, 322, 160, 4)`, on a sketch with only the horizon.
        """),
        L.task("Draw the outline of a box in a sketch with NumPy."),
    ])
    return


@app.cell(hide_code=True)
def exercise_outline():
    box_outline = L.code_box("outline", lines=7)
    box_outline
    return (box_outline,)


@app.cell(hide_code=True)
def check_outline(box_outline):
    result_outline = L.check("outline", box_outline.value)
    result_outline
    return (result_outline,)


@app.cell(hide_code=True)
def hints_outline():
    L.hints(
        "outline",
        [
            "A box has four edges. The top edge takes the first `width` rows of the box, from `top`, across its columns from `left` to `right`. The bottom edge is the same at the other end.",
            "The bottom edge takes the last `width` rows before `bottom`: from `bottom - width` up to `bottom`. The left and right edges take every row of the box, `top:bottom`, and `width` columns at their side.",
            "`    sketch[bottom - width:bottom, left:right] = 1.0`, `    sketch[top:bottom, left:___] = 1.0` and `    sketch[top:bottom, ___:right] = 1.0`",
        ],
        why="`sketch[bottom - width:bottom, left:right]`, `sketch[top:bottom, left:left + width]` and `sketch[top:bottom, right - width:right]` draw the other three edges. The corners get a 1 twice, which does no harm. For the course's tower that gives an outline of 60 by 202 pixels, 4 thick, standing on the horizon.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_maps():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A map for every level

        The U-Net's way down has four levels. The first works at the size of the latent, 64 by 64 places for a picture of 512 by 512, with 320 channels; each next level is half as large on each side, with 640, 1,280 and 1,280 channels. The adapter makes one map for each level, of exactly that shape, so that the U-Net can add it. `map_shapes(size)` gives the four shapes for a picture of `size` by `size` pixels, the way `torch.randn` takes a shape: 1 for the batch, the channels `c`, and `side` twice. `channels` holds the four numbers of channels, and `side` starts at the side of the latent. In the loop, replace the two `...`: add the shape to `shapes` with `shapes.append`, and halve `side` with `//`.

        The check calls `map_shapes(512)`. Then five more sizes.
        """),
        L.task("Work out the shapes of the adapter's four maps."),
    ])
    return


@app.cell(hide_code=True)
def exercise_maps():
    box_maps = L.code_box("maps", lines=8)
    box_maps
    return (box_maps,)


@app.cell(hide_code=True)
def check_maps(box_maps):
    result_maps = L.check("maps", box_maps.value)
    result_maps
    return (result_maps,)


@app.cell(hide_code=True)
def hints_maps():
    L.hints(
        "maps",
        [
            "The first map has the side of the latent itself: `side` before any halving. After each map the next level is half as large.",
            "A shape is a tuple: 1, the channels `c`, and `side` twice. Halve with `//`, so that `side` stays a whole number.",
            "`        shapes.append((1, ___, side, side))` and `        side = side // ___`",
        ],
        why="`shapes.append((1, c, side, side))` and then `side = side // 2` give (1, 320, 64, 64), (1, 640, 32, 32), (1, 1280, 16, 16) and (1, 1280, 8, 8) for 512: the shapes of the maps the course's adapter made in the run, and of the U-Net's features at the end of each level of its way down.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Adding the maps

        At every step, at the end of each level of its way down, the U-Net adds the adapter's map of that level to its own features, times the strength. `steer(features, maps, strength)` does that for every level: `features` holds the U-Net's features of the levels, and `maps` the maps of the same levels, in the same order. `zip(features, maps)` goes through the two lists side by side, a `feature` and its `map_` at a time; `map_` ends in a `_`, since `map` is already a name in Python. Replace the `...` with the steered level, which `steered.append` adds to `steered`.

        The check calls `steer(C.FEATURES, C.MAPS, 0.5)`: two levels of a small U-Net, the tensors (1.0, 2.0) and (3.0, 4.0, 5.0), with the maps (0.4, −0.2) and (1.0, 0.0, −1.0). Then the strengths 0 and 1, four levels with the shapes of a tiny U-Net, and the two lists swapped. In the demo after this exercise, the U-Net of the course runs your `steer` at every level and every step.
        """),
        L.task("Add the maps to the levels of the U-Net, times the strength."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=6)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "The U-Net's own features stay, and the map comes on top of them. With strength 0 the result should be `feature` itself.",
            "Multiply the map by `strength`, then add it to `feature`. Two tensors of the same shape add place by place.",
            "`        steered.append(feature + ___ * map_)`",
        ],
        why="`feature + strength * map_` gives (1.2, 1.9) and (3.5, 4.0, 4.5) for the check's levels at strength 0.5. With the real maps the U-Net's features at the first level are 2 × 320 × 64 × 64, one for the negative prompt and one for the prompt, and the map is 1 × 320 × 64 × 64: with broadcasting PyTorch adds the one map to both.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Make a picture with your own sketch

    Set the tower and the horizon with the sliders, and press the button: Stable Diffusion 1.5 makes a picture on your own computer that follows your sketch. Your `outline` draws the tower, and the U-Net adds the maps with your `steer`; until they pass their checks, the course's functions take their place. In the course's run a picture took about {C.number(C.runs()["strength-1"]["seconds"], "en")} seconds on a processor with four cores, and the model needs about 6 GB of memory. If you downloaded Stable Diffusion in an earlier lesson of this domain, only the T2I-Adapter is still needed, 308 MB.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download Stable Diffusion 1.5 and the T2I-Adapter ({C.number(imagegen.size_mb(adapter=True) / 1000, 'en', 1)} GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    imagegen.download_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5 or the T2I-Adapter is not on your computer yet. The button downloads what is missing, once, from Hugging Face, at fixed versions: `stable-diffusion-v1-5/stable-diffusion-v1-5` under the CreativeML OpenRAIL-M license, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) under openrail++, TAESD (`madebyollin/taesd`) under the MIT license, and the T2I-Adapter for sketches (`TencentARC/t2iadapter_sketch_sd15v2`, 308 MB) under the Apache 2.0 license.*",
        "busy": "**Downloading** {done} of {total} MB …",
        "no_net": "*The download did not work: Hugging Face could not be reached, or the connection broke off. Check your connection, and click again.*",
        "not_pinned": "*The download did not work: the file that came in is not the course's pinned file, so the course threw it away. Click again; if it happens again, report it on GitHub.*",
        "no_room": "*The download did not work: your disk has no room for the files. Make room, and click again.*",
        "failed": "*The download did not work ({why}). Click again.*",
    }, adapter=True)
    mo.md("*Stable Diffusion 1.5 and the T2I-Adapter are downloaded.*")
    return


@app.cell(hide_code=True)
def controls_cell():
    left_slider = mo.ui.slider(0, C.SIZE - C.TOWER_WIDE - 4, step=4, value=C.TOWER[1], show_value=True, label="Left side of the tower")
    top_slider = mo.ui.slider(8, 480, step=4, value=C.TOWER[0], show_value=True, label="Top of the tower")
    horizon_slider = mo.ui.slider(100, 500, step=2, value=C.HORIZON, show_value=True, label="Row of the horizon")
    strength_slider = mo.ui.slider(0.0, 1.0, step=0.05, value=1.0, show_value=True, label="Strength")
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Your prompt", rows=2, full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Make the picture with my sketch")
    mo.vstack([left_slider, top_slider, horizon_slider, strength_slider, prompt_box, seed_box, make_button])
    return horizon_slider, left_slider, make_button, prompt_box, seed_box, strength_slider, top_slider


@app.cell(hide_code=True)
def sketch_cell(box_outline, horizon_slider, left_slider, result_outline, top_slider):
    _mine = result_outline.state == "correct"
    _outline = C.learner_function(box_outline.value, "outline") if _mine else C.outline
    mo.Html(C.sketch_html(_outline, _mine, left_slider.value, top_slider.value, horizon_slider.value, L.lang))
    return


@app.cell(hide_code=True)
def demo_picture(box_outline, box_steer, horizon_slider, left_slider, make_button, prompt_box, result_outline,
                 result_steer, seed_box, strength_slider, top_slider):
    if not imagegen.downloaded(adapter=True):
        _out = mo.md("*Download Stable Diffusion 1.5 and the T2I-Adapter first, with the button above.*")
    elif not make_button.value:
        _out = mo.md("*Press the button to make the picture with your sketch.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Write a prompt in the box first.*")
    else:
        _outline = C.learner_function(box_outline.value, "outline") if result_outline.state == "correct" else C.outline
        _mine = result_steer.state == "correct"
        _steer = C.learner_function(box_steer.value, "steer") if _mine else C.steer
        _who = "your `steer`" if _mine else "the course's `steer`, since yours does not pass its check yet"
        _picture = mo.Html(C.demo(_outline, _steer, left_slider.value, top_slider.value, horizon_slider.value,
                                  strength_slider.value, prompt_box.value, int(seed_box.value),
                                  lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*The maps were added with {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_diffusers():
    mo.md(r"""
    ### The same in Diffusers

    In Diffusers, the package of Hugging Face for diffusion models, a T2I-Adapter comes in beside the parts of Stable Diffusion. With the sketch as a picture in gray, it looks like this. You do not need to run it, since Diffusers is not part of the course:

    ```python
    import torch
    from diffusers import StableDiffusionAdapterPipeline, T2IAdapter
    from PIL import Image

    adapter = T2IAdapter.from_pretrained("TencentARC/t2iadapter_sketch_sd15v2")
    pipe = StableDiffusionAdapterPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", adapter=adapter)
    sketch_image = Image.fromarray((sketch * 255).astype("uint8"))   # the sketch as a picture in gray
    image = pipe("a lighthouse on a rocky coast, watercolor, at sunset", image=sketch_image,
                 adapter_conditioning_scale=1.0, generator=torch.manual_seed(0)).images[0]
    ```

    `T2IAdapter.from_pretrained` downloads the adapter, and `StableDiffusionAdapterPipeline` holds it beside the parts of Stable Diffusion. `image` is the sketch, and `adapter_conditioning_scale` the strength: Diffusers multiplies the adapter's maps by it before the U-Net adds them, as your `steer` does. With a list of adapters, each with a weight of its own, several inputs steer at once. The course's own code, in `everything_ai.stable_diffusion`, writes the adapter out in PyTorch with the same name for every layer, so the downloaded file fits without changes.

    ### Exercise 4. Which addition?
    """)
    return


@app.cell(hide_code=True)
def choice_example_cell():
    choice_example = L.choice(
        "example",
        question="You designed a teapot and have one photo of it. You want pictures of that teapot in new scenes, each from its own prompt. Which addition fits best?",
        options={
            "right": "IP-Adapter, with the photo beside each prompt",
            "sketch": "A T2I-Adapter for sketches, with the outline of the teapot",
            "prompt": "A longer prompt that describes the teapot in detail",
            "edges": "A ControlNet for edges, with the edges of the photo, so that every picture keeps the layout of the photo",
        },
        correct="right",
        why={
            "right": "IP-Adapter reads the photo through CLIP's image encoder and a second cross-attention, so the pictures take on what the teapot looks like, while each prompt sets the scene. A ControlNet beside it could add a layout too.",
            "sketch": "An outline gives the shape and the place, but not the colors or the pattern of the teapot. Which addition reads what the photo shows?",
            "prompt": "Words get close, but rarely to that one teapot. Which addition takes the photo itself as part of the prompt?",
            "edges": "The edges of the photo fix its layout in every picture, so the scenes can hardly change. Which addition takes what the teapot looks like, and leaves the scene to the prompt?",
        },
    )
    choice_example
    return (choice_example,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The U-Net of [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en) gets a second input here: a T2I-Adapter adds maps to its way down, a ControlNet a copy of that way down, and an IP-Adapter a second cross-attention beside the one that reads the prompt, the attention of [Attention: every word looks at the others](/course/open/attn-idea?lang=en). The prompt of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) still says what is in the picture, and the sketch now says where. The sketch is an array of NumPy, drawn with the slices of [Selecting parts of an array](/course/open/np-indexing?lang=en), and the one map that goes to both rows of the U-Net is the broadcasting of [Broadcasting](/course/open/np-broadcasting?lang=en). The adapter loads its downloaded weights as in [Using a pretrained model](/course/open/torch-pretrained?lang=en), while Stable Diffusion keeps its own. Next in this domain, *Pictures and words in one space: CLIP* shows how CLIP's image encoder and text encoder learned to put a picture and its caption close together: the vectors IP-Adapter reads.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_example, result_maps, result_outline, result_steer):
    L.wrap_up(result_outline, result_maps, result_steer, choice_example)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
