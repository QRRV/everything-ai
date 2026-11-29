# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-edge-iot. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-edge-iot", "en")
    C = L.checks   # the made-up sensor and places, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en) and [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pattern():
    quick_pattern = L.choice(
        "quick-pattern",
        question="A bike-share company works out every night how many bikes each station will need the next day, and stores the numbers. Which way of putting a model to use is this?",
        options={
            "online": "Online inference: a prediction the moment a request comes in",
            "right": "Batch inference: predictions made in advance, and stored",
            "stream": "Streaming inference: a prediction after every rental, from a count in a window of time",
            "device": "On the device: the model runs on the phone of each user",
        },
        correct="right",
        why={
            "right": "The predictions are made in advance for every station, once a night, and stored until someone needs them. In this lesson, the device comes back as one of three places a model can run.",
            "online": "Online inference waits for a request and answers it at once. When are these numbers made? See [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en).",
            "stream": "Streaming inference makes a prediction after every event, without waiting for the night. When are these numbers made? See [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en).",
            "device": "Here the model runs on the company's own computers, not on the users' phones. When does it make its predictions? See [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en).",
        },
    )
    quick_pattern
    return (quick_pattern,)


@app.cell(hide_code=True)
def quick_check_batch():
    quick_batch = L.choice(
        "quick-batch",
        question="A GPU serves one user at a time. Instead, it serves 16 users at once in a batch. What happens to the cost per token, and to each answer?",
        options={
            "right": "The cost per token falls, and each answer comes a little slower",
            "both": "Both get better: cheaper tokens and quicker answers",
            "rises": "The cost per token rises, as the GPU does 16 times the work",
            "same": "Nothing changes: one user already kept the GPU busy, so a batch only adds a queue",
        },
        correct="right",
        why={
            "right": "One step reads the weights once and gives every user in the batch a token, so 16 users share the GPU hour; each step takes a little longer. At the edge, in this lesson, an answer costs nothing per call, but memory and energy are scarce.",
            "both": "A batch makes each step a little longer. What happens to the wait of each answer? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
            "rises": "The GPU reads its weights once for the whole batch. How many tokens does one step give then? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
            "same": "One user leaves the GPU mostly idle. What does a batch do with that idle time? See [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en).",
        },
    )
    quick_batch
    return (quick_batch,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A water company has 40 pumps in pumping stations far from town. A sensor on each pump measures its vibrations 1,000 times a second: a worn bearing shows up in them days before the pump breaks. Where should the model that spots it run? Sending every measurement to the cloud costs a lot of data over a mobile connection, and a sensor on a battery spends most of its energy on its radio. Running the model on the sensor itself sends only the answer, but the sensor has very little memory. This lesson weighs the three places a model can run, and works out when sending the measurements costs more than sending only the answer.

    **An everyday example.** A smart speaker listens all day for its wake word, the name it answers to. That small model runs on the speaker itself: only after the wake word does the speaker send what follows to the cloud, where a big model works out the question. The rest of the day's sound stays in the room, and the speaker sends a few seconds a day instead of 24 hours.
    """)
    return


@app.cell(hide_code=True)
def predict_battery():
    guess_battery = L.guess(
        "battery",
        question="A sensor on a battery measures a pump 1,000 times a second. It can send every measurement, or run a small model and send only its answer, 1 byte a second. How much longer does the battery last with the model, do you think?",
        options={
            "same": "About as long: sending uses little energy next to measuring",
            "twice": "About twice as long",
            "ten": "About 10 times as long",
            "right": "About 75 times as long",
        },
        reveal="**About 75 times as long**: sending all 172.8 MB of a day costs the radio of the made-up sensor 1,728 J a day, and its battery of 20,000 J lasts 11.4 days. The model costs 2 J a day, and its answers 0.86 J: the battery lasts 874.7 days, about 2.4 years. You work out both numbers in exercises 1 and 2.",
    )
    guess_battery
    return (guess_battery,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three places.** The **internet of things** is the name for everyday objects with sensors and a network connection: meters, thermostats, machines, cameras above a production line. Their data can be handled in three places. On the device itself. On an **edge gateway**: a small computer near the devices, such as a box in the pumping station that the sensors send to over a short radio link. Or in the cloud: big computers far away, rented over the internet. Handling the data close to where it is made, on the device or on the gateway, is **edge computing**. A model on the user's own phone or laptop, the last pattern of [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en), is edge computing as well, and is called on-device AI.

        The picture shows the made-up sensor of this lesson, on the pump. With the model in the cloud, every measurement travels to the gateway and on to the cloud; with the model on the sensor, only its answers do.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Data.** A sensor makes as many bytes a second as its measurements a second times the bytes of each, and a day has 86,400 seconds. A megabyte (MB) is 1,000,000 bytes:
        """),
        L.formula(r"\text{MB a day} = \frac{\text{measurements a second} \times \text{bytes each} \times 86{,}400}{1{,}000{,}000}"),
        mo.md(r"""
        The pump's sensor: 1,000 × 2 × 86,400 bytes, 172.8 MB a day. Its model's answer, 1 byte a second, is 0.0864 MB a day.

        **Energy.** Energy is counted in joules (J). The battery of the made-up sensor holds 20,000 J, roughly as much as two rechargeable AA batteries. Its radio needs 10 J for every MB it sends; measuring and staying awake take 20 J a day, and running the pump's model takes 2 J a day. The battery lasts:
        """),
        L.formula(r"\text{battery days} = \frac{\text{joules in the battery}}{\text{joules a day}}"),
        mo.md(r"""
        **Where to run.** A model can only run where it fits in memory, and it is only useful where its answer comes in time: the round trip to the place and back, plus the compute. The closest place where both hold is the one to choose, as the data then travels the least:

        | Place | Memory for a model | Round trip | Compute for each MB of model | What leaves the building |
        |---|---|---|---|---|
        | sensor | 0.25 MB | none | 100 ms | only the answers |
        | edge gateway | 4,000 MB | 5 ms | 1 ms | only the answers |
        | cloud | 80,000 MB | 80 ms | 0.05 ms | every measurement |

        A model of 20 MB is too big for the sensor; on the gateway it answers in 5 + 20 × 1 = 25 ms, in the cloud in 80 + 20 × 0.05 = 81 ms.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **edge computing** | "EDJ com-PYOO-ting" | handling data close to where it is made, on the device itself or on a gateway nearby, instead of sending all of it to the cloud | `"sensor"`, `"gateway"` |
        | **internet of things** | "IN-ter-net of THINGS" | everyday objects with sensors and a network connection, such as meters, thermostats and machines | `raw_megabytes(1000, 2)` |
        | **edge gateway** | "EDJ GATE-way" | a small computer near the devices that collects their data, and can run a model on it before anything goes to the cloud | `"gateway"` |
        """),
        L.watch_out("The sensor, its battery and the three places are made up, with numbers of a realistic size. A real radio, battery and network differ per device: look up the numbers of your own devices before you choose."),
        L.watch_out("A model on a device is hard to update: a new version has to reach every device, and a device without a network keeps the old one. In the cloud, one update reaches every user at once."),
        L.watch_out("When only the answers are sent, the measurements are gone: whoever wants to train a better model later has no data. Many systems keep a little, such as one minute an hour, or the moments the model was unsure."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose where a model runs, and to see what it costs:

    1. Work out how much data the sensor makes a day: its measurements a second, times the bytes of each, times 86,400 seconds, in MB.
    2. Work out how long the battery lasts when the sensor sends everything: the joules in the battery, divided by the joules of a day, the radio's and the rest.
    3. Do the same when the sensor sends only the model's answers, with the energy of the model added to the rest.
    4. For each place, from the device to the cloud: does the model fit in its memory, and does the answer come in time, the round trip plus the compute?
    5. Take the closest place where both hold; if there is none, make the model smaller or allow more time. Weigh what leaves the building as well.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A thermometer measures once a second, 2 bytes each, and sends every measurement. How much does it make in a day, and how long does the battery of the made-up sensor last? And do models of 0.1 MB and 20 MB fit in the sensor's 0.25 MB? `round(x, 1)` rounds a number to 1 decimal. Run the cell.
    """)
    return


@app.cell
def example_thermometer():
    seconds_per_day = 24 * 60 * 60                  # 86,400 seconds in a day
    megabytes = 1 * 2 * seconds_per_day / 1000000   # 1 measurement a second, 2 bytes each
    print("thermometer:", megabytes, "MB a day")
    print("battery days, sending everything:", round(20000 / (megabytes * 10 + 20), 1))
    for model_mb in [0.1, 20]:
        print(model_mb, "MB fits on the sensor:", model_mb <= 0.25)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The thermometer makes only 0.1728 MB a day: sending all of it costs the radio 1.7 J a day, and the battery lasts 920.5 days, longer than the 874.7 days of the pump's sensor that runs its model. For a sensor that measures so little, a model saves nothing. A model of 0.1 MB fits in the 0.25 MB of the sensor; one of 20 MB does not, and has to run on the gateway or in the cloud.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_raw():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Megabytes a day

        `raw_megabytes(samples_per_second, bytes_per_sample)` gets how many measurements a sensor makes a second, and how many bytes each takes. It should give back how many MB the sensor makes in a day. `bytes_per_second = samples_per_second * bytes_per_sample` is the bytes of one second, and `seconds_per_day` the seconds of a day, `24 * 60 * 60`. Replace the `...` so that the function gives back the MB of a day; a MB is 1,000,000 bytes. The check calls `raw_megabytes(1000, 2)`, the pump's sensor, which should give `172.8`, and tries other sensors.
        """),
        L.task("Give back the MB the sensor makes in a day."),
    ])
    return


