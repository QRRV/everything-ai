# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-latency-and-cost. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-latency-and-cost", "en")
    C = L.checks   # the made-up GPU, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bill():
    quick_bill = L.choice(
        "quick-bill",
        question="A model trains on 16 GPUs for 3 days, day and night, and one GPU hour costs 2 dollars. What does the run cost?",
        options={
            "days": "96 dollars",
            "hours": "1,152 dollars",
            "right": "2,304 dollars",
            "more": "55,296 dollars",
        },
        correct="right",
        why={
            "right": "16 GPUs × 72 hours = 1,152 GPU hours, and at 2 dollars each that is 2,304 dollars. This lesson uses the price of a GPU hour for something else: what the tokens of a running model cost.",
            "days": "96 is 16 GPUs × 3 days × 2 dollars: that prices GPU days, not GPU hours. How many hours does a day have? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "hours": "1,152 is the GPU hours: 16 × 3 × 24. What does each of them cost? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "more": "55,296 counts the 24 hours of a day twice. How many GPU hours do 16 GPUs use in 3 days? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_bill
    return (quick_bill,)


@app.cell(hide_code=True)
def quick_check_same():
    quick_same = L.choice(
        "quick-same",
        question="A run of 30,000 GPU hours moves from 250 GPUs to 500 GPUs. What changes?",
        options={
            "right": "It takes half as many days, for the same bill",
            "cheaper": "It costs half as much, in the same days",
            "both": "It takes half as many days and costs half as much",
            "dearer": "It costs twice as much",
        },
        correct="right",
        why={
            "right": "The GPU hours stay 30,000, so the bill stays the same; twice as many GPUs finish them in half the days. In this lesson, the same GPU hour pays for more tokens when the GPU serves many people at once.",
            "cheaper": "The bill is the GPU hours times the price of one, and the GPU hours stay 30,000. What do twice as many GPUs change? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "both": "The days halve, but the GPU hours stay 30,000. What happens to the bill? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "dearer": "Twice as many GPUs for half the days use the same GPU hours. What does that do to the bill? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_same
    return (quick_same,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Training a model is paid once; using it is paid every day. A service that answers people with a language model rents GPUs around the clock, and every answer takes some of their time. The people want their answer quickly, and the service wants each token to cost as little as possible. These two pull against each other, and the choice between them decides what a token costs: from more than ten dollars per million tokens to a few cents, on the same GPU.

    **An everyday example.** A taxi takes you alone and leaves at once: quick, but you pay for the whole car. A bus takes fifty people for about the same fuel, so a seat costs far less, but the bus stops for the others and you arrive a little later. A GPU that answers one request at a time is the taxi; a GPU that answers many at once is the bus.
    """)
    return


@app.cell(hide_code=True)
def predict_step():
    guess_step = L.guess(
        "step64",
        question="The demo below runs a stand-in for a language model: 8 layers of 2,048 units. On the course's computer, one step for 1 request takes 1.66 ms. How long does one step for 64 requests at once take, do you think?",
        options={
            "same": "About 1.7 ms: the step reads the same weights",
            "twice": "About 4 ms: twice as long",
            "right": "About 12 ms: 7 times as long, for 64 times the work",
            "times": "About 106 ms: 64 times as long, one request after the other",
        },
        reveal="**About 12 ms**: 11.96 ms, 7.2 times as long as one request, for 64 times the work. So the 64 requests get almost 9 times as many outputs per second as one request alone. Part of each step is the same however many requests it serves; *The idea* below shows which part.",
    )
    guess_step
    return (guess_step,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **One token per step.** A language model writes its answer one token at a time, and each token takes one step: one run through the whole model. In each step, the GPU reads all the weights of the model. For a single request, that reading takes most of the time of the step, and the work on its one token is small next to it.

        **Batching.** A server can run the requests of many users through the model together, in one batch. Each step then reads the weights once and gives every request in the batch one token. This is **batching**. The reading stays the same, and only the work for the requests grows, so a step with 64 requests takes far less than 64 times as long as a step with one. A simple model of one step:
        """),
        L.formula(r"\text{step} = \text{fixed part} + \text{batch} \times \text{part per request}"),
        mo.md(r"""
        and the tokens per second of the GPU are the batch divided by the time of a step. The picture shows one step of a made-up GPU, with 20 ms for reading the weights and 0.1 ms for each request.

        **Waiting.** The time a user waits for an answer is its latency. An answer of 500 tokens takes 500 steps, so its latency is 500 times the time of a step. A larger batch makes each step a little longer, and so every answer a little slower.

        **Cost per token.** A GPU costs its price per hour, busy or not. The **cost per token** is that price divided by the tokens the GPU makes in the hour; providers of language models give it per million tokens:
        """),
        L.formula(r"\text{dollars per million tokens} = \frac{\text{price per hour}}{\text{tokens per second} \times 3600} \times 10^{6}"),
        mo.md(r"""
        More tokens per second for the same price make every token cheaper. So a provider chooses: small batches for quick answers, large batches for cheap tokens.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **batching** | "BATCH-ing" | running the requests of many users through a model together, so that each step gives every request one token | `batch / step_ms * 1000` |
        | **cost per token** | "kawst per TOH-ken" | the price of a GPU hour divided by the tokens the GPU makes in that hour, usually given per million tokens | `price_per_hour / tokens_per_hour` |
        """),
        L.watch_out("Batching pays off while the requests share the reading of the weights. The more requests, the more their own work counts: on the made-up GPU, a batch of 256 makes each step more than twice as long as one request."),
        L.watch_out("A GPU costs its price per hour even in an hour without requests, so quiet hours make every token more expensive. And the cost per token counts the GPU alone: power, people and the rest of the server come on top, as in [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en)."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the latency and the cost of serving a model:

    1. Find how long one step takes for each size of the batch: measure it, or use a model with a fixed part and a part per request.
    2. The tokens per second are the batch divided by the seconds of one step.
    3. An answer of *n* tokens takes *n* steps: *n* times the time of one step is how long a user waits.
    4. Dollars per million tokens: the price per hour, divided by the tokens per second times 3,600, times 10<sup>6</sup>.
    5. Take the largest batch whose answers stay within the time users accept.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The made-up GPU of the picture, at 2 dollars an hour: for batches of 1, 8, 64 and 256 requests, the time of one step, the tokens per second, how long an answer of 500 tokens takes, and what a million tokens cost. `round(x, 2)` rounds `x` to two decimals. Run the cell.
    """)
    return


@app.cell
def example_batches():
    price = 2          # dollars for one hour of the GPU
    answer = 500       # tokens in one answer

    for batch in [1, 8, 64, 256]:
        step = 20 + 0.1 * batch                 # ms: reading the weights, and the work for each request
        per_second = batch / step * 1000        # tokens per second, for all requests together
        seconds = answer * step / 1000          # how long one answer takes
        dollars = price / (per_second * 3600) * 10 ** 6
        print("batch", batch, "|", round(step, 1), "ms per step |", round(per_second), "tokens/s |",
              round(seconds, 2), "s per answer |", round(dollars, 2), "dollars per million tokens")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    One request at a time gets 50 tokens per second, at 11.17 dollars per million tokens. A batch of 64 gets 2,424 tokens per second, 49 times as many, at 0.23 dollars, while each answer takes 13.2 seconds instead of 10.05. With 256 requests, a million tokens cost 0.10 dollars, but each answer takes 22.8 seconds, more than twice as long as alone. Which batch is right depends on how long the users want to wait, and exercise 3 picks it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The cost of a million tokens

        `cost_per_million(price_per_hour, tokens_per_second)` should give back what a million tokens cost on a GPU that costs `price_per_hour` dollars an hour and makes `tokens_per_second` tokens per second. Replace the `...`. The check calls `cost_per_million(2, 50)`, about one request at a time on the made-up GPU, which should give about `11.11`, and tries other prices and speeds.
        """),
        L.task("Make `cost_per_million` give back the dollars for a million tokens."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=3)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "cost",
        [
            "Step 4 of the recipe: in an hour the GPU makes `tokens_per_second` tokens in each of 3,600 seconds. `price_per_hour` divided by the tokens of that hour is the cost of one token, and a million tokens cost `10 ** 6` times as much.",
            "A GPU of 10 dollars an hour that makes 1 token per second makes 3,600 tokens in an hour: one token costs 10 / 3,600 dollars, and a million tokens about 2,778 dollars.",
            "`    return price_per_hour / (___) * 10 ** 6`",
        ],
        why="`return price_per_hour / (tokens_per_second * 3600) * 10 ** 6`. At 50 tokens per second, the GPU makes 180,000 tokens in an hour: 2 dollars / 180,000 × 10<sup>6</sup> = 11.11 dollars per million tokens.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The tokens per second of a batch

        `tokens_per_second(batch, fixed_ms, per_request_ms)` should give back the tokens per second of a GPU that serves `batch` requests at once, when a step takes `fixed_ms` ms for reading the weights and `per_request_ms` ms more for each request in the batch. The last line turns the ms of one step into tokens per second. Replace the `...` so that `step_ms` is the ms of one step. The check calls `tokens_per_second(64, 20, 0.1)`, a batch of 64 on the made-up GPU, which should give about `2424.24`, and tries other GPUs.
        """),
        L.task("Make `step_ms` the ms of one step for the whole batch."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=5)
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
            "Step 1 of the recipe: a step pays `fixed_ms` once, for the whole batch, and `per_request_ms` for each of the `batch` requests. Together that makes `step_ms`.",
            "With a fixed part of 5 ms and 0.5 ms per request, a step for 10 requests takes 5 + 5 = 10 ms and gives 10 tokens: 1,000 tokens per second.",
            "`    step_ms = fixed_ms + ___`",
        ],
        why="`step_ms = fixed_ms + batch * per_request_ms`. For a batch of 64: 20 + 6.4 = 26.4 ms per step, so 64 / 26.4 × 1,000 = 2,424 tokens per second, against 50 for one request alone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_batch():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Quick enough, and as cheap as possible

        `largest_batch(batches, step_ms, answer_tokens, limit_seconds)` should give back the largest batch from the list `batches` whose answers of `answer_tokens` tokens take at most `limit_seconds` seconds, or 0 when none fits. `step_ms[i]` is how long one step takes with `batches[i]` requests at once. The loop `for i in range(len(batches))` goes over the batches from small to large, and `best` keeps the last one that fits. Replace the `...` so that `seconds` is how long one answer takes, in seconds. The check calls `largest_batch(BATCHES, STEP_MS, 500, 15)`, where `BATCHES` is `[1, 2, 4, 8, 16, 32, 64, 128, 256]` and `STEP_MS` the steps of the made-up GPU, `[20.1, 20.2, 20.4, 20.8, 21.6, 23.2, 26.4, 32.8, 45.6]`. That should give `64`, and the check tries other limits and GPUs.
        """),
        L.task("Make `seconds` the time of one answer, in seconds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_batch():
    box_batch = L.code_box("batch", lines=9)
    box_batch
    return (box_batch,)


@app.cell(hide_code=True)
def check_batch(box_batch):
    result_batch = L.check("batch", box_batch.value)
    result_batch
    return (result_batch,)


@app.cell(hide_code=True)
def hints_batch():
    L.hints(
        "batch",
        [
            "Step 3 of the recipe: an answer of `answer_tokens` tokens takes `answer_tokens` steps of `step_ms[i]` ms each, and `seconds` gives that time in seconds.",
            "With steps of 20 ms, an answer of 100 tokens takes 2,000 ms: 2 seconds. Within a limit of 2.2 seconds, steps of up to 22 ms fit.",
            "`        seconds = ___ / 1000`",
        ],
        why="`seconds = step_ms[i] * answer_tokens / 1000`. On the made-up GPU, a batch of 64 takes 26.4 × 500 / 1,000 = 13.2 seconds per answer, within 15, and a batch of 128 takes 16.4 seconds, too long: the answer is 64.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Batching on your computer

    The demo runs a stand-in for a language model on your computer: 8 layers of 2,048 units, without the parts that pick a token. Each row of a batch stands for one request, and a step gives every request one output, as a step of a language model gives one token. The demo times one step for 1, 4, 16, 64 and 256 requests at once, the median of 20 steps each. Press the button; measuring takes a few seconds.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Measure on my computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not measure_button.value:
        _out = mo.md("*Press the button to measure on your computer.*")
    else:
        _m = C.demo()
        _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    On the course's computer, a step for one request took 1.66 ms, about 602 tokens per second, and a step for 64 requests 11.96 ms: 7.2 times as long, for almost 9 times the tokens per second. On the made-up GPU, 64 requests made a step only a third longer. A CPU does few FLOPs for each number it reads, so the work for each request weighs more there; a GPU computes far faster than it reads its weights, and batching pays off most on a GPU. The numbers move from run to run: across five runs on the course's computer, the ratio for 64 requests went from 6.8 to 8.7.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_batchapi():
    mo.md(r"""
    ### Exercise 4. Half the price, within a day

    OpenAI and Anthropic, two makers of language models, offer a batch option: you hand in many requests at once, get the answers within 24 hours, and pay half the usual price.
    """)
    return


@app.cell(hide_code=True)
def choice_batchapi_cell():
    choice_batchapi = L.choice(
        "batchapi",
        question="Why can they charge half the price?",
        options={
            "shorter": "Batch answers are cut short, so they hold fewer tokens",
            "right": "They can wait for room and run large, full batches, so each token takes less GPU time",
            "smaller": "Batch requests go to a smaller and weaker model, which costs less for each token, and nobody checks the answers",
            "cool": "Waiting a day lets the GPUs cool down and compute faster",
        },
        correct="right",
        why={
            "right": "With a day to answer, the provider can fill quiet hours and large batches. Each step then serves many requests, the GPU makes more tokens per hour for the same price, and each token costs less. The user pays with time: the latency goes from seconds to hours.",
            "shorter": "The answers of a batch option are as long as the usual ones. What does a day of time let the provider do with the requests?",
            "smaller": "A batch option uses the same models as the usual one. What does a day of time let the provider do with its GPUs?",
            "cool": "A GPU does not compute faster after a rest. What changes when a provider does not have to answer at once?",
        },
    )
    choice_batchapi
    return (choice_batchapi,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en) priced a training by its GPU hours; this lesson priced the use of a model the same way, per million tokens. *How fast is your model? FLOPs, FLOP/s and tokens per second* already showed that 100 texts at once gave 11 times the characters per second of one; here the same effect decides what a token costs, and how long a user waits. That begins the module *Inference*, on running a trained model for the people who use it. The next lesson is *Reading and writing: prefill and decode*: why each step reads all the weights, and why reading a long request costs less per token than writing a long answer.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_batchapi, result_batch, result_cost, result_speed):
    L.wrap_up(result_cost, result_speed, result_batch, choice_batchapi)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
