# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-latent-diffusion. Route: course/route/lessen/generatief.yaml. Checks, the course's recorded run and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-latent-diffusion", "en")
    C = L.checks   # the course's recorded run of Stable Diffusion, the stand-in parts and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [From noise to a picture, step by step](/course/open/gen-denoising?lang=en) and [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_denoiser():
    quick_denoiser = L.choice(
        "quick-denoiser",
        question="The network of the spiral got a noisy point and its level. What did it give back?",
        options={
            "right": "Its guess of the noise in the point",
            "clean": "The clean point, in one step from any level",
            "level": "The level the point was at",
            "fresh": "New noise from `torch.randn`, to mix into the point for the next level",
        },
        correct="right",
        why={
            "right": "It guessed the noise, and the way back worked out the clean point from that guess. The denoiser of Stable Diffusion does the same, in a small image of numbers instead of a point.",
            "clean": "The way back worked out the clean point, but from something the network gave. What did its loss compare? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
            "level": "The level went in, beside the point. What came out, and what did the loss compare it with? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
            "fresh": "The way back of the spiral drew no new noise at all. What did the network guess? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
        },
    )
    quick_denoiser
    return (quick_denoiser,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="You keep the prompt, the negative prompt and the settings, and change only the seed. What changes?",
        options={
            "right": "The random numbers the picture starts from, and so the picture",
            "prompt": "How the model reads the prompt",
            "steps": "The number of steps the model takes",
            "nothing": "Nothing, since the same prompt with the same settings always gives the same picture",
        },
        correct="right",
        why={
            "right": "The seed fixes the random numbers the picture starts from. In this lesson you see where they go in: a small image of noise, drawn with `torch.randn` right after the seed is set.",
            "prompt": "The prompt is read the same way for every seed. What does the seed decide? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
            "steps": "The steps are a setting of their own, 4 in the course's pipeline. What does the seed decide? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
            "nothing": "Four seeds gave four different lighthouses for one prompt. Where did they differ? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [From noise to a picture, step by step](/course/open/gen-denoising?lang=en) a network went back from pure noise to points in a spiral: 2 numbers per point, 50 steps, and a spiral that came out on its own. A picture of 512 by 512 pixels has 786,432 numbers, the denoiser of Stable Diffusion has 860 million parameters, and the picture should follow a prompt. Stable Diffusion handles both with three parts: a text encoder turns the prompt into vectors, a denoiser removes noise from a small image of 16,384 numbers while it reads those vectors, and a decoder makes the pixels at the end. Many image and video generators are built this way. In this lesson you take the three parts apart, write the loop that joins them, and run it on your own computer.

    **An everyday example.** An architect does not try out a house with bricks. The house is drawn first, on a sheet of paper at a small scale, where a change costs a stroke of the pencil; only when the drawing is right does a builder turn it into a house. Stable Diffusion draws in a small image of numbers, and the decoder is its builder.
    """)
    return


@app.cell(hide_code=True)
def predict_time():
    guess_time = L.guess(
        "time",
        question="In the course's run a picture of the lighthouse took about 35 seconds. Which part took most of that time?",
        options={
            "right": "The denoiser, with its 4 steps",
            "decoder": "The decoder, which makes the 786,432 numbers of the picture",
            "encoder": "The text encoder, which reads the prompt",
            "same": "All three about the same",
        },
        reveal="**The denoiser, with its 4 steps:** 24.9 of the 35.3 seconds, about 6 per step. The decoder is not far behind: 10.3 seconds for a single pass, as long as almost two steps of the denoiser, since its last layers work on all 512 by 512 places of the picture, with 128 numbers or more at each. The text encoder took 0.1 seconds.",
    )
    guess_time
    return (guess_time,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Diffusion in a small space.** A **latent diffusion model** is a diffusion model that removes noise not from the picture but from a **latent**, a small image of numbers from which a decoder makes the picture. For Stable Diffusion 1.5 a picture of 512 by 512 pixels has a latent of 64 by 64 places with 4 numbers at each, its 4 channels: one place stands for 8 by 8 pixels. That is 16,384 numbers instead of 786,432, 48 times fewer, and every step of the denoiser works on that small latent. In 2021 Robin Rombach and colleagues showed that pictures lose little this way.

        The latent comes from an **autoencoder**, a network trained to shrink a picture to a latent with its encoder and to make the picture again with its decoder. Stable Diffusion uses the two halves apart: training shrinks the training pictures to latents and mixes noise into those, and making a picture needs only the decoder, at the end. A picture takes three parts:
        """),
        mo.Html(C.parts_html("en")),
        mo.md(r"""
        - The **text encoder** turns the prompt into vectors, as the embeddings of [Embeddings: meaning as coordinates](/course/open/ml-embeddings-idea?lang=en) turn words into coordinates. Stable Diffusion uses CLIP's, with 123 million parameters: the 77 tokens of the prompt each become a vector of 768 numbers that knows the words around it. It runs once per picture, for the prompt and for the negative prompt.
        - The **denoiser** is a **U-Net**, a network that makes its input smaller step by step and then larger again, with 860 million parameters, built from the convolutions of [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en), and it guesses the noise in the latent, as the network of the spiral did. It reads the prompt through **cross-attention**, attention in which one thing looks at another: as in [Attention: every word looks at the others](/course/open/attn-idea?lang=en), every place of the latent looks at the 77 vectors and takes in what fits it, at 16 places in the U-Net.
        - The **decoder** of the autoencoder turns the last latent into the picture, 512 by 512 pixels with 3 colors each.

        **Guidance.** At every step the denoiser guesses the noise twice: ε₋ for the negative prompt and ε₊ for the prompt. Guidance, with the number g, goes from the first guess past the second:
        """),
        L.formula(r"\varepsilon = \varepsilon_- + g\,(\varepsilon_+ - \varepsilon_-)"),
        mo.md(r"""
        With g = 1 that is the guess for the prompt, and the negative prompt does nothing; the course's pipeline uses g = 2.

        **Four levels of a thousand.** Stable Diffusion was trained with noise at 1,000 levels, from 0 to 999. With LCM-LoRA it takes 4 steps, at the levels 999, 759, 499 and 259. Each step guesses the clean latent, and for every step but the last it mixes fresh noise back in, down to the level of the next step: at level 759 a share of 0.05 of the picture is left, at 499 0.28 and at 259 0.66. Unlike the way back of the spiral, these steps draw new noise from `torch.randn`. So the seed is set once, before the starting noise, and then the same seed gives the same picture.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **latent diffusion model** | a diffusion model that removes noise from the small latent of an autoencoder instead of from the picture, with a decoder that makes the picture at the end | Stable Diffusion |
        | **latent** | the small image of numbers the denoiser works on, and from which the decoder makes the picture | 1 × 4 × 64 × 64 for a picture of 512 by 512 |
        | **autoencoder** | a network that shrinks its input with an encoder and makes it again with a decoder | the autoencoder of Stable Diffusion, 8 times smaller on each side |
        | **text encoder** | the part that turns a text, such as a prompt, into vectors the rest of the model reads | CLIP's text encoder: 77 vectors of 768 numbers |
        | **cross-attention** | attention in which one thing looks at another: each place of the latent at the vectors of the prompt | in the U-Net of Stable Diffusion |
        | **Diffusers** | the package of Hugging Face for diffusion models: a pipeline object holds the parts and runs the loop | `StableDiffusionPipeline` |
        | **recaptioning** | having a captioning model write new captions for the pictures a model trains on | the captions of DALL-E 3 |
        | caption | the text that goes with a picture | the alt text of a picture on a web page |
        | g, guidance | how far the step goes from the guess for the negative prompt, past the guess for the prompt | 2 in the course's pipeline |
        | `torch.manual_seed(seed)` | sets the random numbers of PyTorch, so that `torch.randn` gives the same numbers after the same seed | `torch.manual_seed(0)` |
        | `latent.numel()` | the number of numbers in a tensor | 16,384 for the latent of 512 by 512 |

        The slider goes through the course's run of the lighthouse of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en), seed 0: the latent before step 1 and after each step, as its 4 channels in gray, from dark at −3.2 to light at 3.2, and the picture the decoder makes of it.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_latent_cell():
    def _frame(i):
        return C.explore_frame(int(i), L.lang)

    explore_latent = L.explore("latent", "steps done", _frame, start=0, values=C.MOMENTS, role="",
                               task="Go from the starting noise to step 4. After which step can you first see the lighthouse, in the channels and in the decoder's picture?")
    explore_latent
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.vstack([
        mo.md(r"""
        After step 1 the latent is at level 759, where only 5% is picture, and you can hardly see anything. After step 2, at level 499, the coast and the lighthouse show through the noise, and after step 3 they are clear. After step 4 the noise is gone, and the channels look like a small, rough version of the picture: each place of the latent stands for a patch of 8 by 8 pixels, and the decoder fills in the detail.

        Where the time goes, in the same run:
        """),
        mo.Html(C.times_html("en")),
        mo.md(r"""
        Each step of the denoiser takes about 6 seconds: a network with 860 million parameters, run on 2 latents, one for the negative prompt and one for the prompt. On the 786,432 numbers of the picture itself, every step would cost far more.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To make a picture with a latent diffusion model:

    1. Run the text encoder once, on the prompt and the negative prompt: 2 times 77 vectors of 768 numbers.
    2. Set the seed, and draw the starting noise in the shape of the latent: 1 × 4 × 64 × 64 for 512 by 512 pixels.
    3. Take the steps of the denoiser, each from the latent the step before gave: guess the noise for the negative prompt and for the prompt, mix the two guesses with guidance, and step down to the next level.
    4. Run the decoder once, on the last latent: that is the picture.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe, and how many numbers it holds. The cell sets seed 0, draws the starting noise of the course's run with `torch.randn`, and counts its numbers with `latent.numel()`; `//` divides into a whole number, and `latent[0, :, 0, 0]` takes the 4 channels of the place at the top left. Run the cell.
    """)
    return


@app.cell
def example_latent():
    import torch

    torch.manual_seed(0)
    latent = torch.randn((1, 4, 64, 64))   # the starting noise of seed 0
    print(latent.shape, latent.numel())
    picture = 512 * 512 * 3                 # the numbers of a picture of 512 by 512 pixels
    print(picture, picture // latent.numel())
    print(latent[0, :, 0, 0])               # the 4 numbers of the place at the top left
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The latent has 16,384 numbers and the picture 786,432: 48 times more. The ratio is the same for every size, since the picture has 3 colors where the latent has 4 channels, on 8 × 8 = 64 times more places. The 4 numbers at the top left (−1.13, 1.95, 0.27 and −1.09) are where the place that becomes the top left 8 by 8 pixels of the lighthouse starts: the same starting noise as at the start of the slider.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shape():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The shape of the latent

        `latent_shape(width, height)` gets the size of a picture in pixels and gives the shape of its latent, the way `torch.randn` takes a shape: 1 for one picture, the 4 `channels`, then the height and the width, each divided by the `factor` 8. Replace the `...` after `return`. Use `//`, which divides into a whole number.

        The check calls `latent_shape(768, 512)`: a picture 768 pixels wide and 512 high. Then five more sizes.
        """),
        L.task("Work out the shape of the latent for a picture."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shape():
    box_shape = L.code_box("shape", lines=5)
    box_shape
    return (box_shape,)


@app.cell(hide_code=True)
def check_shape(box_shape):
    result_shape = L.check("shape", box_shape.value)
    result_shape
    return (result_shape,)


@app.cell(hide_code=True)
def hints_shape():
    L.hints(
        "shape",
        [
            "Step 2 of the recipe needs this shape. A tensor of PyTorch holds a picture as rows, then columns: the height comes before the width.",
            "One place of the latent stands for 8 by 8 pixels, so each side is its pixels divided by 8: `512 // 8` is 64. The batch of one picture comes first, then the channels.",
            "`    return (1, ___, height // factor, ___ // factor)`",
        ],
        why="`(1, channels, height // factor, width // factor)` gives (1, 4, 64, 96) for 768 by 512: 24,576 numbers, 48 times fewer than the 1,179,648 numbers of the picture. The ratio is always 48: 3 colors against 4 channels, on 64 times fewer places.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_guide():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Guidance

        At every step the denoiser guesses the noise twice: `noise_negative` for the negative prompt and `noise_prompt` for the prompt. `guide(noise_negative, noise_prompt, guidance)` mixes them with the formula of *The idea*: it starts at `noise_negative` and goes `guidance` times the `difference` from `noise_negative` to `noise_prompt`. Replace the two `...`.

        The check calls `guide(C.NEG, C.POS, 2.0)`: two guesses of 2 numbers, (0.2, −0.4) for the negative prompt and (0.5, 0.1) for the prompt. Then guidance 1, guidance 0, the two guesses swapped, and guesses of the shape 1 × 4 × 2 × 2 with guidance 7.5.
        """),
        L.task("Write guidance: away from the negative prompt, past the prompt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guide():
    box_guide = L.code_box("guide", lines=4)
    box_guide
    return (box_guide,)


@app.cell(hide_code=True)
def check_guide(box_guide):
    result_guide = L.check("guide", box_guide.value)
    result_guide
    return (result_guide,)


@app.cell(hide_code=True)
def hints_guide():
    L.hints(
        "guide",
        [
            "The step starts at the guess for the negative prompt and goes in the direction of the guess for the prompt. With guidance 1 it should land exactly on `noise_prompt`.",
            "`difference` is `noise_prompt` minus `noise_negative`. Then go `guidance` times that far, from `noise_negative`.",
            "`    difference = noise_prompt - ___` and `    return ___ + guidance * difference`",
        ],
        why="`noise_negative + guidance * (noise_prompt - noise_negative)` gives (0.8, 0.6) for guidance 2: from the guess for the negative prompt, twice the way to the guess for the prompt. The course's pipeline mixes the two guesses with this line, at every step.",
    )
    return


@app.cell(hide_code=True)
def text_after_guide():
    mo.vstack([
        mo.md(r"""
        The harbor of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) with the negative prompt *boats*, at three guidances:
        """),
        mo.Html(C.guidance_html("en")),
        mo.md(r"""
        With guidance 1 the negative prompt does nothing: there are boats on the water. The denoiser then needs only one guess per step, so the picture took 23.1 seconds instead of 35.4. With guidance 2 the boats are gone. With guidance 4 the step goes too far: the colors glare and the details are lost. For LCM-LoRA, Hugging Face advises a guidance between 1 and 2.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_make():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The loop of the three parts

        `make(prompt, negative, seed, parts)` makes a picture with the steps of the recipe. `parts` holds the three parts:

        - `parts.encode(prompt, negative)` runs the text encoder, and gives `context`: the vectors of the prompt and of the negative prompt;
        - `parts.denoise(latent, step, context)` takes step `step` of the denoiser, from 0, at the most noise, to 3, and gives the latent for the next step;
        - `parts.decode(latent)` runs the decoder, and gives the picture.

        Replace the four `...`. `torch.manual_seed(seed)` is already there; the starting noise comes right after it, from `torch.randn`, and the box knows the course's `latent_shape`. `for step in range(parts.steps)` goes through the 4 steps.

        The check calls `make(C.PROMPT, "", 0, C.PARTS)`: the lighthouse of the slider, with stand-in parts that run no model but write down what your `make` calls them with, and in what order. Then three more prompts and seeds. In the demo after this exercise your `make` runs with the real parts.
        """),
        L.task("Join the text encoder, the denoiser and the decoder in a loop."),
    ])
    return


@app.cell(hide_code=True)
def exercise_make():
    box_make = L.code_box("make", lines=10)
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
            "Follow the recipe: the text encoder once, before the loop; then the starting noise; in the loop a step from the latent of the step before; and the decoder once, after the loop.",
            "`latent_shape(512, 512)` gives the shape of the starting noise, and `torch.randn` takes it. In the loop, the latent that `parts.denoise` gives back takes the place of `latent`.",
            "`    context = parts.encode(prompt, ___)`, `    latent = torch.randn(latent_shape(512, 512))`, `        latent = parts.denoise(latent, ___, context)` and `    return parts.decode(___)`",
        ],
        why="The text encoder runs once, the denoiser 4 times, each step from the latent the step before gave, and the decoder once. With the real parts this `make` gives the same pixels as the image generator of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) for the same prompt and seed.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Make a picture with your own make

    Press the button, and your `make` runs with the real parts of Stable Diffusion 1.5 on your own computer, with your `guide` for guidance; until they pass their checks, the course's functions take their place. After every part you see how long it took, and after every step the rough picture of TAESD, the small decoder of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en). In the course's run the three parts took {C.number(C.total(), "en", 1)} seconds on a processor with four cores, and the model needs about 6 GB of memory. If you downloaded Stable Diffusion in that lesson, it is already on your computer.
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
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Make the picture with my make")
    mo.vstack([prompt_box, negative_box, seed_box, make_button])
    return make_button, negative_box, prompt_box, seed_box


@app.cell(hide_code=True)
def demo_picture(box_guide, box_make, make_button, negative_box, prompt_box, result_guide, result_make, seed_box):
    if not imagegen.downloaded():
        _out = mo.md("*Download Stable Diffusion 1.5 first, with the button above.*")
    elif not make_button.value:
        _out = mo.md("*Press the button to make the picture with your `make`.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Write a prompt in the box first.*")
    else:
        _mine = result_make.state == "correct"
        _make = C.learner_function(box_make.value, "make") if _mine else C.make
        _mix = C.learner_function(box_guide.value, "guide") if result_guide.state == "correct" else C.guide
        _who = "your `make`" if _mine else "the course's `make`, since yours does not pass its check yet"
        _picture = mo.Html(C.demo(_make, _mix, prompt_box.value, negative_box.value, int(seed_box.value),
                                  lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Made with {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_diffusers():
    mo.md(r"""
    ### The same in Diffusers

    **Diffusers** is the package of Hugging Face for diffusion models: a pipeline object holds the parts, and one call runs the loop you wrote. With LCM-LoRA it looks like this. You do not need to run it, since Diffusers is not part of the course:

    ```python
    import torch
    from diffusers import LCMScheduler, StableDiffusionPipeline

    pipe = StableDiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5")
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)   # the levels of LCM's steps
    pipe.load_lora_weights("latent-consistency/lcm-lora-sdv1-5")
    image = pipe("a lighthouse on a rocky coast, watercolor, at sunset", num_inference_steps=4,
                 guidance_scale=2.0, generator=torch.manual_seed(0)).images[0]
    ```

    `StableDiffusionPipeline.from_pretrained` downloads the parts. `pipe.text_encoder`, `pipe.unet` and `pipe.vae` are the text encoder, the denoiser and the autoencoder, and `pipe.scheduler` decides the levels of the steps: `LCMScheduler.from_config` gives the steps of LCM, and `pipe.load_lora_weights` adds LCM-LoRA. `num_inference_steps` is the number of steps, `guidance_scale` the guidance, and `.images[0]` the first picture. The course's own code, in `everything_ai.stable_diffusion`, writes the same parts out in PyTorch, with the same name for every part and every layer, so the downloaded files fit without changes.
    """)
    return


@app.cell(hide_code=True)
def text_training():
    mo.md(r"""
    ### Where Stable Diffusion learned

    A text encoder and a denoiser learn what goes with *a lighthouse at sunset* from pictures with a caption, a text that says what is in the picture. Stable Diffusion learned from LAION-5B: 5.85 billion pictures from web pages, each with its alt text, the text a web page gives a picture for people who cannot see it; 2.32 billion of those texts are in English. Christoph Schuhmann and colleagues gathered them from **Common Crawl**, an archive of the web, and kept a picture and its text only when CLIP found that the text fit the picture: a cosine similarity of at least 0.28, for English. Version 1.5 then trained for 595,000 more steps at 512 by 512 pixels, on a part of LAION that a model had scored for beauty, and for 10% of the pictures the caption was left out. That way the denoiser also learned to guess the noise without a prompt: the guess guidance starts from when the negative prompt is empty.

    Alt texts are short, and often say little about what is in the picture, or something that is wrong. A model then learns what people write beside a picture, not what the picture shows. For DALL-E 3, James Betker, Gabriel Goh, Li Jing and colleagues at OpenAI first trained a captioning model, let it write a new, long caption for every training picture, and trained on 95% of those and 5% of the original captions. That is **recaptioning**, and many newer image generators train on rewritten captions too. Recaptioning leaves open who made the pictures and whether they may be used: *Bias, copies and fakes: what image generators get wrong* was about those questions.

    ### Exercise 4. Better captions
    """)
    return


@app.cell(hide_code=True)
def choice_recaption_cell():
    choice_recaption = L.choice(
        "recaption",
        question="OpenAI had a captioning model rewrite the captions of the training pictures before it trained DALL-E 3. What does a model gain from that?",
        options={
            "right": "It learns from what a picture shows, so it follows long prompts better",
            "smaller": "A smaller dataset, so training takes less time",
            "tokens": "Shorter captions, so they fit in the 77 tokens of the text encoder",
            "rights": "The right to use the pictures, since the new captions were written by OpenAI's own model",
        },
        correct="right",
        why={
            "right": "Alt texts are short, often say little, and are sometimes wrong. A long caption that says what is where in the picture teaches the model what words such as *left of* or *three* look like, so it follows a detailed prompt better. DALL-E 3 trained on 95% rewritten captions.",
            "smaller": "The pictures stay the same; only their texts change. What do longer, more precise texts teach the model?",
            "tokens": "The new captions are longer, not shorter. What does a caption that says more teach the model?",
            "rights": "A new caption changes nothing about who made the picture. What does the model learn from a caption that says more?",
        },
    )
    choice_recaption
    return (choice_recaption,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The network of [From noise to a picture, step by step](/course/open/gen-denoising?lang=en) guessed the noise in points; the denoiser of Stable Diffusion does the same in a latent, with fresh noise at each step, and the prompt, negative prompt, seed and guidance of [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) come in at the places you saw. The text encoder turns words into vectors, as the embeddings of [Embeddings: meaning as coordinates](/course/open/ml-embeddings-idea?lang=en) do, and the denoiser reads them with the attention of [Attention: every word looks at the others](/course/open/attn-idea?lang=en). The U-Net and the decoder are built from the convolutions of [Convolution: one small filter slides over the image](/course/open/cnn-convolution-idea?lang=en), and every part loads its downloaded weights, as in [Using a pretrained model](/course/open/torch-pretrained?lang=en). The next lesson, *Project: your own image generator*, puts an image generator in your own project folder, with a sheet of seeds and steps to choose from. Later in this domain, *Pictures and words in one space: CLIP* shows how the text encoder learned to match words with pictures.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recaption, result_guide, result_make, result_shape):
    L.wrap_up(result_shape, result_guide, result_make, choice_recaption)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