@app.cell(hide_code=True)
def exercise_raw():
    box_raw = L.code_box("raw", lines=5)
    box_raw
    return (box_raw,)


@app.cell(hide_code=True)
def check_raw(box_raw):
    result_raw = L.check("raw", box_raw.value)
    result_raw
    return (result_raw,)


@app.cell(hide_code=True)
def hints_raw():
    L.hints(
        "raw",
        [
            "Step 1 of the recipe: the bytes of a day are the bytes of one second times the seconds of a day. `bytes_per_second` and `seconds_per_day` are ready; dividing by 1000000 turns bytes into MB.",
            "A sensor that makes 50 bytes a second makes 50 × 86,400 = 4,320,000 bytes a day: 4.32 MB.",
            "`    return ___ / 1000000`",
        ],
        why="`return bytes_per_second * seconds_per_day / 1000000`. The pump's sensor makes 2,000 bytes a second, 172,800,000 bytes a day: 172.8 MB.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_battery():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Battery days

        `battery_days(battery_j, mb_per_day, j_per_mb, other_j_per_day)` gets the joules in the battery, the MB the sensor sends a day, the joules its radio needs for one MB, and the joules of everything else in a day. It should give back how many days the battery lasts. `radio_j = mb_per_day * j_per_mb` is the joules of the radio in a day. Replace the `...` so that the function divides the battery by all the joules of a day. The check calls `battery_days(20000, 172.8, 10, 20)`, the pump's sensor that sends everything, which should give `11.4416476`, and tries the sensor that sends only its answers.
        """),
        L.task("Divide the battery by all the joules of a day."),
    ])
    return


@app.cell(hide_code=True)
def exercise_battery():
    box_battery = L.code_box("battery", lines=4)
    box_battery
    return (box_battery,)


@app.cell(hide_code=True)
def check_battery(box_battery):
    result_battery = L.check("battery", box_battery.value)
    result_battery
    return (result_battery,)


@app.cell(hide_code=True)
def hints_battery():
    L.hints(
        "battery",
        [
            "Step 2 of the recipe: a day costs the joules of the radio, `radio_j`, plus the joules of everything else, `other_j_per_day`. The battery, `battery_j`, lasts as many days as that sum fits into it. Python divides before it adds, so the sum needs parentheses.",
            "A battery of 1,000 J, with 5 J a day for the radio and 5 J for the rest: 10 J a day, so 100 days.",
            "`    return battery_j / ___`",
        ],
        why="`return battery_j / (radio_j + other_j_per_day)`. Sending everything costs 172.8 × 10 = 1,728 J a day, plus 20: the 20,000 J last 11.4 days. Sending only the answers costs 0.864 J a day, plus 22 with the model: 874.7 days.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The closest place

        `closest_place(model_mb, deadline_ms, names, memory_mb, answer_ms)` gets the size of a model in MB, how many ms its answer may take, and three lists, from the closest place to the farthest: the names of the places, the memory of each in MB, and the ms an answer takes there, the round trip plus the compute. It should give back the name of the closest place where the model fits and the answer comes in time, or `"nowhere"`. The loop `for k in range(len(names))` goes from the closest place to the farthest, and `return names[k]` stops at the first place that will do. Replace the `...` with the test of place `k`. The check calls `closest_place(40, 5000, ["sensor", "gateway", "cloud"], [0.25, 4000, 80000], [4000, 45, 82])`, which should give `"gateway"`, and tries other models and places.
        """),
        L.task("Make the test true where the model fits and the answer comes in time."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=6)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "Steps 4 and 5 of the recipe: place `k` will do when the model fits in its memory, `model_mb <= memory_mb[k]`, and its answer, `answer_ms[k]`, takes at most `deadline_ms`. Both must hold, and `and` is true only when both are.",
            "A model of 20 MB that must answer within 50 ms: the sensor has 0.25 MB, too little; the gateway has 4,000 MB and answers in 25 ms, so the gateway will do, and the cloud is not needed.",
            "`        if model_mb <= memory_mb[k] and ___:`",
        ],
        why="`if model_mb <= memory_mb[k] and answer_ms[k] <= deadline_ms:`. The model of 40 MB does not fit in the 0.25 MB of the sensor; the gateway has room, and answers in 45 ms, well within 5,000 ms.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Where the model runs

    The demo puts a sensor like the pump's, with 2 bytes for each measurement, in a building with an edge gateway, and the cloud outside. For each place it shows whether the model fits, how long an answer takes, how many days the sensor's battery lasts, how many MB a day go to the internet, and whether the measurements leave the building. The frame marks the closest place where the model fits and answers in time, as in exercise 3. When the model runs on the gateway or in the cloud, the sensor sends every measurement over its radio. A dash means that the model does not fit there.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_rate = mo.ui.slider(steps=[1, 10, 100, 1000, 16000], value=1000, label="Measurements per second", show_value=True)
    demo_model = mo.ui.slider(steps=[0.1, 0.2, 1, 20, 500, 16000], value=0.1, label="Model in MB", show_value=True)
    demo_deadline = mo.ui.slider(steps=[10, 50, 200, 1000, 5000], value=1000, label="Answer within ms", show_value=True)
    mo.vstack([
        demo_rate,
        demo_model,
        demo_deadline,
        L.task("Start with the pump: 1,000 measurements a second, a model of 0.1 MB, and an answer within 1,000 ms. Then make the model 20 MB: where does it run now, and what happens to the battery? Ask for an answer within 10 ms. Try a model of 16,000 MB, and 1 measurement a second."),
    ])
    return demo_deadline, demo_model, demo_rate


