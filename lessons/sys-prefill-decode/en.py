# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-prefill-decode. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-prefill-decode", "en")
    C = L.checks   # the demo with the chat model, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en) and [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_read():
    quick_read = L.choice(
        "quick-read",
        question="The memory of a GPU reads 2 TB per second. How long does it take to read 8 GB of weights once?",
        options={
            "milli16": "16 milliseconds",
            "seconds": "4 seconds",
            "right": "4 milliseconds",
            "quarter": "0.25 milliseconds",
        },
        correct="right",
        why={
            "right": "8 GB / 2,000 GB per second = 0.004 seconds: 4 ms. This lesson shows that a language model reads all its weights like this for every token it writes.",
            "milli16": "16 multiplies the 8 GB by the 2 TB per second. What do you do with the bytes and the bytes per second? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
            "seconds": "4 seconds divides 8 by 2, but 2 TB per second is 2,000 GB per second. How long do 8 GB take at that rate? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
            "quarter": "0.25 is 2 divided by 8, the wrong way around. Which number goes on top: the bytes, or the bytes per second? See [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en).",
        },
    )
    quick_read
    return (quick_read,)


@app.cell(hide_code=True)
def quick_check_batch():
    quick_batch = L.choice(
        "quick-batch",
        question="On the made-up GPU, a step reads the weights in 20 ms and takes 0.1 ms more for each request in the batch. How many tokens per second does a batch of 100 requests get?",
        options={
            "right": "3,333 tokens per second",
            "one": "50 tokens per second",
            "fixed": "5,000 tokens per second, the weights alone",
            "slow": "33 tokens per second",
        },
        correct="right",
        why={
            "right": "A step takes 20 + 100 × 0.1 = 30 ms and gives each of the 100 requests one token: 100 / 0.030 = 3,333 tokens per second. This lesson looks inside such a step, and at why reading the weights takes most of it.",
            "one": "50 tokens per second is one request alone: 1 token every 20 ms. How many tokens does a step for 100 requests give? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
            "fixed": "5,000 counts only the 20 ms of reading the weights. What do the 100 requests add to each step? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
            "slow": "33 tokens per second is one token every 30 ms: one request in a step of 100. How many requests get a token in each step? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
        },
    )
    quick_batch
    return (quick_batch,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Paste a long text into a chat model and ask for a short answer: the answer starts after a moment, and then comes word by word. A long answer takes far longer than a long text to read. Providers of language models price that difference: a token the model writes costs several times as much as a token it reads. Where the difference comes from decides how fast a model answers, and what each answer costs.

    **An everyday example.** A translator works with a heavy dictionary on a shelf across the room. To read a page, the translator fetches the dictionary once and looks up all the words of the page in one go. Writing goes differently: each word of the translation depends on the words before it, so the translator walks to the shelf again for every word. Reading a page takes one walk; writing a page takes a walk per word.
    """)
    return


@app.cell(hide_code=True)
def predict_write():
    guess_write = L.guess(
        "write50",
        question="The demo below gives the chat model Qwen3-0.6B a prompt of 518 tokens, and lets it write an answer of 50 tokens. On the course's computer, reading the prompt takes 1.4 seconds. How long does writing the 50 tokens take, do you think?",
        options={
            "tenth": "About 0.14 seconds: a tenth of the tokens, so a tenth of the time it took to read",
            "same": "About 1.4 seconds: as long as the reading",
            "right": "About 4.3 seconds: three times the reading, for a tenth of the tokens",
            "much": "About 14 seconds: ten times the reading",
        },
        reveal="**About 4.3 seconds**: 4.30 seconds, three times as long as reading the 518 tokens of the prompt, for 50 tokens. Per token, reading took 2.7 ms and writing 86 ms: 31 times as long. *The idea* below shows why.",
    )
    guess_write
    return (guess_write,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two phases.** A language model answers a prompt in two phases. First it reads the whole prompt: all its tokens go through the model together, in one pass, much like the requests of a batch in [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en). This is the **prefill**. Then it writes the answer one token at a time, as in [Sampling: let the model write](/course/open/lm-sampling?lang=en): each new token goes back into the model to make the next one, so each token takes its own step. This is the **decode** phase.

        **What each phase reads.** The weights sit in the memory far from where the chip computes, as in [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en), and every pass through the model reads all of them. The prefill reads them once for all the tokens of the prompt. The decode phase reads them again for every token it writes, and does only the work of one token with them. So a step of the decode phase can never be shorter than the time to read the weights:
        """),
        L.formula(r"\text{shortest step} = \frac{\text{bytes of the weights}}{\text{bytes per second of the memory}}"),
        mo.md(r"""
        To write the next token, the model also needs what it computed for the earlier tokens. It keeps that from the prefill and from the steps before, so it does not compute the prompt again; how it keeps it comes in a later lesson. For one request, the seconds of an answer are the tokens of the prompt at the speed of reading, plus the tokens of the answer at the speed of writing:
        """),
        L.formula(r"\text{seconds} = \frac{\text{tokens of the prompt}}{\text{tokens read per second}} + \frac{\text{tokens of the answer}}{\text{tokens written per second}}"),
        mo.md(r"""
        The picture shows the demo of this lesson on the course's computer: the prefill reads 518 tokens in one pass, and the decode phase writes 50 tokens in 50 steps.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **prefill** | "PREE-fill" | the first phase of an answer: the model reads all the tokens of the prompt together, in one pass | `model(torch.tensor([prompt_ids]))` |
        | **decode** | "dee-KOHD" | the second phase: the model writes the answer one token at a time, and each step reads all the weights for one new token | `model(torch.tensor([[token]]))` |
        """),
        L.watch_out("A chat model gets the whole conversation as its prompt: the roles, the examples and every earlier message, as in [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en). A long conversation makes a long prompt, and the prefill of each new answer reads all of it."),
        L.watch_out("The decode phase is slow because of reading, not because of FLOPs: a written token needs about as many FLOPs as a read one. So serving many users at once pays off, as in [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en): a step of the decode phase then reads the weights once for all the requests in the batch."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find how long an answer takes, and where the time goes:

    1. Count the tokens of the prompt and the tokens of the answer.
    2. Find the speed of reading and the speed of writing: measure them, as the demo below does.
    3. The prefill takes the tokens of the prompt divided by the speed of reading.
    4. The decode phase takes the tokens of the answer divided by the speed of writing.
    5. For one request, the decode phase can write at most as many tokens per second as the memory reads all the weights in a second: the bytes per second of the memory, divided by the bytes of the weights.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The speeds of the course's computer, rounded from the demo below: reading at 360 tokens per second, writing at 12. For three requests, a short question with a long answer, a summary of a long text and a story: how long the prefill and the decode phase take. `round(x, 1)` rounds `x` to one decimal. Run the cell.
    """)
    return


@app.cell
def example_requests():
    read_rate = 360      # tokens per second for reading the prompt, on the course's computer
    write_rate = 12      # tokens per second for writing the answer

    names = ["question", "summary", "story"]
    prompt_sizes = [30, 2000, 500]
    answer_sizes = [200, 100, 800]

    for i in range(len(names)):
        read = prompt_sizes[i] / read_rate
        write = answer_sizes[i] / write_rate
        print(names[i], "|", prompt_sizes[i], "tokens read in", round(read, 1), "s |",
              answer_sizes[i], "written in", round(write, 1), "s |",
              round(read + write, 1), "s in all")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The question reads its 30 tokens in a tenth of a second, and then writes for 16.7 seconds. The summary reads 20 times as many tokens as it writes, and still spends more time writing than reading: 8.3 seconds against 5.6. On this computer, one written token takes as long as 30 read ones, because 360 / 12 = 30.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_seconds():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The seconds of an answer

        `answer_seconds(prompt_tokens, answer_tokens, read_per_second, write_per_second)` should give back how many seconds an answer takes: the model reads `prompt_tokens` tokens at `read_per_second` tokens per second, and then writes `answer_tokens` tokens at `write_per_second`. Replace the `...`. The check calls `answer_seconds(2000, 100, 360, 12)`, the summary of the worked example, which should give about `13.89`, and tries other requests and speeds.
        """),
        L.task("Make `answer_seconds` give back the seconds of reading and writing together."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seconds():
    box_seconds = L.code_box("seconds", lines=3)
    box_seconds
    return (box_seconds,)


@app.cell(hide_code=True)
def check_seconds(box_seconds):
    result_seconds = L.check("seconds", box_seconds.value)
    result_seconds
    return (result_seconds,)


@app.cell(hide_code=True)
def hints_seconds():
    L.hints(
        "seconds",
        [
            "Steps 3 and 4 of the recipe: the prefill takes `prompt_tokens` divided by `read_per_second` seconds, and the decode phase takes the tokens of the answer divided by the speed of writing. The answer takes the two together.",
            "Reading a prompt of 100 tokens at 50 tokens per second takes 2 seconds, and writing an answer of 30 tokens at 10 per second takes 3: 5 seconds in all.",
            "`    return prompt_tokens / read_per_second + ___`",
        ],
        why="`return prompt_tokens / read_per_second + answer_tokens / write_per_second`. For the summary: 2,000 / 360 = 5.56 seconds of reading, and 100 / 12 = 8.33 seconds of writing: 13.89 seconds in all.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How much of the time goes to writing

        `writing_share(prompts, answers, read_per_second, write_per_second)` should give back the share of the time that goes to writing, for a list of requests: `prompts[i]` is the tokens of the prompt of request `i`, and `answers[i]` the tokens of its answer. The loop `for i in range(len(prompts))` goes over the requests; `reading` adds up the seconds of reading, and `writing` should add up the seconds of writing. Replace the `...`. The check calls `writing_share([500, 2000, 100], [50, 100, 300], 360, 12)`, which should give about `0.84`, and tries other requests.
        """),
        L.task("Make `writing` grow by the seconds of writing answer `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=8)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "Step 4 of the recipe, for each request: the answer of request `i` has `answers[i]` tokens, and the model writes them at the speed of writing. Add those seconds to `writing`, as the line above adds the seconds of reading to `reading`.",
            "Two requests of 100 tokens in and 10 out, at 100 tokens per second for reading and 10 for writing: each reads for 1 second and writes for 1 second, so half of the time goes to writing: 0.5.",
            "`        writing = writing + ___`",
        ],
        why="`writing = writing + answers[i] / write_per_second`. The three requests read for 1.39 + 5.56 + 0.28 = 7.22 seconds and write for 4.17 + 8.33 + 25 = 37.5: 37.5 / 44.72 = 0.84. The prompts have almost 6 times as many tokens as the answers, and still most of the time goes to writing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_most():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The fastest a model can write

        Each step of the decode phase reads all the weights, so one request gets at most as many tokens per second as the memory can read all the weights in a second. `most_tokens_per_second(params, bytes_per_number, bandwidth)` should give back that most: the model has `params` numbers of `bytes_per_number` bytes each, and the memory reads `bandwidth` bytes per second. Replace the `...`. The check calls `most_tokens_per_second(596049920, 2, 3.35e12)`: Qwen3-0.6B in 2 bytes per number on an H100, whose memory reads 3.35 TB per second; `3.35e12` is 3.35 × 10<sup>12</sup>. That should give about `2810.17`, and the check tries other models and memories.
        """),
        L.task("Make `most_tokens_per_second` give back the most tokens per second for one request."),
    ])
    return


