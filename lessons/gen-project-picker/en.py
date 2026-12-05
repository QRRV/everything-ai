# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-project-picker. Route: course/route/lessen/generatief.yaml. Checks, the course's recorded run, the stand-ins for the pipeline and CLIP, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai import draw
    from everything_ai.lesson import lesson, pins_or_stop

    L = lesson("gen-project-picker", "en")
    C = L.checks   # the course's recorded run, the stand-ins for the pipeline and CLIP, the demo and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Pictures and words in one space: CLIP](/course/open/gen-clip?lang=en) and [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="In the course's CLIP, `encode_image` and `encode_text` give vectors of length 1. What is the dot product of a picture's vector and a text's vector?",
        options={
            "right": "Their cosine similarity",
            "distance": "The distance between the two vectors",
            "probability": "The probability that the text fits the picture",
            "lengths": "The sum of their lengths, so always 2",
        },
        correct="right",
        why={
            "right": "For two vectors of length 1, the dot product is the cosine of the angle between them: the cosine similarity. A picture and a prompt that fits it give about 0.3 in CLIP. In this lesson that number, times 100, becomes a score.",
            "distance": "Two vectors that point the same way have a large dot product and a small distance. Which measure grows when two vectors point the same way? See [Pictures and words in one space: CLIP](/course/open/gen-clip?lang=en).",
            "probability": "The probabilities came only after softmax, over several texts at once. What was the number before softmax? See [Pictures and words in one space: CLIP](/course/open/gen-clip?lang=en).",
            "lengths": "A dot product multiplies the numbers of two vectors place by place and adds them up. What does that give for two vectors of length 1? See [Pictures and words in one space: CLIP](/course/open/gen-clip?lang=en).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_strength():
    quick_strength = L.choice(
        "quick-strength",
        question="The course's pipeline makes a picture with a sketch at strength 0.75. What does the strength do?",
        options={
            "right": "It multiplies the adapter's maps before the U-Net adds them",
            "steps": "It sets how many of the steps follow the sketch",
            "lines": "It sets how thick the lines of the sketch are drawn",
            "share": "It sets which share of the pixels comes straight from the sketch, here three quarters",
        },
        correct="right",
        why={
            "right": "The T2I-Adapter makes four maps of the sketch, and the U-Net adds `strength` times each map to one of its levels, at every step. At 0 the picture is the one without a sketch; at 0.75 the tower stands where the sketch puts it.",
            "steps": "Your `steer` added the maps at every step. What did it do with `strength`? See [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en).",
            "lines": "The lines of the sketch were 4 pixels wide at every strength. Where did `strength` come into your `steer`? See [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en).",
            "share": "No pixel of the picture comes from the sketch: the sketch steers the U-Net through maps. What did your `steer` multiply by `strength`? See [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en).",
        },
    )
    quick_strength
    return (quick_strength,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Why this matters

        In [Project: your own image generator](/course/open/gen-project-generator?lang=en) your generator made one picture per seed, and you chose by eye from a sheet. That works for 16 pictures, but not for hundreds. DALL·E, the image generator OpenAI showed in January 2021, made 512 pictures for every caption, and the pictures OpenAI showed were the top 32 of those 512 after reranking with CLIP. A model that judges can look at more pictures than you want to.

        In this second step of the project your generator gets such a judge. Your `score` asks CLIP how well a picture fits the prompt, your `pick` makes a few candidates with different seeds and keeps the one with the highest score, and your `keep` saves it with all its settings: the sketch of [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en) and its strength among them, and the score. Then you check by eye whether CLIP's choice is yours.

        **An everyday example.** A photographer shoots the same sunset thirty times and keeps one. Some phones suggest the best shot of a burst by themselves: they look for the sharpest shot without closed eyes. The suggestion is quick, and it saves looking through thirty shots. But it knows only what it was made to look for: whether the shot is the one you wanted, you still decide.
        """),
        draw.project_steps(["Your image generator", "Let CLIP pick the best picture"], 1,
                           here_label="← today", title="Where your project stands: gen"),
        L.course_versions(),
    ])
    return


@app.cell(hide_code=True)
def predict_spread():
    guess_spread = L.guess(
        "spread",
        question="The course made the lighthouse at the eight seeds 0 to 7, all with the same prompt, and let CLIP score each picture for that prompt, on a scale up to 100. How far apart are the lowest and the highest score, do you think?",
        options={
            "right": "About 9 points",
            "zero": "0: the same prompt gives the same score",
            "one": "About 1 point",
            "fifty": "About 50 points, nearly the whole scale from 0 to 100",
        },
        reveal="**About 9 points:** from 21.8 for seed 3 to 30.9 for seed 1. The score depends on the picture, not only on the prompt: seed 3 shows rocks with a tower so small that you have to look for it, and seed 1 a lighthouse in the middle of the picture. For a picture that fits its prompt, CLIP's score lies around 30; a picture of something else gets about 10, as a bridge does further on.",
    )
    guess_spread
    return (guess_spread,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Make several, keep the best.** A generator draws its picture from a seed, and some seeds turn out better than others. So instead of one picture, make several **candidates**, with the same settings and different seeds, and let a judge choose. This is called **best-of-N**: N candidates, and the one with the highest score is kept. The judge needs no training of its own, since CLIP already knows how well a picture fits a text.

        **The CLIP score.** CLIP's image encoder makes a vector of the picture, its text encoder a vector of the prompt, both of length 1, and their dot product is their cosine similarity. The **CLIP score** is 100 times that: 28.6 for the lighthouse of seed 0. The package TorchMetrics computes the same number as its `CLIPScore`, with 0 for the rare picture whose cosine similarity is below 0, though with a larger CLIP by default.
        """),
        mo.Html(C.idea_html("en")),
        mo.md(r"""
        **Keep the best with its settings.** `np.argmax(scores)` gives the place of the highest score in the list, and the seed at that place made the best candidate. Your `make` of [Project: your own image generator](/course/open/gen-project-generator?lang=en) wrote four settings, one line each. The best candidate now has more: the sketch, its strength and its score. Put them all in a dict, and a loop over `settings.items()` writes a line for every setting, however many there are.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **candidate** | one of several pictures made with the same settings and another seed, to choose from | the lighthouse at seeds 0 to 7 |
        | **best-of-N** | making N candidates and keeping the one a judge gives the highest score | 8 candidates, the best kept |
        | **CLIP score** | 100 times the cosine similarity of a picture's vector and a text's vector in CLIP | 28.6 for the lighthouse of seed 0 |
        | `prepare(pixels)` | makes a picture into the tensor CLIP's image encoder takes, of shape (1, 3, 224, 224) | `prepare(lighthouse)` |
        | `ids([prompt])` | the token numbers of a list of texts, of shape (n, 77), as CLIP's text encoder takes them | `ids(["a lighthouse"])` |
        | `np.argmax(scores)` | the place of the highest number in a list, counted from 0 | `np.argmax([28.6, 30.9, 21.8])` gives 1 |
        | `settings.items()` | goes through a dict as pairs of a key and its value | `for name, value in settings.items():` |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To let CLIP pick the best of several pictures:

    1. Make a candidate for each seed, with the same prompt, negative prompt, steps and sketch.
    2. Score each: the picture through `prepare` into the image encoder, the prompt through `ids` into the text encoder, and 100 times the dot product of the two vectors.
    3. Keep the candidate with the highest score: `np.argmax` gives its place, and the seed at that place made it.
    4. Save it with every setting in a dict, its score among them: one line `name: value` for each item.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 4 of the recipe, on three made-up scores. `np.argmax` finds the place of the highest score, `int` makes it a plain whole number, and the seed at that place goes into a dict with the score. The loop writes the dict line by line. Run the cell.
    """)
    return


@app.cell
def example_best():
    scores = [28.6, 30.9, 21.8]
    seeds = [4, 9, 2]
    best = int(np.argmax(scores))    # the place of the highest score
    print(best, seeds[best], max(scores))
    settings = {"seed": seeds[best], "score": max(scores)}
    for name, value in settings.items():
        print(f"{name}: {value}")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The highest score, 30.9, is at place 1 of the list, so `np.argmax` gives 1, and the seed at place 1 is 9: the place and the seed are different numbers. The loop gives the pairs of the dict in the order they were put in, and each `print` writes one line, `seed: 9` and `score: 30.9`, as your `keep` will write them to a file.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. CLIP's score for a picture

        `score(model, pixels, prompt)` gives CLIP's score for how well a picture fits a prompt. `model.encode_image(prepare(pixels))` gives the picture's vector, a tensor of shape (1, 512), and `model.encode_text(ids([prompt]))` the prompt's, also (1, 512); `prepare` and `ids` come from `everything_ai.clip`, the course's CLIP. Both vectors have length 1 already, so `image @ text.T` is their cosine similarity, a tensor of shape (1, 1). Give back 100 times that as one number, with `float(...)`. Replace the three `...`: `image` and `text` hold the two vectors.

        The check gives a stand-in `model` that runs no network: it plays back the vectors CLIP made in the course's run. It calls `score(model, lighthouse, "a lighthouse on a rocky coast, watercolor, at sunset")`, where `lighthouse` is the picture of seed 0, 160 by 160 pixels: about 28.63 should come back. Then five more: the picture of seed 3 made with the sketch, a bridge with a word written across it, the bridge with its own prompt, the lighthouse with another prompt, and blocks of color with a prompt of their own. When it is right, the check saves your function in your project, as `work/projects/gen/judge.py`.
        """),
        L.task("Give the picture and the prompt to CLIP's two encoders, and give back 100 times the dot product of the two vectors."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=7)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "Step 2 of the recipe. `prepare(pixels)` makes the picture a tensor of shape (1, 3, 224, 224); `ids` takes a list of texts, so the prompt goes in square brackets: `[prompt]`.",
            "`image @ text.T` multiplies a row of 512 numbers by a column of 512: one number, the cosine similarity, about 0.29 for the lighthouse. Times 100 it is the score, and `float` makes the tensor of shape (1, 1) a plain number.",
            "`    image = model.encode_image(prepare(___))`, `    text = model.encode_text(ids([___]))` and `    return float(___ * (image @ text.T))`",
        ],
        why="`model.encode_image(prepare(pixels))` and `model.encode_text(ids([prompt]))` give two vectors of length 1, and `float(100 * (image @ text.T))` is 100 times their cosine similarity: 28.6 for the lighthouse of seed 0, and 9.9 for a bridge with the same prompt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pick(result_score):
    result_score  # made again after the check of exercise 1, which saves your score
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Several candidates, the best one kept

        `pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength)` makes a candidate for each seed in the list `seeds`, scores each with your `score`, and keeps the best. In the loop `for seed in seeds`, `pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=sketch, strength=strength)` makes a candidate; `sketch` is a sketch, or `None` for none. Append the picture to `pictures`, and `score(model, pixels, prompt)` to `scores`. After the loop, put the place of the highest score in `best`, with `int(np.argmax(scores))`, and give back three values: the seed of the best candidate, its picture and the list of all scores. Replace the three `...`. The line `from gen.judge import score` imports your `score` from your project; until yours passes its check, the course's takes its place.

        The check gives a stand-in `pipeline` beside the stand-in `model`: the pipeline plays back the candidates of the course's run, 160 by 160 pixels. It calls `pick(pipeline, model, "a lighthouse on a rocky coast, watercolor, at sunset", "", [0, 1, 2, 3, 4, 5, 6, 7], 4, sketch, 0.75)`, where `sketch` is the course's sketch of *Steering with a sketch*, with the tower on the left: seed 3, its picture and eight scores should come back. Then four more: the eight seeds without a sketch, the seeds `[5, 2, 7]`, the one seed `[3]`, and a negative prompt. When it is right, the check saves your function in your project, as `work/projects/gen/pick.py`.
        """),
        L.task("Make and score a candidate for every seed, and give back the seed and the picture of the highest score, with all the scores."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=13)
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
            "Steps 1 to 3 of the recipe. Inside the loop come three lines: make the picture, append it to `pictures`, and append its score to `scores`.",
            "`np.argmax(scores)` is a place in the list, counted from 0. The seed at that place is `seeds[best]`, and its picture `pictures[best]`: with the seeds `[5, 2, 7]`, place 0 is seed 5.",
            "`        pixels = pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=___, strength=___)`, `        scores.append(score(model, ___, prompt))` and `    return seeds[___], pictures[best], scores`",
        ],
        why="The loop makes a candidate per seed with every setting, the sketch too, and scores each with your `score`; `best = int(np.argmax(scores))` is the place of the highest score, and `return seeds[best], pictures[best], scores` gives back its seed, its picture and all the scores. With the sketch CLIP keeps seed 3, with 31.1; without it seed 1, with 30.9.",
    )
    return


