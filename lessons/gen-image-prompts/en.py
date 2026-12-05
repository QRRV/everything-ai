# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-image-prompts. Route: course/route/lessen/generatief.yaml. Checks, the prompts and the course's pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-image-prompts", "en")
    C = L.checks   # the prompts, the course's recorded pictures and the tokenizer of the text encoder


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en) and [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="The course gave Qwen3 each of its prompts with eight seeds. What does a seed do?",
        options={
            "better": "It makes the answer better",
            "right": "It fixes the chance in the model's choices, so that a run can be repeated exactly",
            "model": "It picks which of eight models answers",
            "length": "It sets how long the answer is",
        },
        correct="right",
        why={
            "right": "A model picks every next word with a little chance in it; the seed fixes that chance. An image generator starts from random numbers, and there too the seed decides which ones.",
            "better": "Some seeds gave a right answer and others a wrong one, with the same prompt: luck, not quality. What stays the same when you use the same seed again? See [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en).",
            "model": "All eight answers came from the same model, Qwen3-0.6B. What made them differ? See [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en).",
            "length": "The answers of one way had different lengths, seed after seed. What does the seed fix? See [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def quick_check_tokens():
    quick_tokens = L.choice(
        "quick-tokens",
        question="With the tokenizer of the lesson on tokens, *Tokenization is surprisingly important.* is 6 tokens, and the same sentence in Dutch 15. Why?",
        options={
            "right": "Its vocabulary was made from text that was almost all English, so Dutch words fall into more subwords",
            "length": "A token is always four characters, and Dutch words are longer",
            "translate": "The tokenizer adds tokens to translate the Dutch into English",
        },
        correct="right",
        why={
            "right": "A vocabulary holds the pieces that were common in its text: English words whole, Dutch words in pieces. The text encoder of this lesson has a vocabulary too, made from text that was mostly English.",
            "length": "Tokens have no fixed length: a common English word is one token, however long. Where did that tokenizer's vocabulary come from? See [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en).",
            "translate": "A tokenizer only cuts a text into pieces from its vocabulary; it translates nothing. Which pieces are in that vocabulary? See [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en).",
        },
    )
    quick_tokens
    return (quick_tokens,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Type a sentence, get a picture: image generators make pictures for posters, games, slides and websites, from a few words. What you type decides what you get, but an image generator does not read a prompt the way a chat model does. It follows no instructions; it turns your words into a picture that fits them. This lesson shows which words do what, with pictures the course made with Stable Diffusion 1.5, an open image generator, and at the end you make pictures with it yourself, on your own computer.

    **An everyday example.** A sign that says *Do not think of a red car* makes you think of a red car. To read the sign, you have to picture the car first.
    """)
    return


@app.cell(hide_code=True)
def predict_boats():
    guess_boats = L.guess(
        "no-boats",
        question="The course asked Stable Diffusion 1.5 for *a harbor at dawn, no boats, oil painting*. What is in the picture?",
        options={
            "none": "A harbor without boats",
            "right": "A harbor with boats",
            "nothing": "No harbor: the model is confused by *no*",
        },
        reveal="**Boats.** The model never learned what *no* means in a prompt. It learned from pictures with the text that went with them, and in such a text a word almost always names something that is in the picture. So *boats* brings boats, and *no* in front of it changes little. The pictures below show the harbor three ways.",
    )
    guess_boats
    return (guess_boats,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        A **text-to-image model** makes a picture from a prompt. Stable Diffusion 1.5, from 2022, learned from hundreds of millions of pictures on the web, each with the text that went with it. It has three parts. A **text encoder** turns the prompt into 77 vectors, one per token. A denoiser starts from random numbers and removes noise from them in steps, reading the vectors at every step. A decoder turns the result into a picture of 512 by 512 pixels. The course adds LCM-LoRA, a small change to the denoiser's weights that lets it make a picture in 4 steps instead of 25 to 50. How the steps work comes in the lesson *From noise to a picture, step by step*; here it is about what you type.

        **A description, not an instruction.** A prompt for a chat model says what to do; a prompt for an image generator says what is in the picture, as a caption would. The **subject** comes first: what the picture is of. Then **prompt modifiers**, short phrases that steer the look: the style (*watercolor*, *oil painting*), the light (*at sunset*, *in thick fog*) and the framing (*close-up*, *aerial view*). Parts are separated by a comma and a space. Every word pulls at the picture, and a model has no rule that the subject must stay.

        **What should stay out** goes in the **negative prompt**, a second prompt. At every step, the model works out twice how to remove noise: once for the prompt and once for the negative prompt. Then it moves away from the second, as far as the *guidance* says: 2 in the course's settings. With a guidance of 1 the negative prompt does nothing.

        **The seed** decides the random numbers the picture starts from, as in [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en) it decided the coins. The same prompt with another seed gives another picture; the same prompt, negative prompt and seed give the same picture again, with the same model and settings.

        **77 tokens.** The text encoder reads 77 tokens: a start token, 75 tokens of the prompt, and an end token. A shorter prompt is filled up with end tokens; in a longer one, every token after the 75th is lost. Its tokenizer, CLIP's, learned its vocabulary from text that was mostly English: *a lighthouse on a rocky coast, watercolor, at sunset* is 11 tokens, and the same prompt in Dutch 23. So the course writes its prompts in English.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **text-to-image model** | a generative model that makes a picture from a prompt | Stable Diffusion 1.5 |
        | **prompt modifier** | a short phrase after the subject that steers the look: style, light or framing | *watercolor*, *at sunset* |
        | **negative prompt** | a second prompt with what should stay out of the picture; the model steers away from it | *boats* |
        """),
        L.watch_out("The pipeline of the course has no safety filter, which the original pipeline of Stable Diffusion had: the model can make pictures you would not want to see. The course chose the prompts of its pictures, objects, buildings and landscapes. Stable Diffusion's license, CreativeML OpenRAIL-M, lists uses that are not allowed, such as breaking the law, harming or harassing others, and spreading false information to harm someone; they hold for everyone who uses the model."),
        mo.md(r"""
        The slider builds a prompt one part at a time: the subject, then a style, light and framing, each with seed 0. Under every picture the prompt, with the newest part in bold, and its number of tokens.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_prompt_cell():
    def _frame(i):
        return C.explore_frame(int(i), L.lang)

    explore_prompt = L.explore("prompt", "parts", _frame, start=1, low=1, high=len(C.STOPS), step=1, role="",
                               task="Add one part at a time. Which word changes the picture most, and which one takes something away?")
    explore_prompt
    return


@app.cell(hide_code=True)
def text_seeds():
    mo.vstack([
        mo.md(r"""
        Each word changed more than its own part: *watercolor* moved the lighthouse, and *aerial view* removed it. Check the picture after every word you add. Now the other way round: the prompt of the third stop stays the same, and the seed changes.
        """),
        mo.Html(C.seeds_figure(L.lang)),
        mo.md(r"""
        Four seeds, four pictures of the same prompt: the lighthouse is different every time: on a cliff, on a low rock, tall in the middle, and with seed 3 only half a tower is left, at the top left. The sky has other colors too. A seed is not better or worse; it is another draw. Try a few, and keep the one you like.

        Back to the harbor of the guess. Three pictures, all with seed 0: as asked, with *no boats* in the prompt, and with *boats* in the negative prompt.
        """),
        mo.Html(C.harbor_figure(L.lang)),
        mo.md(r"""
        With *no boats* the boats are still there, with a large ship at the left; with *boats* in the negative prompt they are gone, and the town too.

        And a long prompt: the subject with 27 modifiers that are often added to prompts, such as *highly detailed* and *masterpiece*, 84 tokens together. Left, the subject comes last; right, first.
        """),
        mo.Html(C.long_figure(L.lang)),
        mo.md(r"""
        With the subject last, the lighthouse starts at token 79, after the 75 the model reads: the picture has no lighthouse. With the subject first, the model reads it, and loses *warm tones, calm sea, clear horizon* at the end.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To describe a picture for an image generator:

    1. Start with the subject: what the picture is of.
    2. Add a style, then light, then framing, one at a time, and look at the picture after each.
    3. Put what should stay out in the negative prompt, not as *no …* in the prompt.
    4. Count the tokens: at most 75 are read, so the most important words come first.
    5. Try a few seeds, and keep the picture you like.
    6. Write down the prompt, the negative prompt and the seed, so you can make the same picture again.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 4 of the recipe for the prompt of the third stop. The course has the tokenizer of Stable Diffusion's text encoder in `everything_ai.clip_tokenizer`, so it counts tokens without downloading the model. `tokenizer()` gives it; `pieces` cuts a prompt into its tokens, as text; `count` gives their number; and `ids` gives the 77 token IDs the text encoder reads. The comments with `#` say what each line shows. Run the cell.
    """)
    return


@app.cell
def example_tokens():
    from everything_ai.clip_tokenizer import tokenizer

    tok = tokenizer()
    prompt = "a lighthouse on a rocky coast, watercolor, at sunset"
    # pieces cuts the prompt into its tokens; </w> marks the end of a word
    print(tok.pieces(prompt))
    # count gives how many tokens the prompt has, without the start and end token
    print(tok.count(prompt))
    # ids gives the 77 token IDs the text encoder reads
    ids = tok.ids(prompt)
    print(len(ids), ids[:3], ids[-2:])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The cell prints the 11 tokens, `['a</w>', 'lighthouse</w>', 'on</w>', 'a</w>', 'rocky</w>', 'coast</w>', ',</w>', 'watercolor</w>', ',</w>', 'at</w>', 'sunset</w>']`: nine words, each one token, and two commas, each a token too. Then `11`, and `77 [49406, 320, 13717] [49407, 49407]`: 77 IDs, starting with 49406, the start token, then 320 for *a* and 13717 for *lighthouse*, and ending with 49407, the end token, which fills the 65 places after the prompt. 11 of 75: room for 64 more tokens.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_build():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Subject first

        `build_prompt(subject, modifiers)` gets a subject and a list of modifiers, and gives back the prompt: the subject first, then every modifier, separated by a comma and a space. Someone who types quickly leaves spaces around a part, or an empty part. Replace the first `...` with code that adds every `modifier` that is not empty to `parts`, without the spaces around it, and the second with the parts joined by `", "`.

        The check calls `build_prompt("a lighthouse on a rocky coast", ["watercolor", "at sunset"])`, the third stop of the slider. Then the other stops, a harbor with spaces around its parts, and a kettle with an empty modifier and one of only spaces.
        """),
        L.task("Build a prompt from a subject and modifiers."),
    ])
    return


