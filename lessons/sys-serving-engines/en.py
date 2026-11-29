# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-serving-engines. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-serving-engines", "en")
    C = L.checks   # the made-up serving engine, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_queue():
    quick_queue = L.choice(
        "quick-queue",
        question="A server answers one request at a time and needs 6 seconds for each. A new request comes every 5 seconds. What happens to the TTFT of the requests, one after the other?",
        options={
            "same": "It stays the same: every request needs 6 seconds",
            "right": "Each request waits 1 second longer than the one before it",
            "half": "It halves: the server gets quicker as it warms up",
            "tpot": "Only the TPOT grows, as the server writes for more requests at once",
        },
        correct="right",
        why={
            "right": "The server needs 6 seconds for each request, and a new one comes every 5, so each request finds the server busy 1 second longer than the one before. In this lesson, requests wait in the same way for a batch to be done.",
            "same": "6 seconds is the work for one request. How long does a request wait when the request before it is not done yet? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
            "half": "Nothing in this server gets quicker. What happens when requests come faster than the server finishes them? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
            "tpot": "This server answers one request at a time, so its TPOT stays the same. What happens to the wait for the first token? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
        },
    )
    quick_queue
    return (quick_queue,)


@app.cell(hide_code=True)
def quick_check_goodput():
    quick_goodput = L.choice(
        "quick-goodput",
        question="In one minute, a server writes more tokens per second than ever, and its goodput falls. What happened?",
        options={
            "right": "More requests waited too long for their first token or between tokens",
            "faster": "Every request got its first token sooner than before",
            "units": "Nothing went wrong: goodput is the throughput counted in requests instead of tokens",
            "tokens": "The answers got longer, and goodput counts tokens per request",
        },
        correct="right",
        why={
            "right": "The goodput counts only the requests within the promised limits on the TTFT and the TPOT. A busy server can write more tokens than ever while more users wait too long. In this lesson, continuous batching raises both numbers.",
            "faster": "Sooner first tokens would raise the goodput. Which requests does the goodput count? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
            "units": "The throughput counts all tokens, and the goodput only the requests within the limits. Which requests does the goodput leave out? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
            "tokens": "The goodput counts requests, not tokens. Which requests does it count? See [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en).",
        },
    )
    quick_goodput
    return (quick_goodput,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A chat service has thousands of users at once, and a GPU costs the same per hour whether it writes for one of them or for sixty-four. In *Quick or cheap: the latency and the cost of an answer*, batching let one step write a token for every request in the batch, for little more than the cost of one. But answers differ in length: one user asks for a yes or a no, another for a whole essay. Put both in one batch, and the short answer is done long before the long one. What happens to its slot, and to the users who wait for one? This lesson shows the way out that every serving engine takes today, and which engine is made for what.

    **An everyday example.** A hair salon has four chairs. One way to run it: let four customers in, and let the next four in only when all four are done. A quick trim then leaves its chair empty while a long treatment goes on, and the customers outside wait. The other way: as soon as a chair is free, the next customer sits down. The same chairs and the same staff serve more customers, and nobody waits for the slowest treatment.
    """)
    return


@app.cell(hide_code=True)
def predict_fifth():
    guess_fifth = L.guess(
        "fifth",
        question="A server starts a batch of four requests, whose answers get 20, 30, 40 and 400 tokens. Each step gives every request in the batch one token, and the batch stays together until all four answers are done. A fifth request comes in just after the batch starts. After how many steps does it get its first token, do you think?",
        options={
            "one": "After 20 steps: as soon as the shortest answer is done",
            "sum": "After 490 steps: when the batch has written all 490 of its tokens, one at a time",
            "right": "After 400 steps: when the longest answer is done",
            "mean": "After about 123 steps: the average length of the four answers",
        },
        reveal="**After 400 steps**: a batch that stays together keeps its slots until its longest answer is done. The answers of 20, 30 and 40 tokens are done early, and their slots write nothing for the rest of the 400 steps, while the fifth request waits outside. With continuous batching, from *The idea*, it would take the first free slot after 20 steps.",
    )
    guess_fifth
    return (guess_fifth,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Static batching.** A server makes a batch of the requests that wait, as many as it has room for: its slots. Every step gives each request in the batch one token. With **static batching**, the batch stays together until its longest answer is done, and only then does the next batch start. A short answer is done early, and its slot writes nothing for the rest of the batch. A batch takes as many steps as its longest answer, and the share of the slots that write a token is:
        """),
        L.formula(r"\text{busy share} = \frac{\text{tokens of all answers}}{\text{slots} \times \text{steps}}"),
        mo.md(r"""
        **Continuous batching.** With **continuous batching**, the server looks at the batch after every step: a request whose answer is done leaves, and a waiting request takes its slot in the next step. No slot waits for the longest answer. The picture shows eight requests, A to H, with 4 slots: a row for each slot, and for each request a bar from the step it joins to its last token. With static batching, E to H wait until A is done after 7 steps, and the eight answers take 13 steps; with continuous batching, E joins in step 2, as soon as B is done, and all eight are done after 10.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Serving engines.** A **serving engine** is the program that runs a language model for many users at once: it takes in requests, batches them continuously, keeps track of the memory each answer needs, and streams the tokens back. Four are used most in 2026, and all four are free to use, with their code in public:

        | Engine | Made by | Made for |
        |---|---|---|
        | vLLM | UC Berkeley, 2023 | many users, on GPUs of several makers; it keeps what the model stores for each token in small blocks, so that no memory is held for tokens that never come, and more requests fit in a batch |
        | SGLang | LMSYS, 2024 | many users as well; it keeps what the model worked out for the start of a prompt, so that a prompt that starts with the same text skips that part of the prefill |
        | TensorRT-LLM | NVIDIA, 2023 | the most speed out of NVIDIA GPUs: it turns a model into code tuned for one kind of NVIDIA GPU, and runs on nothing else |
        | llama.cpp | Georgi Gerganov, 2023 | one or a few users on an ordinary computer, a laptop or a phone, with or without a GPU; it stores the weights in fewer bytes, so a model needs less memory |

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **static batching** | "STAT-ik BATCH-ing" | batching in which a batch keeps its slots until its longest answer is done, and the next batch waits | `lengths[first:first + slots]` |
        | **continuous batching** | "con-TIN-yoo-us BATCH-ing" | batching in which, after every step, finished requests leave the batch and waiting requests take their slots | `left` without its finished requests |
        | **serving engine** | "SER-ving EN-jin" | a program that runs a language model for many users at once, with continuous batching, such as vLLM | — |
        """),
        L.watch_out("The exercises and the demo leave out the prefill: a request writes its first token in the step it joins. In a real engine, a request that joins brings its prefill into that step, which makes the step longer for every request in the batch. Engines such as vLLM split a long prompt over several steps, so that the others are not held up for long."),
        L.watch_out("The server of llama.cpp batches continuously too, with a few slots. It is made for one computer and a few users; vLLM, SGLang and TensorRT-LLM for GPU servers with many."),
        L.watch_out("Serving engines change fast: the quickest one today may be overtaken next year, and each adds new tricks. Continuous batching is in all four, and the idea stays."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find in which step each request gets its first token, and how many tokens per second a server writes:

    1. Write down how many tokens each answer gets, in the order the requests came, and how many slots a batch has.
    2. Static batching: take the requests `slots` at a time. A batch starts when the batch before it is done, and takes as many steps as its longest answer.
    3. Continuous batching: before each step, give every free slot to the next waiting request. In each step, every request in the batch writes one token, and a request whose answer is done leaves.
    4. A request that joins in step *s* with an answer of *n* tokens writes in steps *s* to *s* + *n* − 1: the step after its last token is *s* + *n*.
    5. The tokens per second are the tokens of all answers, divided by the seconds until the last answer is done: the step after its last token, times the time of a step.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Four requests that wait at once, with answers of 4, 1, 1 and 2 tokens, and 2 slots. With static batching, the batches are the first two requests and the last two: `range(0, 4, 2)` counts 0 and 2, where each batch begins. A list comprehension can end with `if`: `[n for n in lengths if n >= 2]` keeps only the answers of 2 tokens or more. Run the cell.
    """)
    return


@app.cell
def example_batches():
    import numpy as np

    lengths = [4, 1, 1, 2]                      # the tokens of each answer, in the order they came
    for first in range(0, len(lengths), 2):     # where each batch of 2 begins
        print("batch", lengths[first:first + 2], "takes", max(lengths[first:first + 2]), "steps")
    print("answers of 2 tokens or more:", [n for n in lengths if n >= 2])
    print("tokens of all answers:", np.sum(lengths))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first batch takes 4 steps, as long as its answer of 4 tokens; the answer of 1 token is done after 1 step, and its slot writes nothing for 3. The second batch starts at step 4 and takes 2 more: 6 steps for 8 tokens, while 2 slots could write 12 tokens in 6 steps. With continuous batching, the third request joins in step 1 and the fourth in step 2, and all four are done after 4 steps: 8 tokens in 8 slot steps, none empty.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_static():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Static batching

        `static_starts(lengths, slots)` gets `lengths`, the tokens of the answer of each waiting request, and `slots`, the room in a batch. It should give back, for each request, the step in which it joins the batch, with static batching. The loop `for first in range(0, len(lengths), slots)` goes over the batches: `batch` holds the answers of one batch, and the inner loop `for k in range(len(batch))` runs `starts.append(step)` once for every request in it. Replace the `...` so that `step` becomes the step at which the next batch starts. The check calls `static_starts([6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 4)`, ten requests A to J with 4 slots, which should give `[0, 0, 0, 0, 8, 8, 8, 8, 13, 13]`, and tries other requests.
        """),
        L.task("Make `step` the step at which the next batch starts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_static():
    box_static = L.code_box("static", lines=10)
    box_static
    return (box_static,)


@app.cell(hide_code=True)
def check_static(box_static):
    result_static = L.check("static", box_static.value)
    result_static
    return (result_static,)


@app.cell(hide_code=True)
def hints_static():
    L.hints(
        "static",
        [
            "Step 2 of the recipe: the next batch starts when this batch is done, and a batch takes as many steps as its longest answer. `step` is where this batch started, and `max` gives the largest number in a list.",
            "A batch that starts at step 10, with answers of 3, 9 and 2 tokens, is done after 9 steps: the next batch starts at step 19.",
            "`        step = step + ___`",
        ],
        why="`step = step + max(batch)`. The first batch, A to D, takes 8 steps, as long as C; E to H start at step 8 and take 5 steps, as long as F; I and J start at step 13 and are done 3 steps later: 16 steps in all.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_continuous():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Continuous batching

        `continuous_starts(lengths, slots)` should give back the same list, with continuous batching. `left` holds, for each request in the batch, the tokens it still has to write. Before each step, the inner `while` gives free slots to waiting requests: `starts.append(step)` notes the step in which the next request joins, and `left.append(lengths[len(starts) - 1])` puts its answer in the batch. Then the step writes one token for every request in `left`. Replace the `...` with what `left` holds after the step: one token fewer for each request, without the requests that are done. The outer `while` stops once every request has joined. The check calls `continuous_starts([6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 4)`, which should give `[0, 0, 0, 0, 2, 3, 3, 5, 6, 8]`, and tries other requests.
        """),
        L.task("Make `left` hold the tokens still to write after this step, for the requests that are not done."),
    ])
    return


@app.cell(hide_code=True)
def exercise_continuous():
    box_continuous = L.code_box("continuous", lines=12)
    box_continuous
    return (box_continuous,)


@app.cell(hide_code=True)
def check_continuous(box_continuous):
    result_continuous = L.check("continuous", box_continuous.value)
    result_continuous
    return (result_continuous,)


@app.cell(hide_code=True)
def hints_continuous():
    L.hints(
        "continuous",
        [
            "Step 3 of the recipe: each request in `left` writes one token in this step, so a request with `n` tokens left has `n - 1` after it. Which requests have nothing left to write after this step? Those should not stay in the list.",
            "A batch with 3, 1 and 5 tokens left writes one token for each: then 2, 0 and 4 are left, and the request with 0 leaves. The list becomes `[2, 4]`.",
            "`        left = [n - 1 for n in left if ___]`",
        ],
        why="`left = [n - 1 for n in left if n > 1]`. B is done after 2 steps, so E joins in step 2; D and E are done after step 2, so F and G join in step 3. All ten answers are done after 10 steps.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_throughput():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Tokens per second

        `tokens_per_second(starts, lengths, step_ms)` gets the steps in which the requests join, as your functions give them, the tokens of their answers, and the ms of one step. It should give back the tokens per second the server writes, from the first step until the last answer is done. `np.array(starts) + np.array(lengths)` adds the two lists number by number, so `ends[k]` is the step after the last token of request `k`. Replace the `...` so that `seconds` is the time until the last answer is done, in seconds; the last line divides `np.sum(lengths)`, all the tokens, by it. The code begins with `import numpy as np`, as in the worked example. The check calls `tokens_per_second([0, 0, 0, 0, 8, 8, 8, 8, 13, 13], [6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 20)`, static batching of the ten requests with a step of 20 ms, which should give `112.5`, and tries continuous batching and other requests.
        """),
        L.task("Make `seconds` the time until the last answer is done."),
    ])
    return


