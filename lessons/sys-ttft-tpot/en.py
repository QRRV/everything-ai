# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-ttft-tpot. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-ttft-tpot", "en")
    C = L.checks   # the demo with the chat model, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en) and [Watching a running model: metrics, logs and alerts](/course/open/sys-monitoring?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_prefill():
    quick_prefill = L.choice(
        "quick-prefill",
        question="On the course's computer, Qwen3-0.6B reads a prompt at about 360 tokens per second. How long does the prefill of a prompt of 1,800 tokens take?",
        options={
            "tenth": "0.2 seconds",
            "right": "About 5 seconds",
            "write": "150 seconds, at the 12 tokens per second of writing",
            "fifty": "About 50 seconds",
        },
        correct="right",
        why={
            "right": "1,800 / 360 = 5 seconds. That is how long a user waits before the first token can come; this lesson gives that wait a name.",
            "tenth": "0.2 is 360 divided by 1,800, the wrong way around. Which goes on top: the tokens, or the tokens per second? See [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en).",
            "write": "12 tokens per second is the speed of writing the answer. At which speed does the prefill read the prompt? See [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en).",
            "fifty": "50 seconds is ten times too long. How many times does 360 go into 1,800? See [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en).",
        },
    )
    quick_prefill
    return (quick_prefill,)