@app.cell(hide_code=True)
def exercise_most():
    box_most = L.code_box("most", lines=4)
    box_most
    return (box_most,)


@app.cell(hide_code=True)
def check_most(box_most):
    result_most = L.check("most", box_most.value)
    result_most
    return (result_most,)


@app.cell(hide_code=True)
def hints_most():
    L.hints(
        "most",
        [
            "Step 5 of the recipe: the weights are `params` numbers of `bytes_per_number` bytes each, and the memory reads `bandwidth` bytes per second. How many times a second can it read all the weights?",
            "A model of 1,000 numbers of 2 bytes each takes 2,000 bytes. A memory of 10,000 bytes per second reads them 5 times a second: at most 5 tokens per second.",
            "`    return bandwidth / (___)`",
        ],
        why="`return bandwidth / (params * bytes_per_number)`. Qwen3-0.6B in 2 bytes per number takes 1.19 GB, and an H100 reads 3,350 GB per second: at most 2,810 tokens per second for one request.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Reading and writing on your computer

    The demo runs the chat model Qwen3-0.6B on your computer. Its prompt is the opening scene of a play by Shakespeare, with the question of what happens in the scene. The demo times the prefill of the prompt and 50 steps of the decode phase, each taking the most likely token, and shows what the model wrote. The model needs about 2.4 GB of memory, in 4 bytes per number. Press the button; loading and measuring take about ten seconds.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label="Download Qwen3-0.6B (1.5 GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    C.download_or_stop(get_button, {
        "ask": "*The chat model Qwen3-0.6B is not on your computer yet. The button downloads it once from Hugging Face, `Qwen/Qwen3-0.6B` at a fixed version, 1.5 GB, under the Apache-2.0 license, with the tokenizer of Qwen3-0.6B-Base.*",
        "busy": "**Downloading** {done} of {total} MB …",
        "no_net": "*The download did not work: Hugging Face could not be reached, or the connection broke off. Check your connection, and click again.*",
        "not_pinned": "*The download did not work: the file that came in is not the course's pinned file, so the course threw it away. Click again; if it happens again, report it on GitHub.*",
        "no_room": "*The download did not work: your disk has no room for 1.5 GB. Make room, and click again.*",
        "failed": "*The download did not work ({why}). Click again.*",
    })
    mo.md("*Qwen3-0.6B is downloaded.*")
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Measure on my computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not C.downloaded():
        _out = mo.md("*Download Qwen3-0.6B first, with the button above.*")
    elif not measure_button.value:
        _out = mo.md("*Press the button to measure on your computer.*")
    else:
        mo.output.replace(mo.md("*Qwen3-0.6B is loading, and the demo measures …*"))
        _m = C.demo_or_problem()
        if _m == "memory":
            _out = mo.md(C.DEMO_TEXT[L.lang]["memory"])
        else:
            _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang)),
                              mo.Html(C.demo_answer(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    On the course's computer, the prefill read the 518 tokens of the prompt in 1.42 seconds, about 365 tokens per second, and the decode phase wrote 50 tokens in 4.30 seconds, about 12 tokens per second: per token, writing took 31 times as long as reading. The weights of Qwen3-0.6B take 2.38 GB in 4 bytes per number, and PyTorch reads the memory of that computer at about 44 GB per second with four cores (a sum over 1 GB). So reading the weights alone takes at least 54 ms, and a step of the decode phase took 86. In the prefill, all the work for one token took 2.7 ms, FLOPs included: most of a step of the decode phase is reading. The numbers move from run to run: across five runs, reading took 1.40 to 1.55 seconds and writing 4.21 to 4.85.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_prices():
    mo.md(r"""
    ### Exercise 4. Why a written token costs more

    Anthropic asks 5 times as much for a token its models write as for a token they read, for all its models; OpenAI asks 5 or 6 times as much, depending on the model (their price pages, November 2026).
    """)
    return


@app.cell(hide_code=True)
def choice_prices_cell():
    choice_prices = L.choice(
        "prices",
        question="Why does a written token cost a provider more than a read one?",
        options={
            "longer": "Written tokens are longer than the tokens of a prompt",
            "right": "Each written token takes its own step that reads all the weights, while the tokens of a prompt share one pass",
            "flops": "A written token needs far more FLOPs than a read one, because the model computes extra layers for every token it writes",
            "kept": "The answer is kept on the provider's disks, and the prompt is not",
        },
        correct="right",
        why={
            "right": "The prefill reads the weights once for a whole prompt, and the decode phase reads them again for every token it writes. Providers serve many users at once, as in [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en): a step then reads the weights once for a whole batch. That makes the gap smaller than the 31 times of the demo, but a written token still takes more GPU time than a read one.",
            "longer": "A token is a token, whether the model reads it or writes it. What does the model do for each token it writes?",
            "flops": "A written token goes through the same layers as a read one, with about the same FLOPs. What does each step of the decode phase read?",
            "kept": "Providers do not price tokens by what they store. How many times are the weights read for a prompt, and how many times for an answer?",
        },
    )
    choice_prices
    return (choice_prices,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en) said that each step of an answer reads all the weights. This lesson split an answer into the prefill, which reads them once for the whole prompt, and the decode phase, which reads them for every token, as the bytes and the bandwidth of [Close and fast, far and slow: the memory hierarchy](/course/open/sys-memory-hierarchy?lang=en) predict. The decode phase is the loop of [Sampling: let the model write](/course/open/lm-sampling?lang=en), and the prompt the prefill reads is the one of [Asking well: roles, examples and steps](/course/open/start-prompt-basics?lang=en). The next lesson is *TTFT, TPOT, throughput and goodput*: how long a user waits for the first token and between tokens, and how a provider counts the tokens and requests of a busy server.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_prices, result_most, result_seconds, result_share):
    L.wrap_up(result_seconds, result_share, result_most, choice_prices)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