@app.cell(hide_code=True)
def exercise_throughput():
    box_throughput = L.code_box("throughput", lines=7)
    box_throughput
    return (box_throughput,)


@app.cell(hide_code=True)
def check_throughput(box_throughput):
    result_throughput = L.check("throughput", box_throughput.value)
    result_throughput
    return (result_throughput,)


@app.cell(hide_code=True)
def hints_throughput():
    L.hints(
        "throughput",
        [
            "Step 5 of the recipe: the server writes until the answer that ends last is done, and that need not be the last request in the list. Its step times `step_ms` gives `seconds` in ms; divided by 1000, in seconds.",
            "Answers that end after steps 6, 9 and 7, with steps of 25 ms: the server writes for 9 steps, 225 ms, or 0.225 seconds.",
            "`    seconds = ___ * step_ms / 1000`",
        ],
        why="`seconds = max(ends) * step_ms / 1000`. Static batching: 16 steps of 20 ms, 0.32 seconds, for 36 tokens: 112.5 tokens per second. Continuous batching: 10 steps, 0.2 seconds, 180 tokens per second.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### A busy serving engine

    The demo runs a made-up serving engine on the made-up GPU of *Quick or cheap: the latency and the cost of an answer*: a step takes 20 ms, plus 0.1 ms for every request in the batch. 400 made-up requests arrive at random, at the pace you set, with answers of 6 to 915 tokens, most of them short. The engine handles them once with static batching and once with continuous batching, and draws for each moment how many of its slots write a token. Under each strip: how long a request waited for its first token on average, and how many got it within 3 seconds, the limit of [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en). As in the exercises, the prefill is left out.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_rate = mo.ui.slider(start=1, stop=12, step=1, value=4, label="Requests per second", show_value=True)
    demo_slots = mo.ui.slider(steps=[8, 16, 32, 64], value=32, label="Slots in the batch", show_value=True)
    mo.vstack([
        demo_rate,
        demo_slots,
        L.task("Start at 4 requests per second and 32 slots, and compare the two ways. Then lower the requests to 1 per second: does static batching keep up now? Raise them to 12: from how many requests per second does continuous batching fall behind with 32 slots, and what do 64 slots do?"),
    ])
    return demo_rate, demo_slots


@app.cell(hide_code=True)
def demo_picture(demo_rate, demo_slots):
    mo.Html(C.demo_picture(demo_rate.value, demo_slots.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    At 4 requests per second with 32 slots, continuous batching keeps up: it writes 566 tokens per second, as fast as the requests ask for them, and a request waits 0.03 seconds for its first token on average. Static batching falls behind: it writes 322 tokens per second, the requests pile up, and a request waits 37.5 seconds for its first token on average; 6% get it within 3 seconds. Even at 1 request per second, when static batching keeps up with the tokens, a request waits 4.9 seconds on average, as a batch with one long answer keeps new requests out: 40% get the first token within 3 seconds. With 32 slots, continuous batching falls behind between 8 and 10 requests per second; 64 slots keep up with 12, at 1,242 tokens per second.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_engine():
    mo.md(r"""
    ### Exercise 4. Which engine fits

    A small office wants a language model for three people, on one ordinary computer without a GPU, and nothing may leave the building.
    """)
    return


@app.cell(hide_code=True)
def choice_engine_cell():
    choice_engine = L.choice(
        "engine",
        question="Which serving engine fits best?",
        options={
            "vllm": "For many users on GPU servers: vLLM",
            "sglang": "For many users whose prompts start with the same long text: SGLang",
            "tensorrt": "For the most speed out of NVIDIA GPUs: TensorRT-LLM",
            "right": "For an ordinary computer and a few users: llama.cpp",
        },
        correct="right",
        why={
            "right": "The engine llama.cpp runs on an ordinary computer, with or without a GPU, and with its weights in fewer bytes, a model fits in its memory. Three people are few enough for its slots. The other three engines are made for GPU servers with many users.",
            "vllm": "vLLM is made for many users on GPUs. Does the office have a GPU, or many users?",
            "sglang": "SGLang is made for many users on GPUs as well. What does the office's computer have, and what does it lack?",
            "tensorrt": "TensorRT-LLM runs only on NVIDIA GPUs. Which engine runs on a computer without one?",
        },
    )
    choice_engine
    return (choice_engine,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [TTFT, TPOT, throughput and goodput](/course/open/sys-ttft-tpot?lang=en) measured the waits a user feels and counted what a server gets done; continuous batching raises the throughput and keeps the TTFT low, so the goodput rises with it. The batching itself comes from *Quick or cheap: the latency and the cost of an answer*: one step reads the weights once and gives every request in the batch a token. The next lesson is *At the edge: devices, sensors and the cloud*: when a model runs on a small device near its data, instead of on a server in the cloud.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_engine, result_continuous, result_static, result_throughput):
    L.wrap_up(result_static, result_continuous, result_throughput, choice_engine)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