@app.cell(hide_code=True)
def demo_picture(demo_deadline, demo_model, demo_rate):
    mo.Html(C.demo_picture(demo_rate.value, demo_model.value, demo_deadline.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    With the pump's 1,000 measurements a second and a model of 0.1 MB, the model runs on the sensor itself: the battery lasts 875 days, and 0.09 MB a day goes to the internet. With a model of 20 MB, the sensor is too small, and the gateway answers in 25 ms: only answers leave the building, but the battery lasts 11.4 days, as the sensor now sends every measurement to the gateway. Ask for an answer within 10 ms, and no place will do. A model of 16,000 MB fits only in the cloud, which answers in 880 ms, and then 172.8 MB a day leaves the building. At 1 measurement a second, the battery lasts longer without a model on the sensor: 920 days against 875. A microphone of 16,000 measurements a second, with its model on the gateway, empties the battery in 0.72 days.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.md(r"""
    ### Exercise 4. Where the thermostat's model runs

    A thermostat should learn when to heat. Its model needs 30 MB; the thermostat has 0.5 MB of memory, and a home hub in the same house, which collects the data of the thermostat and the meters, has 2,000 MB. The owners do not want their data to leave the house, and the internet connection sometimes drops.
    """)
    return


@app.cell(hide_code=True)
def choice_where_cell():
    choice_where = L.choice(
        "where",
        question="Where should the model run?",
        options={
            "cloud": "In the cloud: the most memory, and always the newest model",
            "device": "On the thermostat: the data stays closest to where it is made",
            "right": "On the home hub: the model fits, and the data stays in the house",
            "none": "Nowhere: a model in a house cannot work without a GPU or the cloud behind it",
        },
        correct="right",
        why={
            "right": "The home hub is the edge gateway of the house: the model of 30 MB fits in its 2,000 MB, the data stays in the house, and the heating keeps working when the internet drops.",
            "cloud": "The cloud has room, but the data would leave the house, and the heating would stop when the internet drops. Which place has room for the model and keeps the data in the house?",
            "device": "0.5 MB is too little for a model of 30 MB. Which place nearby has room for it?",
            "none": "A model of 30 MB runs on a small computer, without a GPU. Which place in the house has room for it?",
        },
    )
    choice_where
    return (choice_where,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Batch, online, streaming or on the device](/course/open/sys-deployment-patterns?lang=en) named the device as one of four ways to put a model to use; this lesson weighed it against the gateway and the cloud. [Quick or cheap: the latency and the cost of an answer](/course/open/sys-latency-and-cost?lang=en) counted the cost of an answer on a GPU in the cloud; at the edge, an answer costs nothing per call, but memory and energy are scarce. The next lesson is *One file for every runtime: ONNX*: how a model trained in PyTorch gets onto a gateway or a phone.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_where, result_battery, result_place, result_raw):
    L.wrap_up(result_raw, result_battery, result_place, choice_where)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