@app.cell(hide_code=True)
def quick_check_p99():
    quick_p99 = L.choice(
        "quick-p99",
        question="In one minute, a service answered 1,000 requests. The 995 fastest took at most 200 ms each, and the 5 slowest took 2 to 9 seconds. What can you say about the p99 of that minute?",
        options={
            "slowest": "9 seconds: the time of the slowest request",
            "right": "At most 200 ms, as 99 in 100 requests took that long or less",
            "count": "990: that many requests were fast enough",
            "tail": "The 5 slow requests together, from 2 to 9 seconds: the tail latency of the minute",
        },
        correct="right",
        why={
            "right": "Sorted from fast to slow, the first 990 requests are all fast ones: 99 in 100 requests took 200 ms or less, so the p99 is at most 200 ms. This lesson puts limits on the time to the first token and between tokens, and watches those times in the same way.",
            "slowest": "The slowest request is the maximum. Below which time do 99 in 100 requests lie? See [Watching a running model: metrics, logs and alerts](/course/open/sys-monitoring?lang=en).",
            "count": "The p99 is a time, not a number of requests. Below which time do 99 in 100 requests lie? See [Watching a running model: metrics, logs and alerts](/course/open/sys-monitoring?lang=en).",
            "tail": "The tail latency is the latency of the requests above the p99, and the p99 itself is one time. Below which time do 99 in 100 requests lie? See [Watching a running model: metrics, logs and alerts](/course/open/sys-monitoring?lang=en).",
        },
    )
    quick_p99
    return (quick_p99,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Ask a chat model a question, and two times decide how fast the answer feels: how long until the first words appear, and the pace at which the rest follows. A provider looks at it from the other side. One server answers many users, and the more tokens it writes per second for all of them together, the less each answer costs. The two sides pull against each other: a server that takes on more users at once writes more tokens per second, but each user may wait longer. This lesson gives both sides their numbers: you measure what a user feels, and count what a provider gets out of a server.

    **An everyday example.** A guest in a restaurant feels two times: how long until the first dish arrives, and how long between the dishes. The kitchen counts how many dishes it sends out in an evening. On a busy evening, the kitchen can send out more dishes than ever while every guest waits too long. So a good restaurant counts something else as well: how many guests got their dishes within the time it promised.
    """)
    return


@app.cell(hide_code=True)
def predict_tenth():
    guess_tenth = L.guess(
        "tenth",
        question="The course's computer serves Qwen3-0.6B to users, one request at a time. On its own, a request gets its first token after 1 second, and is done after 6 seconds. A new request arrives every 5 seconds. How long does the tenth request wait for its first token, do you think?",
        options={
            "one": "About 1 second: as long as when it is on its own",
            "six": "About 6 seconds: it waits for the request before it",
            "right": "About 10 seconds: every request waits 1 second longer than the one before",
            "fifty": "About 55 seconds: it waits until all nine requests before it are done, one after the other",
        },
        reveal="**About 10 seconds**: the server needs 6 seconds for each request, and a new one comes every 5, so each request finds the server busy 1 second longer than the one before. The tenth waits 9 seconds before the server starts on it, and then 1 second more for its first token. You compute this in Exercise 2.",
    )
    guess_tenth
    return (guess_tenth,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What a user feels.** A chat service shows the answer while the model writes it, token by token: it streams the answer. Two times decide how fast that feels. The **time to first token** (**TTFT**) is the time from sending the prompt until the first token arrives. Most of it is the prefill of [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en), plus any time the request waits before the server starts on it. The **time per output token** (**TPOT**) is the time between two tokens after the first: about one step of the decode phase. The gaps between tokens are never all the same, so the TPOT is their average: the time from the first token to the last, divided by the gaps between them. *n* tokens have *n* − 1 gaps:
        """),
        L.formula(r"\text{TPOT} = \frac{\text{time of the last token} - \text{time of the first token}}{n - 1}"),
        mo.md(r"""
        A whole answer of *n* tokens then takes TTFT + (*n* − 1) × TPOT. The picture shows two answers of 40 tokens, streamed on the course's computer: one after a short prompt, and one after the long prompt of [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What a provider counts.** A server answers many users. Its throughput, as in *How fast is your model? FLOPs, FLOP/s and tokens per second*, is the tokens it writes per second, over all requests together. But a token that comes too late is of little use to the user who waits for it. So a provider promises limits, such as a first token within 3 seconds and at most 0.1 seconds between two tokens. The **goodput** counts only the requests that stay within both limits:
        """),
        L.formula(r"\text{goodput} = \frac{\text{requests within both limits}}{\text{seconds}}"),
        mo.md(r"""
        **A queue.** A server that answers one request at a time starts on a request when it arrives, or when the server is free again, whichever comes later. When requests come faster than the server finishes them, each waits longer than the one before, and the wait counts in its TTFT, as in the guess above. The throughput then stays as high as it gets, and the goodput falls: the server writes as many tokens as before, and the users wait too long.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **time to first token**, **TTFT** | "tee-tee-eff-tee" | the time from sending the prompt until the first token of the answer arrives | `times[0]` |
        | **time per output token**, **TPOT** | "tee-pot" | the average time between two tokens of the answer, after the first | the average of `times[k] - times[k - 1]` |
        | **goodput** | "GOOD-put" | the requests per second that stay within the times a server promised, such as a TTFT and a TPOT | `good / seconds` |
        """),
        L.watch_out("TTFT and TPOT are measured where the user is. On a real service, the time over the network counts too, and so does any wait in a queue. The demo below measures on your own computer, with no network and no queue."),
        L.watch_out("Streaming does not make an answer faster. A service that shows the answer only once it is complete makes the user wait TTFT + (*n* − 1) × TPOT before a single word appears; with streaming, the user starts reading after the TTFT."),
        L.watch_out("A server that writes for many requests at once, as in *Quick or cheap: the latency and the cost of an answer*, writes more tokens per second, but each step takes longer with more requests in the batch: then the TPOT grows with the load as well, not only the TTFT."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure what a user feels, and count what a server gets done:

    1. Note the moment you send the prompt, and how many seconds later each token arrives.
    2. The TTFT is the time of the first token.
    3. The TPOT is the time from the first token to the last, divided by the gaps between the tokens: one fewer than the tokens.
    4. For a server that answers one request at a time: a request starts when it arrives or when the server is free, whichever is later; its TTFT is that wait plus the TTFT it has on its own.
    5. The throughput is all the tokens written, divided by the seconds. The goodput is the requests within both limits, divided by the seconds.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The first six tokens of the short prompt on the course's computer, and the gaps between them; then the throughput of the server of the guess: 10 answers of 61 tokens, done in 96, 69 or 60 seconds, for a request every 10, 7 or 5 seconds. `round(x * 1000)` gives `x` seconds in whole milliseconds. Run the cell.
    """)
    return


@app.cell
def example_stream():
    times = [0.226, 0.305, 0.386, 0.465, 0.553, 0.708]   # seconds after sending the prompt
    print("TTFT:", times[0], "s")
    for k in range(1, len(times)):
        gap = times[k] - times[k - 1]
        print("token", k, "came", round(gap * 1000), "ms after token", k - 1)

    tokens = [61, 61, 61, 61, 61, 61, 61, 61, 61, 61]   # the tokens of each answer
    for seconds in [96, 69, 60]:
        print("10 answers in", seconds, "s:", round(sum(tokens) / seconds, 1), "tokens per second")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The gaps are 79, 81, 79, 88 and 155 ms: the last one is a hiccup, as now and then a step takes longer. One gap says little, so the TPOT is the average over all gaps. The throughput grows as the requests come faster: the same 610 tokens in less time. With a request every 5 seconds, the server never rests, and 10.2 tokens per second is the most it can write. The guess showed what that costs the users.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_tpot():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The time per output token

        `tpot(times)` gets `times`, a list of the seconds from sending the prompt until each token of a streamed answer arrived: `times[0]` is the first token, and `times[-1]` the last. It should give back the TPOT: the average time between two tokens after the first. Replace the `...`. The check calls `tpot([1.47, 1.56, 1.64, 1.72, 1.8])`, the first five tokens of the long prompt on the course's computer, which should give about `0.0825`, and tries other streams.
        """),
        L.task("Make `tpot` give back the average time between two tokens after the first."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tpot():
    box_tpot = L.code_box("tpot", lines=4)
    box_tpot
    return (box_tpot,)


@app.cell(hide_code=True)
def check_tpot(box_tpot):
    result_tpot = L.check("tpot", box_tpot.value)
    result_tpot
    return (result_tpot,)


@app.cell(hide_code=True)
def hints_tpot():
    L.hints(
        "tpot",
        [
            "Step 3 of the recipe: the tokens after the first come in the time from `times[0]` to `times[-1]`. How many gaps lie between the tokens of `times`?",
            "Tokens at 2, 2.5, 3 and 3.5 seconds: from the first to the last is 1.5 seconds, spread over 3 gaps: a TPOT of 0.5 seconds.",
            "`    return (times[-1] - times[0]) / (___)`",
        ],
        why="`return (times[-1] - times[0]) / (len(times) - 1)`. For the five tokens: 1.8 − 1.47 = 0.33 seconds over 4 gaps, 82.5 ms. Over all 40 tokens of that answer, the TPOT was 93 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_queue():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Waiting in a queue

        `first_token_seconds(arrivals, ttft_alone, request_seconds)` should give back the TTFT of every request to a server that answers one request at a time. `arrivals[i]` is the moment request `i` arrives, in seconds; on its own, a request gets its first token after `ttft_alone` seconds and is done after `request_seconds`. `free` is the moment the server is free again, at first `0`. The loop `for i in range(len(arrivals))` goes over the requests: `start` should be the moment the server starts on request `i`; then `ttfts.append(start - arrivals[i] + ttft_alone)` adds its TTFT to the list `ttfts`, and `free = start + request_seconds` notes when the server is done with it. Replace the `...`. The check calls `first_token_seconds([0, 5, 10, 15, 20, 25, 30, 35, 40, 45], 1, 6)`, the server of the guess, which should give `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, and tries other requests.
        """),
        L.task("Make `start` the moment the server starts on request `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_queue():
    box_queue = L.code_box("queue", lines=9)
    box_queue
    return (box_queue,)


@app.cell(hide_code=True)
def check_queue(box_queue):
    result_queue = L.check("queue", box_queue.value)
    result_queue
    return (result_queue,)


@app.cell(hide_code=True)
def hints_queue():
    L.hints(
        "queue",
        [
            "Step 4 of the recipe: `start` is the moment request `i` arrives, or the moment the server is `free`, whichever comes later. `max` gives the largest of the numbers you give it.",
            "A request that arrives at 12 seconds, while the server is busy until 14, starts at 14. A request that arrives at 20, when the server has been free since 14, starts at 20.",
            "`        start = max(___)`",
        ],
        why="`start = max(arrivals[i], free)`. With a request every 5 seconds and 6 seconds of work for each, request `i` starts at 6 × `i` seconds and arrives at 5 × `i`: it waits `i` seconds, and gets its first token 1 second after it starts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_goodput():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Goodput

        `goodput(ttfts, tpots, ttft_limit, tpot_limit, seconds)` gets the log of a server: `ttfts[i]` and `tpots[i]` are the TTFT and the TPOT of request `i`, in seconds. It should give back the goodput: the requests with a TTFT of at most `ttft_limit` and a TPOT of at most `tpot_limit`, divided by `seconds`, the length of the log. The loop `for i in range(len(ttfts))` goes over the requests, and `good = good + 1` counts a good one. Replace the `...` in the `if` with the condition for a good request. The check calls `goodput([0.8, 3.0, 1.2, 4.5, 0.9, 2.4, 6.2, 1.9], [0.06, 0.07, 0.1, 0.05, 0.14, 0.09, 0.13, 0.12], 3, 0.1, 20)`: eight requests in 20 seconds to a server that writes for many requests at once, with the limits of *The idea*. That should give `0.2`, and the check tries other logs.
        """),
        L.task("Make the `if` let through only the requests that stay within both limits."),
    ])
    return


@app.cell(hide_code=True)
def exercise_goodput():
    box_goodput = L.code_box("goodput", lines=7)
    box_goodput
    return (box_goodput,)


@app.cell(hide_code=True)
def check_goodput(box_goodput):
    result_goodput = L.check("goodput", box_goodput.value)
    result_goodput
    return (result_goodput,)


@app.cell(hide_code=True)
def hints_goodput():
    L.hints(
        "goodput",
        [
            "Step 5 of the recipe: request `i` is good when `ttfts[i]` is at most `ttft_limit`, and its TPOT at most the limit for the TPOT. Python joins two conditions with `and`, and `<=` means at most.",
            "With a limit of 2 seconds on the TTFT and 0.1 on the TPOT, a request with a TTFT of 1.5 seconds and a TPOT of 0.12 is not good: its first token came in time, and the rest came too slowly.",
            "`        if ttfts[i] <= ttft_limit and ___:`",
        ],
        why="`if ttfts[i] <= ttft_limit and tpots[i] <= tpot_limit:`. Of the eight requests, 4 stay within both limits: the second at exactly 3 seconds, the third at exactly 0.1 seconds. 4 / 20 = 0.2 requests per second; counting only the TTFT would give 0.3.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### First tokens on your computer

    The demo streams two answers of 40 tokens from the chat model Qwen3-0.6B on your computer: one to a short question of 25 tokens, and one to the long prompt of [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en), the opening scene of a play by Shakespeare in 518 tokens. It notes when each token arrives, draws each token as it comes, and shows what the model writes. The model needs about 2.4 GB of memory. Press the button; loading and measuring take about fifteen seconds.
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
        mo.output.replace(mo.md("*Qwen3-0.6B is loading …*"))
        _m = C.demo_or_problem(lambda _html: mo.output.replace(mo.Html(_html)), L.lang)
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
    On the course's computer, the first token came 0.23 seconds after the short prompt, and 1.47 seconds after the long one: 6.5 times as long, for the prefill of 518 tokens instead of 25. The TPOT moved far less: 79 ms after the short prompt, 93 ms after the long one. Every step reads all the weights, whatever the prompt; it also reads what the model kept for the tokens before it, and after a long prompt that is more. So a long prompt mostly makes the user wait longer for the first token. The numbers move from run to run: across five runs, the TTFT of the long prompt went from 1.41 to 1.52 seconds.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_matters():
    mo.md(r"""
    ### Exercise 4. Which number matters

    A shop sends the descriptions of its 10,000 products to a language model one night, for a short summary of each. Nobody reads the summaries before morning.
    """)
    return


@app.cell(hide_code=True)
def choice_matters_cell():
    choice_matters = L.choice(
        "matters",
        question="Which number matters most for this job?",
        options={
            "ttft": "The TTFT: how soon the first token of each summary comes",
            "tpot": "The TPOT: how fast each summary is written after its first token",
            "right": "The throughput: the tokens per second over all requests together",
            "goodput": "The goodput: the requests per second within the limits promised to a user who waits for an answer",
        },
        correct="right",
        why={
            "right": "Only the total counts here: all 10,000 summaries written by morning. A server can then put many requests in each batch and let each one wait, as long as it writes many tokens per second over all of them. In a chat, the TTFT, the TPOT and the goodput matter instead.",
            "ttft": "Nobody waits for the first token of a summary at night. What decides whether all 10,000 summaries are done by morning?",
            "tpot": "The pace of one answer matters to someone who reads along, and nobody reads along here. What decides how many summaries are done in one night?",
            "goodput": "Goodput counts the requests within limits promised to a user who waits. Who waits for these summaries?",
        },
    )
    choice_matters
    return (choice_matters,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Reading and writing: prefill and decode](/course/open/sys-prefill-decode?lang=en) split an answer into the prefill and the decode phase: the TTFT is mostly the first, and the TPOT one step of the second. [Watching a running model: metrics, logs and alerts](/course/open/sys-monitoring?lang=en) watched the latency of a service with its p99 and an alert rule; a provider watches the TTFT and the TPOT the same way, against the limits it promised. The throughput is the one of *How fast is your model? FLOPs, FLOP/s and tokens per second*, and the goodput counts only the requests within the limits. The next lesson is *Serving engines: vLLM, SGLang, TensorRT-LLM and llama.cpp*: how a server lets a new request in as soon as another one is done, and what that does to the throughput and the waiting.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_matters, result_goodput, result_queue, result_tpot):
    L.wrap_up(result_tpot, result_queue, result_goodput, choice_matters)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
