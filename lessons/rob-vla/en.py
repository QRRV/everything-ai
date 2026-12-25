# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-vla. Route: course/route/lessen/robotica.yaml. Checks, the recorded movement, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-vla", "en")
    C = L.checks   # the recorded movement, the bins, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en) and [Attention: every word looks at the others](/course/open/attn-idea?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tokens():
    quick_tokens = L.choice(
        "quick-tokens",
        question="A tokenizer turns a sentence into tokens. What does the language model get from it?",
        options={
            "right": "Token IDs: whole numbers from a fixed vocabulary",
            "letters": "Every letter as its own number, so 40 letters give 40 numbers",
            "vector": "One vector of decimals for the whole sentence, made by the tokenizer itself",
        },
        correct="right",
        why={
            "right": "A tokenizer cuts text into pieces from its vocabulary and gives the number of each piece: its token ID. The model then looks up an embedding for each ID. In this lesson, the actions of a robot become such IDs too.",
            "letters": "A real tokenizer works with pieces of words from a vocabulary: does it give one number per letter? See [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en).",
            "vector": "The vectors come later, from the embeddings of the model: what does the tokenizer itself give? See [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en).",
        },
    )
    quick_tokens
    return (quick_tokens,)


@app.cell(hide_code=True)
def quick_check_attention():
    quick_attention = L.choice(
        "quick-attention",
        question="After attention, what is the new vector of a word?",
        options={
            "right": "A weighted average of the vectors of all words",
            "best": "The vector of the one word that matches it best, the others left out",
            "sum": "The sum of the vectors of all words, every word counted the same",
        },
        correct="right",
        why={
            "right": "The dot products of the word with all words go through a softmax, and those weights give a weighted average of their vectors. In a transformer for robots, a word of the instruction can look at the parts of a camera image in the same way.",
            "best": "The softmax gives every word a weight between 0 and 1: does only one of them count? See [Attention: every word looks at the others](/course/open/attn-idea?lang=en).",
            "sum": "The weights come from how well the words match: are they all the same? See [Attention: every word looks at the others](/course/open/attn-idea?lang=en).",
        },
    )
    quick_attention
    return (quick_attention,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A robot that learns from demonstration keeps one movement for one task: for a new task, someone shows it again. A person does more with one instruction: "put the apple in the bowl" works for any apple and any bowl, on any table. Since 2023, robots get a model that works like a language model: it sees camera images, reads an instruction in words and writes the next action, learned from demonstrations of many robots and many tasks at once. To write an action like text, every number of it becomes a token. In this lesson you turn the numbers of an action into tokens and back, and measure what that costs.

    **An everyday example.** A recipe says "a pinch of salt" or "a spoon of sugar": a few words for an amount that is never exact. Whoever cooks turns the words back into an amount, close enough for the dish. A vision-language-action model does the same with every number of a movement, with 256 words for each.
    """)
    return


@app.cell(hide_code=True)
def predict_bins():
    guess_bins = L.guess(
        "how-far",
        question="A robot writes dx, how far its gripper moves forward in one step, from −2 to 2 cm, as one of 256 tokens. When it turns a token back into a number, how far off can that number be?",
        options={
            "right": "Less than 0.01 cm",
            "bin": "About 0.016 cm, the width of one bin",
            "cm": "About 1 cm, since 256 numbers are few for a smooth movement",
        },
        reveal="**Less than 0.01 cm.** 256 bins over 4 cm are each 4/256 = 0.016 cm wide, and back from its token a number becomes the middle of its bin: at most half a bin off, 0.0078 cm. For most numbers of a movement, the tokens are not what limits a robot.",
    )
    guess_bins
    return (guess_bins,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Seeing, reading, acting.** A **vision-language-action model**, or VLA, gets camera images and an instruction in words, such as "put the apple in the bowl", and gives the next actions of a robot. Inside is a transformer, as in a language model. The image is cut into small squares, each of which becomes an embedding; the words become tokens, and attention lets every position look at every other, so the word "apple" can find the apple in the image. What is new is what comes out: actions. The name comes from RT-2, of Google DeepMind in 2023. It started from models trained on images and text of the web, and trained them further on robot demonstrations. A model trained like this on the data of many robots and many tasks, which can be adapted to new robots and tasks, is called a **robot foundation model**.

        **Actions as tokens.** A transformer that writes text picks one token at a time from a fixed vocabulary. RT-2 made actions look the same: **action tokenization**. Every number of an action gets a range, such as dx, how far the gripper moves forward in one step, from −2 to 2 cm. The range is split into 256 equal bins, and the number of the bin a value falls in is its token, from 0 to 255. Back from a token, the robot takes the middle of the bin.
        """),
        mo.Html(C.bins_html(L.lang)),
        mo.md(r"""
        An action of RT-2 is 8 such numbers: one that says whether to go on or stop, three for the move of the gripper, three for its turn, and one for how far the gripper is open. The seven numbers that move the robot each have 256 bins. On the page of the project, an action reads `1 128 91 241 5 101 127 217`. The model writes it as it writes text, one token after the other. For PaLI-X, one of the two models RT-2 started from, every whole number up to 1000 has its own token already; for PaLM-E, the other, the 256 tokens it used least became the action tokens.

        **What it costs.** A number back from its token is the middle of its bin, so it is at most half a bin off. With 256 bins over 4 cm that is 0.0078 cm, small next to what a gripper does. Time costs more: the model writes 8 tokens for every action, one at a time, and the 55 billion parameters of the largest RT-2 managed 1 to 3 actions per second, on computers in the cloud. Newer models give many actions at once. π0, of Physical Intelligence in 2024, writes no action tokens: a smaller part of the network, the action expert, gives 50 actions in one go, up to 50 per second. FAST, of 2025, packs a stretch of actions into far fewer tokens.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **vision-language-action model** (VLA) | a transformer that gets camera images and an instruction in words and gives the next actions of a robot | — |
        | **action tokenization** | writing every number of an action as a token, so a transformer can write actions as it writes text | `to_token(value, low, high, bins)` |
        | **range** | the lowest and highest value a number of an action may have | `low`, `high` |
        | **bin** | one of the equal parts of the range; its number is the token | `bins` |
        | **robot foundation model** | a model trained on the data of many robots and many tasks, which can be adapted to new ones | — |
        """),
        L.watch_out("A token knows only its bin. A value outside the range falls in the first or the last bin: with a range from −2 to 2 cm, dx = 5 cm comes back as 1.99 cm. And a VLA knows the movements of its demonstrations: the makers of RT-2 write that the robot learned no new movements from the web. Its skills stay those of the robot data."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To write the actions of a robot as tokens:

    1. Choose for every number of an action a range, from `low` to `high`, that the real actions fit in.
    2. Split each range into the same number of equal bins, such as 256.
    3. To write an action, clip every number to its range, and take the number of its bin as its token.
    4. To act, turn every token back into the middle of its bin.
    5. Measure the largest error over a recorded movement: within the range, at most half a bin.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 and 5 of the recipe, and what time costs. With dx from −2 to 2 cm, the range is 4 cm wide. The cell works out the width of one bin, and half of it: the largest error within the range. Then, for an action of 8 tokens, how many tokens per second a model writes at 3, 10 and 50 actions per second. Run the cell.
    """)
    return


@app.cell
def example_width():
    _bins = 256
    _width = 4.0 / _bins          # dx runs from -2 to 2 cm: 4 cm in 256 bins
    print(_width, _width / 2)
    for _hz in [3, 10, 50]:       # actions per second
        print(_hz, 8 * _hz)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    One bin is 0.015625 cm wide, and back from its token a number is at most half that off: 0.0078125 cm. At 3 actions per second, as RT-1 acted, a model writes 24 tokens per second; at 50, as π0 can act, it would be 400, each one a full pass through the transformer.

    Below, the slider sets the number of bins, from 2 to 1024. The dashed line is dx at 25 steps of a gripper that reaches for a cup: it speeds up, slows down and nearly stops. The dots are what the robot gets back from the tokens.
    """)
    return