@app.cell(hide_code=True)
def exercise_build():
    box_build = L.code_box("build", lines=7)
    box_build
    return (box_build,)


@app.cell(hide_code=True)
def check_build(box_build):
    result_build = L.check("build", box_build.value)
    result_build
    return (result_build,)


@app.cell(hide_code=True)
def hints_build():
    L.hints(
        "build",
        [
            "`modifier.strip()` is the modifier without the spaces at its start and end; for a modifier of only spaces it is `\"\"`, an empty text, which counts as `False` in an `if`.",
            "`parts.append(...)` adds one item to the end of a list, and `\", \".join(...)` makes one text of a list of texts, with `\", \"` between them.",
            "`        if modifier.strip():` then `            parts.append(___)` and `    return \", \".join(___)`",
        ],
        why="`if modifier.strip():` skips a modifier that is empty or only spaces, and `parts.append(modifier.strip())` adds the others without their spaces, after the subject. `return \", \".join(parts)` makes the prompt: `\"a lighthouse on a rocky coast, watercolor, at sunset\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_negative():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Out of the prompt

        `split_negative(prompt)` gets a prompt that someone wrote with *no …* in it, and gives back two texts: the prompt without those parts, and the negative prompt with what should stay out. The loop goes over the parts of the prompt, `part` by `part`, split at every comma, each without its spaces. Replace the `...`: a part that starts with `no ` (with a space) goes into `leave_out`, without those three characters, and every other part into `keep`.

        The check calls `split_negative("a harbor at dawn, no boats, oil painting")`, the harbor of the guess. Then a kitchen table with two *no* parts, a lighthouse by the *north sea*, a forest without any, a casino at night, and the harbor typed with odd spaces.
        """),
        L.task("Move the parts that start with no into a negative prompt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_negative():
    box_negative = L.code_box("negative", lines=9)
    box_negative
    return (box_negative,)


@app.cell(hide_code=True)
def check_negative(box_negative):
    result_negative = L.check("negative", box_negative.value)
    result_negative
    return (result_negative,)


@app.cell(hide_code=True)
def hints_negative():
    L.hints(
        "negative",
        [
            "Step 3 of the recipe: a part to leave out begins with *no* and a space, as *no boats*. *north sea* begins with *no* too, without the space.",
            "`text.startswith(...)` is `True` when a text begins with what is between the parentheses, and `text[n:]` is the text from position n on: `\"no boats\"[1:]` is `\"o boats\"`. An `if` with an `else` sends every part one way or the other.",
            "`        if part.startswith(___):` then `            leave_out.append(part[___:])` then `        else:` and `            keep.append(part)`",
        ],
        why="`if part.startswith(\"no \"):` finds *no boats*, and `leave_out.append(part[3:])` keeps *boats*; `else: keep.append(part)` keeps every other part in the prompt. For the harbor that gives `(\"a harbor at dawn, oil painting\", \"boats\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Within 75 tokens

        `fit(parts)` gets the parts of a prompt, the subject first and the rest in the order of what matters most, and gives back the longest prompt of whole parts that the model reads completely: the subject, and then parts one by one as long as the prompt stays within 75 tokens. At the first part that does not fit, it stops. `count`, from the tokenizer of the worked example, counts the tokens of a text. Replace the two `...`: `longer` is `prompt` with a comma, a space and the next `part` behind it, and the test says that `longer` has more than 75 tokens.

        The check calls `fit(C.LONG_PARTS)`: the subject and the 27 modifiers of the long prompt. Then the prompt of the third stop, the subject alone, the long prompt with the subject last, `C.SUBJECT_LAST`, the long prompt without *serene*, and one with a long part near the end, `C.BIG_PART`.
        """),
        L.task("Keep a prompt within the 75 tokens the model reads."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit():
    box_fit = L.code_box("fit", lines=13)
    box_fit
    return (box_fit,)


@app.cell(hide_code=True)
def check_fit(box_fit):
    result_fit = L.check("fit", box_fit.value)
    result_fit
    return (result_fit,)


@app.cell(hide_code=True)
def hints_fit():
    L.hints(
        "fit",
        [
            "Step 4 of the recipe: first make the longer prompt, with the same comma and space between the parts as in `build_prompt`, then count its tokens.",
            "`count(longer)` gives the tokens of the longer prompt. When that is more than 75, the part does not fit, and `break` ends the loop.",
            "`        longer = prompt + ___ + part` and `        if count(___) > ___:`",
        ],
        why="`longer = prompt + \", \" + part` tries the next part, and `if count(longer) > 75: break` stops at the first part that does not fit; otherwise `prompt = longer` keeps it. For `C.LONG_PARTS` that gives the subject and the parts up to and including *serene*: 75 tokens.",
    )
    return


@app.cell(hide_code=True)
def text_seed_choice():
    mo.md(r"""
    ### Exercise 4. The same picture again
    """)
    return


@app.cell(hide_code=True)
def choice_seed_cell():
    choice_seed = L.choice(
        "seed",
        question="A friend made a picture with the course's image generator, and you want to make exactly the same picture on your computer. What do you need from your friend?",
        options={
            "prompt": "The prompt",
            "seed": "The prompt and the seed",
            "right": "The prompt, the negative prompt and the seed",
            "never": "Nothing helps: an image generator never makes the same picture twice",
        },
        correct="right",
        why={
            "right": "The prompt and the negative prompt decide what the model steers toward and away from, and the seed decides the random numbers it starts from. With the same model and settings, the course's pipeline then gives the same picture, as the recorded pictures show; on another computer a few pixels can differ by a shade.",
            "prompt": "The same prompt with another seed gives another picture, as the four seeds showed. What else decides the picture?",
            "seed": "Close: the prompt and the seed decide a lot. But a negative prompt changes the picture too, as in the harbor. What is still missing?",
            "never": "The random numbers come from the seed, so they can be made again. What decides the picture, besides those numbers?",
        },
    )
    choice_seed
    return (choice_seed,)


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Make a picture yourself

    Write your own prompt, negative prompt and seed, and Stable Diffusion 1.5 makes the picture on your own computer, so nothing you type leaves it. The rough picture after every step comes from TAESD, a small decoder. In the course's run a picture took {C.seconds("en")} seconds, on a processor with four cores; it needs about 6 GB of memory. Under the box you see how many tokens your prompt has. The course's own pictures show no people; the model can draw them, with the faults the lesson *Bias, copies and fakes: what image generators get wrong* is about.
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
    prompt_box = mo.ui.text_area(value=C.SEED_PROMPT, label="Your prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Make the picture")
    mo.vstack([prompt_box, negative_box, seed_box, make_button])
    return make_button, negative_box, prompt_box, seed_box


@app.cell(hide_code=True)
def demo_picture(make_button, negative_box, prompt_box, seed_box):
    _n = C.count(prompt_box.value)
    _said = f"*Your prompt has {_n} tokens; the model reads 75.*" if _n <= C.LIMIT else f"*Your prompt has {_n} tokens; the model reads 75, so the last {_n - C.LIMIT} are lost.*"
    if not imagegen.downloaded():
        _out = mo.md(_said + "\n\n*Download Stable Diffusion 1.5 first, with the button above.*")
    elif not make_button.value:
        _out = mo.md(_said + "\n\n*Press the button to make the picture.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Write a prompt in the box first.*")
    else:
        _words = {"title": "Your picture", "loading": "Loading Stable Diffusion 1.5 …",
                  "step": "Step {step} of {steps}: the rough picture of TAESD", "done": "Done in {seconds} seconds.",
                  "load": "Loading Stable Diffusion 1.5 stops with an error. Close other programs and press the button again; if it happens again, report it on GitHub.",
                  "memory": "The memory of your device is full. Close other programs, and press the button again."}
        _out = mo.Html(imagegen.demo(prompt_box.value, negative_box.value, int(seed_box.value),
                                     lambda _html: mo.output.replace(mo.Html(_html)), _words, L.lang))
    _out
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en), a prompt told a chat model what to do; for an image generator, a prompt describes what is in the picture, and what should stay out goes in the negative prompt. In [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en) the seed decided the coins; here it decides the random numbers a picture starts from. And the tokens of [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en) set how much of a prompt the model reads. The next lesson, *From DALL-E to FLUX: milestones of image generation*, shows where Stable Diffusion stands among the image generators. Later in this domain you open the model itself: *From noise to a picture, step by step* shows how a denoiser makes a picture from noise, *Inside Stable Diffusion: text encoder, denoiser and decoder* takes its three parts apart, and *Pictures and words in one space: CLIP* shows how a text encoder learned to match words with pictures.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_seed, result_build, result_fit, result_negative):
    L.wrap_up(result_build, result_negative, result_fit, choice_seed)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