@app.cell(hide_code=True)
def text_eye():
    mo.md(r"""
    ### Your eye or CLIP's?

    Here are the eight candidates of the course's run. Pick the one you would keep, and see where CLIP put it. Then switch the sketch on: the same eight seeds, steered by the sketch with the tower on the left, at strength 0.75.
    """)
    return


@app.cell(hide_code=True)
def eye_controls():
    eye_sketch = mo.ui.switch(label="With the sketch")
    eye_pick = mo.ui.radio(options={str(s): str(s) for s in C.SEEDS}, label="The seed I would keep", inline=True)
    mo.vstack([eye_sketch, eye_pick])
    return eye_pick, eye_sketch


@app.cell(hide_code=True)
def eye_picture(eye_pick, eye_sketch):
    mo.Html(C.eye_html(eye_pick.value, eye_sketch.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_eye():
    mo.md(r"""
    Without the sketch, CLIP gives its highest scores to seeds 1 and 2, 30.9 and 30.8: a lighthouse on a small island in the middle of the picture. Its lowest go to seeds 3 and 5, 21.8 and 23.2, where the lighthouse is so small that you have to look for it. Between seeds 1 and 2 there is less than a tenth of a point: too little to say which picture is better. With the sketch, every candidate has a lighthouse where the sketch puts it, and the scores lie closer together, from 26.7 to 31.1. Seed 3, the lowest without the sketch, is now the highest.

    ### What CLIP's score measures

    A score is not taste. The course made a bridge, with the prompt *a stone bridge over a river, oil painting*, and wrote the word LIGHTHOUSE across it:
    """)
    return


@app.cell(hide_code=True)
def bridge_picture():
    mo.Html(C.bridge_html(L.lang))
    return


@app.cell(hide_code=True)
def text_after_bridge():
    mo.md(r"""
    For the lighthouse prompt, the plain bridge scores 9.9, and the bridge with the word 24.0: more than double, without a lighthouse in sight. For its own prompt the bridge drops from 32.2 to 15.5. CLIP learned from pictures with the text beside them on the web, and many of those pictures hold text themselves: a sign, a label, a poster. Researchers at OpenAI showed in 2021 that CLIP takes an apple with a paper label saying *iPod* for an iPod, and called such tricks typographic attacks. A generator that writes the words of its prompt into the picture can fool its own judge in the same way.

    ### Exercise 3. What a high score says
    """)
    return


@app.cell(hide_code=True)
def choice_means_cell():
    choice_means = L.choice(
        "means",
        question="Your `pick` keeps the candidate with the highest CLIP score. What does a high score say about a picture?",
        options={
            "right": "That CLIP finds it close to the words of the prompt",
            "beauty": "That it is the most beautiful of the candidates",
            "mistakes": "That it has no mistakes, such as a crooked tower",
            "people": "That most people would pick it, since CLIP learned from pictures people chose",
        },
        correct="right",
        why={
            "right": "The score is the cosine similarity of two vectors: how close the picture comes to the prompt, as CLIP sees it. Taste and mistakes are not in that number, and a word written on a bridge is: the bridge with LIGHTHOUSE on it scored 24.0. So look at the picture your `pick` keeps yourself.",
            "beauty": "The bridge with the word LIGHTHOUSE scored more than double the plain bridge for the lighthouse prompt. Was it more beautiful?",
            "mistakes": "CLIP compares the picture with the words of the prompt. Does the prompt say anything about a straight tower?",
            "people": "CLIP learned from pictures with the text beside them on the web, not from choices between pictures. What does its score compare?",
        },
    )
    choice_means
    return (choice_means,)


@app.cell(hide_code=True)
def text_exercise_keep():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Keep the best with all its settings

        `keep(path, pixels, settings)` saves a picture as `path` with `.png` after it, and its settings as `path` with `.txt` after it, one line for each item of the dict `settings`. The first two lines save the picture with `save_png` and open the text file with `open` as `f`, as in your `make`. Replace the `...` with a loop `for name, value in settings.items():` whose `f.write` writes the name, a colon, a space, the value and a newline.

        The check calls `keep("pictures/best", sketched, settings)` in a folder of its own, where `sketched` is the candidate of seed 3 made with the sketch, and `settings` holds its seven settings: the prompt, the negative prompt, the seed 3, the steps 4, the sketch `pictures/best-sketch.png`, the strength 0.75 and the score 31.09. `pictures/best.txt` should then have seven lines. Then three more: a dict with the four settings of your `make`, one with a colon in its prompt, and one with a single setting of its own. When it is right, the check saves your function in your project, as `work/projects/gen/keep.py`.
        """),
        L.task("Write one line, name and value, for every setting in the dict."),
    ])
    return


@app.cell(hide_code=True)
def exercise_keep():
    box_keep = L.code_box("keep", lines=8)
    box_keep
    return (box_keep,)


@app.cell(hide_code=True)
def check_keep(box_keep):
    result_keep = L.check("keep", box_keep.value)
    result_keep
    return (result_keep,)


@app.cell(hide_code=True)
def hints_keep():
    L.hints(
        "keep",
        [
            "Step 4 of the recipe. `settings.items()` gives pairs such as `(\"seed\", 3)`, and `for name, value in settings.items():` puts the key in `name` and the value in `value`.",
            "`f.write` writes text only, and adds no newline: an f-string with `\\n` at its end writes one whole line, such as `seed: 3`.",
            "`        for name, value in settings.___():` and `            f.write(f\"{___}: {value}\\n\")`",
        ],
        why="`for name, value in settings.items():` with `f.write(f\"{name}: {value}\\n\")` writes a line per setting: seven for the best candidate, with the sketch, its strength and its score, and four for the settings of your `make`. A new setting needs no new code.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Let CLIP pick from your own candidates

    The button runs your `pick` with the real Stable Diffusion 1.5 and CLIP on your own computer: it makes a candidate for each seed from the first seed on, and scores each with your `score`. Then your `keep` saves the best in your project, as `work/projects/gen/pictures/` and the name, with `.png` and `.txt`; with a sketch, the sketch goes beside it as a PNG of its own. Until your functions pass their checks, the course's take their place. A candidate took about {C.number(C.seconds(), "en")} seconds in the course's run, on a processor with four cores, and CLIP {C.number(C.recorded()["image_seconds"] * 1000, "en")} thousandths of a second more: four candidates take about two minutes. If you downloaded Stable Diffusion, the T2I-Adapter and CLIP in earlier lessons of this domain, all three are already on your computer.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download the models ({C.number(C.size_mb(), 'en')} MB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    pins_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5, the T2I-Adapter or CLIP is not on your computer yet. The button downloads what is missing, once, from Hugging Face, at fixed versions: `stable-diffusion-v1-5/stable-diffusion-v1-5` under the CreativeML OpenRAIL-M license, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) under openrail++, TAESD (`madebyollin/taesd`) under the MIT license, the T2I-Adapter for sketches (`TencentARC/t2iadapter_sketch_sd15v2`) under the Apache 2.0 license, and OpenCLIP's ViT-B/32 of LAION (`laion/CLIP-ViT-B-32-laion2B-s34B-b79K`) under the MIT license. The exercises do not need them.*",
        "busy": "**Downloading** {done} of {total} MB …",
        "no_net": "*The download did not work: Hugging Face could not be reached, or the connection broke off. Check your connection, and click again.*",
        "not_pinned": "*The download did not work: the file that came in is not the course's pinned file, so the course threw it away. Click again; if it happens again, report it on GitHub.*",
        "no_room": "*The download did not work: your disk has no room for the files. Make room, and click again.*",
        "failed": "*The download did not work ({why}). Click again.*",
    }, C.PINS)
    mo.md("*Stable Diffusion 1.5, the T2I-Adapter and CLIP are downloaded.*")
    return


@app.cell(hide_code=True)
def demo_controls():
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Your prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    first_box = mo.ui.number(start=0, stop=1000000, value=0, label="First seed")
    count_box = mo.ui.number(start=2, stop=8, value=4, label="Candidates")
    steps_box = mo.ui.number(start=1, stop=8, value=4, label="Steps")
    sketch_radio = mo.ui.radio(options={"none": "none", "tower on the left": "left", "tower on the right": "right"},
                               value="tower on the left", label="Sketch", inline=True)
    strength_box = mo.ui.number(start=0, stop=1, step=0.05, value=0.75, label="Strength")
    name_box = mo.ui.text(value="best", label="Name of the files")
    pick_button = mo.ui.run_button(label="Make, pick and keep with my functions")
    mo.vstack([prompt_box, negative_box, mo.hstack([first_box, count_box, steps_box], justify="start"),
               mo.hstack([sketch_radio, strength_box], justify="start"), name_box, pick_button])
    return count_box, first_box, name_box, negative_box, pick_button, prompt_box, sketch_radio, steps_box, strength_box


@app.cell(hide_code=True)
def demo_pick(box_keep, box_pick, count_box, first_box, name_box, negative_box, pick_button, prompt_box, result_keep, result_pick, sketch_radio, steps_box, strength_box):
    if not C.downloaded():
        _out = mo.md("*Download the models first, with the button above.*")
    elif not pick_button.value:
        _out = mo.md("*Press the button to make the candidates, let your `pick` choose, and save the best with your `keep`.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Write a prompt in the box first.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Give the files a name of letters, digits, `-` and `_`, such as `best`.*")
    else:
        _pick_mine, _keep_mine = result_pick.state == "correct", result_keep.state == "correct"
        _pick = C.learner_function(box_pick.value, "pick") if _pick_mine else C.course_function("pick")
        _keep = C.learner_function(box_keep.value, "keep") if _keep_mine else C.course_function("keep")
        _who = [("your `pick`" if _pick_mine else "the course's `pick`, since yours does not pass its check yet"),
                ("your `keep`" if _keep_mine else "the course's `keep`, since yours does not pass its check yet")]
        _picture = mo.Html(C.demo_pick(_pick, _keep, prompt_box.value, negative_box.value, int(first_box.value),
                                       int(count_box.value), int(steps_box.value), sketch_radio.value,
                                       float(strength_box.value), name_box.value,
                                       lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Made with {_who[0]} and {_who[1]}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_remake():
    mo.md(r"""
    ### Exercise 5. Your again on a kept picture
    """)
    return


@app.cell(hide_code=True)
def choice_remake_cell():
    choice_remake = L.choice(
        "remake",
        question="Your `keep` saved the best candidate made with the sketch, seed 3, with its seven settings. Your `again` of *Project: your own image generator* reads the file and makes the picture again. How many of its 786,432 numbers differ?",
        options={
            "right": "Most of them: `again` makes it without the sketch",
            "zero": "0: the file holds every setting",
            "few": "A few hundred, from rounding in the adapter",
            "error": "None: `again` stops with an error at the line with the sketch, which it cannot read",
        },
        correct="right",
        why={
            "right": "Your `again` reads every line into `settings`, but makes the picture with four of them: the prompt, the negative prompt, the seed and the steps. Without the sketch, seed 3 gives the rocks with the small tower, and 740,494 of the 786,432 numbers differ. To make it again, `again` would also have to read the sketch and its strength, and pass them on.",
            "zero": "The file holds the sketch and its strength. Which settings does your `again` pass to `pipeline.make`?",
            "few": "Rounding changed a few numbers on another computer. Here the computer is the same: which setting does your `again` leave out?",
            "error": "Your `again` splits every line at its first colon and puts the value in `settings` under its name. Does a line with a path in it stop that?",
        },
    )
    choice_remake
    return (choice_remake,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** Your `score` is the cosine similarity of [Pictures and words in one space: CLIP](/course/open/gen-clip?lang=en), times the scale CLIP learned. Your `pick` passes the sketch of [Steering with a sketch: ControlNet and adapters](/course/open/gen-control-sketch?lang=en) on to the pipeline, and your `keep` writes the settings as the `make` of [Project: your own image generator](/course/open/gen-project-generator?lang=en) did, now for any number of them. Best-of-N buys quality with time: eight candidates take eight times as long as one, and the judge only sees what it learned to see, as the bridge with the word showed. The next lesson, *A game inside a model: world models and Genie 3*, goes from single pictures to whole worlds: a model that makes the next moment of a world from what you do in it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_means, choice_remake, result_keep, result_pick, result_score):
    L.wrap_up(result_score, result_pick, choice_means, result_keep, choice_remake)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