@app.cell(hide_code=True)
def explore_bins_cell():
    explore_bins = L.explore("bins", "Number of bins", lambda _v: C.bins_frame(_v, L.lang),
                             start=C.START_BINS, values=list(C.STOPS), role="",
                             task="Find the fewest bins with no step of the reach more than 0.05 cm off.")
    explore_bins
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    At 32 bins, the worst step is 0.06 cm off; at 64 bins, 0.03 cm. Every doubling of the bins halves their width, and with it the largest error. With 256, as in RT-2, no step is more than 0.007 cm off. More bins cost no extra tokens: every number stays one token. They do cost a vocabulary that holds them all, and every bin has to show up often enough in the demonstrations to be learned.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_to_token():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A number becomes a token

        `to_token(value, low, high, bins)` gets one number of an action, `value`, its range from `low` to `high`, and the number of bins `bins`. It should give `token`: the number of the bin `value` falls in, from 0 to `bins - 1`. The first line clips `value` to the range: `max` lifts it to at least `low`, and `min` lowers it to at most `high`. `int` drops the decimals. Replace the two `...`: how many bins `value` lies above `low`, and the last token, so a `value` equal to `high` falls in the last bin and not one past it. The check calls `to_token(1.5, -2.0, 2.0, 256)` and tries eight other numbers and ranges. The picture draws your tokens for the 25 steps of the reach, `DX`.
        """),
        L.task("Fill in the two `...`, so `to_token` gives the number of the bin `value` falls in."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_token():
    box_to_token = L.code_box("to_token", lines=6)
    box_to_token
    return (box_to_token,)


@app.cell(hide_code=True)
def check_to_token(box_to_token):
    result_to_token = L.check("to_token", box_to_token.value)
    result_to_token
    return (result_to_token,)


@app.cell(hide_code=True)
def hints_to_token():
    L.hints(
        "to_token",
        [
            "Step 3 of the recipe. What part of the range lies below `value`? And how many bins is that part?",
            "The part is `(value - low) / (high - low)`, a number from 0 to 1; times `bins`, it counts bins. The tokens run from 0 to `bins - 1`.",
            "`token = int((value - low) / (high - low) * ___)`",
        ],
        why="`(value - low) / (high - low) * bins` counts how many bins `value` lies above `low`, and `min(token, bins - 1)` keeps `high` itself in the last bin. 1.5 cm lies 3.5 cm above −2: 224 bins of 1/64 cm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_from_token():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A token becomes a number

        `from_token(token, low, high, bins)` gets a `token` and the same range and number of bins. It should give the number the robot acts on: the middle of the bin. Replace the two `...`: `width`, how wide one bin is, and how many bins above `low` the middle of bin `token` lies. The check calls `from_token(224, -2.0, 2.0, 256)` and tries six other tokens. The picture draws, for every step of `DX`, how far your number back lies from the recording.
        """),
        L.task("Fill in the two `...`, so `from_token` gives the middle of bin `token`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_from_token():
    box_from_token = L.code_box("from_token", lines=5)
    box_from_token
    return (box_from_token,)


@app.cell(hide_code=True)
def check_from_token(box_from_token):
    result_from_token = L.check("from_token", box_from_token.value)
    result_from_token
    return (result_from_token,)


@app.cell(hide_code=True)
def hints_from_token():
    L.hints(
        "from_token",
        [
            "Step 4 of the recipe. The range is `high - low` wide and holds `bins` bins: how wide is one? And bin `token` starts `token` bins above `low`: where is its middle?",
            "`width = (high - low) / bins`. The middle lies half a bin further than the left edge: `token + 0.5` bins above `low`.",
            "`return low + (token + ___) * width`",
        ],
        why="`(high - low) / bins` and `(token + 0.5)` give the middle of the bin, so every number comes back at most half a bin off. Token 224 comes back as 1.5078125 cm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_largest_error():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The largest error

        `largest_error(path, low, high, bins)` gets `path`, the values of one number over a movement, and a range and a number of bins. It should give the largest error the tokens add over the whole `path`. `to_token` and `from_token` are the course's own, as in exercises 1 and 2. For every `value`, `token` is its token, and `worst` keeps the largest error so far, with `max`. Replace the two `...`: `back`, the number the robot gets back from `token`, and the error of this step, which counts the same whether `back` lies above or below `value`. The check calls `largest_error(DX, -2.0, 2.0, 256)` and tries six other movements. The picture draws your largest error for 2 to 1024 bins.
        """),
        L.task("Fill in the two `...`, so `largest_error` gives the largest error the tokens add over `path`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_largest_error():
    box_largest_error = L.code_box("largest_error", lines=9)
    box_largest_error
    return (box_largest_error,)


@app.cell(hide_code=True)
def check_largest_error(box_largest_error):
    result_largest_error = L.check("largest_error", box_largest_error.value)
    result_largest_error
    return (result_largest_error,)


@app.cell(hide_code=True)
def hints_largest_error():
    L.hints(
        "largest_error",
        [
            "Step 5 of the recipe. Which function of exercise 2 turns `token` back into a number? And how do you make an error positive, whether it is too much or too little?",
            "`back = from_token(token, low, high, bins)`. The error is the distance between `back` and `value`: `abs` makes it positive.",
            "`worst = max(worst, abs(___ - value))`",
        ],
        why="`from_token(token, low, high, bins)` and `abs(back - value)` measure each step the way the robot would feel it. Over `DX` in 256 bins, the largest error is 0.0069 cm, under half a bin.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_range():
    mo.md(r"""
    ### Exercise 4. One jolt
    """)
    return


@app.cell(hide_code=True)
def choice_range_cell():
    choice_range = L.choice(
        "range",
        question="One demonstration has a jolt: a hand slipped, and dx is 9 cm in one step. You set `low` and `high` to the smallest and the largest dx of all demonstrations: −2 and 9 cm. What happens to all the other steps, which lie between −2 and 2 cm?",
        options={
            "right": "Their error grows: every bin is now 11/256 cm wide",
            "same": "Nothing: they still fall in their bins and come back as before",
            "jolt": "Only the jolt gets a larger error, since it lies far from all the others",
        },
        correct="right",
        why={
            "right": "With a range from −2 to 9 cm, a bin is 11/256 = 0.043 cm wide, and the largest error of `DX` grows from 0.0069 to 0.019 cm. The bins above 2 cm, nearly two thirds of them, only serve the jolt. OpenVLA, in 2024, set its range from the 0.01 to the 0.99 quantile of every number in the data: an outlier then falls in the first or the last bin, and the other values keep their narrow bins.",
            "same": "`width` in `from_token` is `(high - low) / bins`: what happens to it when `high` goes from 2 to 9?",
            "jolt": "The jolt lies at `high` itself: which bin does it fall in, and how wide are all the bins now?",
        },
    )
    choice_range
    return (choice_range,)


@app.cell(hide_code=True)
def text_history():
    mo.vstack([
        mo.md(r"""
        ### Where this idea comes from

        In December 2022, Google published RT-1: a transformer of 35 million parameters that wrote every action as tokens of 256 bins, three times per second. It learned from about 130,000 episodes on 13 robots, collected over 17 months, with more than 700 tasks. In July 2023, Google DeepMind trained RT-2 from models of images and text, PaLI-X and PaLM-E, up to 55 billion parameters, and called such models vision-language-action models. On objects, backgrounds and rooms the robots had not seen, RT-2 succeeded in 62% of the tries, and RT-1 in 32%. In October 2023, labs of 21 institutions shared their robot data as Open X-Embodiment: more than a million trajectories of 22 kinds of robots. Octo (May 2024) and OpenVLA (June 2024) were open models trained on that data. OpenVLA, with 7 billion parameters, did 16.5 percentage points better than RT-2-X of 55 billion over 29 tasks. In October 2024, π0 gave 50 actions at once, learned from more than 10,000 hours of robot data. In March 2025 came Gemini Robotics of Google DeepMind, built on its Gemini models, and GR00T N1 of NVIDIA, an open model of 2.2 billion parameters for humanoid robots: a slow part that sees and reads, and a fast part that moves, at 120 actions per second. And in June 2025, Hugging Face released SmolVLA, with 450 million parameters, trained on about 480 datasets the community had shared, and small enough for an ordinary computer.
        """),
        mo.Html(C.models_html(L.lang)),
    ])
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Show it how: learning from demonstration](/course/open/rob-learning-from-demonstration?lang=en), one robot learned one movement from three recordings; here one transformer learns from demonstrations of many robots. Its attention lets the words of an instruction look at the camera image, as in [Attention: every word looks at the others](/course/open/attn-idea?lang=en), and it writes its actions as tokens, like the token IDs of [Tokens: how real LLMs chop up text](/course/open/lm-tokens-outside?lang=en). The domain *Robotics and embodied AI* builds on this: in the next lesson, *A language model as the planner of a robot*, a language model does not move the robot itself, but splits a task into steps that other parts of the robot carry out.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_range, result_from_token, result_largest_error, result_to_token):
    L.wrap_up(result_to_token, result_from_token, result_largest_error, choice_range)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
