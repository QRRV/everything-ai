# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-tco. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-tco", "en")
    C = L.checks   # the server of the lesson, the cloud prices, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en) and [Measuring the energy of your own run](/course/open/sys-measure-energy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reserved():
    quick_reserved = L.choice(
        "quick-reserved",
        question="A reserved instance costs 2.40 dollars an hour instead of 4.00 on demand, 40% less, but you pay for every hour of the year, used or not. From what share of the hours does it pay off?",
        options={
            "discount": "40%: as large as the discount",
            "right": "60%: on demand then costs 0.6 × 4.00 = 2.40 for each hour of the year",
            "always": "100%: only when it runs every hour",
            "fifth": "20%: each hour of use saves 1.60 dollars, so a fifth of the hours already pays for the whole year",
        },
        correct="right",
        why={
            "right": "Used in 60% of the hours, on demand costs 0.6 × 4.00 = 2.40 dollars per hour of the year: as much as reserved. Used more, reserved is cheaper. This lesson asks the same of a GPU you buy.",
            "discount": "At 40% of the hours, on demand costs 0.4 × 4.00 = 1.60 dollars per hour of the year. Is that more or less than 2.40? See [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en).",
            "always": "At 100%, reserved saves 40% of every hour. Where does it start to save? See [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en).",
            "fifth": "The hours you do not use cost 2.40 dollars each as well. What does on demand cost per hour of the year at 20%? See [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en).",
        },
    )
    quick_reserved
    return (quick_reserved,)


@app.cell(hide_code=True)
def quick_check_kwh():
    quick_kwh = L.choice(
        "quick-kwh",
        question="A server draws 8 kW for a whole day. How many kilowatt-hours does it use?",
        options={
            "same": "8 kWh: kilowatts and kilowatt-hours are the same",
            "seconds": "691,200 kWh: 8 kW times the 86,400 seconds of a day",
            "right": "192 kWh: 8 kilowatts for each of the 24 hours of the day",
            "spread": "0.33 kWh: 8 divided by 24 hours, as the power is spread over the day",
        },
        correct="right",
        why={
            "right": "Kilowatt-hours are kilowatts times hours: 8 × 24 = 192 kWh. This lesson turns a year of that into dollars.",
            "same": "A kilowatt is power, a kilowatt-hour is energy: power for a time. For how many hours does the server draw 8 kW? See [Measuring the energy of your own run](/course/open/sys-measure-energy?lang=en).",
            "seconds": "Watts times seconds give joules. Which unit of time goes with kilowatt-hours? See [Measuring the energy of your own run](/course/open/sys-measure-energy?lang=en).",
            "spread": "The server draws 8 kW in every hour, not 8 kW in all. Do you multiply or divide by the hours? See [Measuring the energy of your own run](/course/open/sys-measure-energy?lang=en).",
        },
    )
    quick_kwh
    return (quick_kwh,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A team that trains a lot asks sooner or later: do we keep renting GPUs, or do we buy our own? The price of a GPU is only the start of the answer. A GPU draws power, needs cooling, a place in a data center and people who keep it running, and after a few years newer GPUs do the same work faster. This lesson adds all of that up, and spreads it over the hours in which the GPU really computes, so you can set it beside a cloud price.

    **An everyday example.** A car costs more than its price: fuel, insurance, repairs and the value it loses each year. Someone who drives it a few times a year pays a lot per ride, and a taxi would have been cheaper; someone who drives it every day pays little per ride.
    """)
    return


@app.cell(hide_code=True)
def predict_busy():
    guess_busy = L.guess(
        "busy",
        question="Over five years, the server of this lesson costs 1.38 dollars per GPU hour when its GPUs compute in every hour. What does one hour of computing cost when they compute in only 30% of the hours, do you think?",
        options={
            "same": "About 1.38 dollars: the costs stay the same",
            "more": "About 1.79 dollars: 30% more",
            "right": "About 4.59 dollars: more than three times as much",
            "less": "About 0.41 dollars: 30% of 1.38, as the GPUs compute in only 30% of the hours",
        },
        reveal="**About 4.59 dollars**: the same costs, over fewer hours of computing, so 1.38 divided by 0.3. That is more than renting a GPU on demand at the made-up 4.00 dollars of [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en). A GPU that waits costs money all the same.",
    )
    guess_busy
    return (guess_busy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **More than the price.** A GPU you buy keeps costing money after the purchase: the power for it and for the cooling around it, its place in a data center, a support contract with the maker, and the people who keep it running. All of it together, over the years you use it, is its **total cost of ownership** (TCO). The server of this lesson is made up, but of a realistic size: 8 GPUs for 240,000 dollars. It draws 8 kW on average, in a data center with a PUE of 1.5, at 0.10 dollars per kWh: 8 × 1.5 × 8,760 hours × 0.10 = 10,512 dollars of power and cooling a year. Support costs 12,000 dollars a year, the space 6,000, and a share of the staff 20,000. Over 5 years, that comes to 482,560 dollars, and the price is only half of it.

        **Writing off the price.** **Depreciation** spreads the price of a machine over the years a company expects to use it. Straight-line depreciation writes off the same part each year: 240,000 dollars over 5 years is 48,000 a year, and the **book value**, the price minus what has been written off, falls from 240,000 to 0. The big companies choose these years themselves, and change them: Microsoft went from 4 to 6 years for its servers in July 2022, and Alphabet from 4 to 6 years in 2023. In January 2025, Meta took 5.5 years for most of its servers, and Amazon went back from 6 to 5 years for part of its servers, pointing to the fast pace of AI. The real life of a GPU often ends before it breaks: NVIDIA brings out a new generation of data center GPUs every two years or so, and a newer GPU does the same work in less time.

        **Busy hours.** The **GPU utilization** is the share of the hours in which a GPU really computes. A GPU that waits for data, for a repair or for the next project costs money every hour all the same. So spread the total over the busy hours: one busy GPU hour costs the total divided by the number of GPUs × the years × 8,760 hours × the utilization. The server above costs 1.38 dollars per GPU hour when its GPUs compute every hour, 2.30 at 60%, and 4.59 at 30%. Big trainings work hard to keep the GPUs busy: Meta's training of Llama 3 on up to 16,384 H100 GPUs had 466 interruptions in 54 days, and still spent more than 90% of its time on useful training.

        **Buy or rent?** Set one busy GPU hour beside the cloud. With the made-up prices of [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en), 4.00 dollars per GPU hour on demand, 2.40 reserved and 1.20 on spot, the own server is cheaper than on demand from 35% utilization on, cheaper than reserved from 58%, and never cheaper than spot, which the cloud can take back at any moment. Cloud prices move as well: on 1 June 2025, AWS cut the price of its H100 machines (P5) on demand by 44%.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **total cost of ownership** (TCO) | "TOH-tul kost uv OH-ner-ship" | everything a machine costs over the years it is used: price, power and cooling, space, support and staff | `total_cost` |
        | **depreciation** | "di-pree-shee-AY-shun" | spreading the price of a machine over the years it is expected to be used | `book_values` |
        | **book value** | "book VAL-yoo" | the price minus what has been written off so far | `value` |
        | **GPU utilization** | "jee-pee-YOO yoo-ti-ly-ZAY-shun" | the share of the hours in which a GPU really computes | `utilization` |
        """),
        L.watch_out("The GPU-Util that `nvidia-smi` shows, the program that comes with NVIDIA's driver, is another number: the share of the time in which some work ran on the GPU, however little of the GPU that work used (NVML, the library behind it). A GPU at 100% there may still use a small part of its cores."),
        L.watch_out("Every price of this lesson's server is made up, and real prices change by the month. Ask of every TCO what it counts: the network, the storage and the time of the people who write the code are often left out, on the side of the cloud too."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out what a GPU you buy really costs:

    1. List the costs of one year: power and cooling (kilowatts × PUE × 8,760 hours × the price of a kWh), support, space and staff.
    2. Choose the years: until the GPU is outdated, not only until it breaks.
    3. Total cost of ownership: the price once, plus the yearly costs times the years.
    4. Estimate the GPU utilization: the share of the hours in which the GPUs will really compute.
    5. Divide the total by the busy GPU hours, and set the result beside the cloud prices of a GPU hour.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The server of this lesson, step by step: one year of power and cooling, the running costs of a year, the total over 5 years, and what one GPU hour costs when the GPUs compute every hour and when they compute in 60% of the hours. Run the cell.
    """)
    return


@app.cell
def example_tco():
    # 1. the server of this lesson: 8 GPUs, made-up prices
    price = 240000          # dollars, once
    kw = 8                  # what the server draws on average
    pue = 1.5               # the data center around it
    per_kwh = 0.10          # dollars per kilowatt-hour
    support = 12000         # dollars per year
    space = 6000
    staff = 20000

    # 2. one year of power and cooling: kW times PUE times the hours of a year times the price
    power = kw * pue * 8760 * per_kwh
    running = power + support + space + staff
    print("power and cooling per year:", round(power), "dollars")
    print("running costs per year:", round(running), "dollars")

    # 3. five years: the price once, the running costs five times
    total = price + 5 * running
    print("total cost over 5 years:", round(total), "dollars")

    # 4. spread over the GPU hours: all of them, and the share in which the GPUs really compute
    all_hours = 8 * 5 * 8760
    utilization = 0.6
    print("per GPU hour, busy every hour:", round(total / all_hours, 2), "dollars")
    print("GPU utilization:", utilization)
    print("per busy GPU hour:", round(total / (all_hours * utilization), 2), "dollars")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Power and cooling cost 10,512 dollars a year, the running costs together 48,512, and over 5 years the server costs 482,560 dollars. Spread over every hour of its 8 GPUs, that is 1.38 dollars per GPU hour; at 60% GPU utilization, 2.30 dollars, a little less than the 2.40 of reserved. Change `0.6` into `0.3` and run the cell again: the 4.59 dollars of the guess.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_total():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The total cost of ownership

        `total_cost(price, yearly, years)` should give back the total cost of ownership of a machine: its `price` once, plus each cost in the dict `yearly` for every one of the `years` years. `total` starts at `price`, and the loop goes through the names of the costs as `name`. Replace the `...` so that `total` grows by what each cost comes to over all the years. The check calls `total_cost(240000, YEARLY, 5)`, with `YEARLY = {"power": 10512, "support": 12000, "space": 6000, "staff": 20000}`: the server of this lesson. That should give `482560`.
        """),
        L.task("Make `total_cost` give back the price plus the yearly costs over all the years."),
    ])
    return


@app.cell(hide_code=True)
def exercise_total():
    box_total = L.code_box("total", lines=6)
    box_total
    return (box_total,)


@app.cell(hide_code=True)
def check_total(box_total):
    result_total = L.check("total", box_total.value)
    result_total
    return (result_total,)


@app.cell(hide_code=True)
def hints_total():
    L.hints(
        "total",
        [
            "For each `name`, add to `total` what that cost comes to over all the years: its amount in the dict for one year, times `years`.",
            "A machine of 1,000 dollars with two yearly costs of 10 and 5 dollars, over 4 years: 1,000 + 10 × 4 + 5 × 4 = 1,060 dollars.",
            "`        total = total + ___ * years`",
        ],
        why="`total = total + yearly[name] * years` adds each yearly cost for every year to the price. The server costs 482,560 dollars over 5 years: 240,000 for the price and 242,560 for running it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_busy():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The price of a busy GPU hour

        `per_busy_hour(total, gpus, years, utilization)` should give back what one busy GPU hour costs: `total` is the total cost of ownership in dollars, `gpus` the number of GPUs, `years` the years they are used, and `utilization` the GPU utilization as a share, such as `0.6`. A year has 8,760 hours. Replace the `...` so that `busy` is the number of GPU hours in which the GPUs really compute; the last line divides the total by them. The check calls `per_busy_hour(482560, 8, 5, 0.6)`. That should give about `2.295`.
        """),
        L.task("Make `per_busy_hour` give back the price of one busy GPU hour."),
    ])
    return


@app.cell(hide_code=True)
def exercise_busy():
    box_busy = L.code_box("busy", lines=5)
    box_busy
    return (box_busy,)


@app.cell(hide_code=True)
def check_busy(box_busy):
    result_busy = L.check("busy", box_busy.value)
    result_busy
    return (result_busy,)


@app.cell(hide_code=True)
def hints_busy():
    L.hints(
        "busy",
        [
            "`busy` is `gpus` GPUs, for all the hours of all the years, times the share `utilization` in which they compute.",
            "2 GPUs for 1 year are 2 × 8,760 = 17,520 GPU hours; at 50%, 8,760 of them are busy. A total of 17,520 dollars then costs 2 dollars per busy GPU hour.",
            "`    busy = gpus * ___ * utilization`",
        ],
        why="`busy = gpus * years * 8760 * utilization` counts the GPU hours in which the GPUs compute. At 60%, the 482,560 dollars of the server are spread over 210,240 busy GPU hours: 2.30 dollars each.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_book():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Depreciation, year by year

        `book_values(price, years)` should give back a list with the book value at the end of each year, with straight-line depreciation: each year the same part of the `price` is written off, until nothing is left after `years` years. `values` starts empty, `value` starts at `price`, and the loop runs once for each `year` in `range(years)`. Replace the `...` so that `value` becomes the book value at the end of that year; `values.append(value)` puts it in the list. The check calls `book_values(240000, 5)`. That should give `[192000.0, 144000.0, 96000.0, 48000.0, 0.0]`.
        """),
        L.task("Make `book_values` give back the book value at the end of each year."),
    ])
    return


@app.cell(hide_code=True)
def exercise_book():
    box_book = L.code_box("book", lines=8)
    box_book
    return (box_book,)


@app.cell(hide_code=True)
def check_book(box_book):
    result_book = L.check("book", box_book.value)
    result_book
    return (result_book,)


@app.cell(hide_code=True)
def hints_book():
    L.hints(
        "book",
        [
            "Each year, the same amount goes off `value`: the price, spread evenly over the years.",
            "A machine of 900 dollars over 3 years loses 300 dollars a year: its book values are 600, 300 and 0.",
            "`        value = value - ___`",
        ],
        why="`value = value - price / years` writes off the same part of the price each year. Over 5 years, the server loses 48,000 dollars a year; over 6 years, 40,000.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Over how many years?

    The server of this lesson at 60% GPU utilization, used for 1 to 8 years. The bar is one busy GPU hour, cut into what it pays for: the price, spread over the years, then power and cooling, support, space and staff. The thin lines are the made-up cloud prices of a GPU hour.
    """)
    return


@app.cell(hide_code=True)
def demo_years():
    L.explore("years", "years of use", lambda _v: C.frame(_v, L.lang), start=5, values=C.DEMO_VALUES, role="",
              task="Go from 1 to 8 years: from how many years does the own server cost less than renting on demand, and from how many less than reserved?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Over 2 years, a busy GPU hour costs 4.01 dollars: a little more than renting on demand. From 5 years on, it costs less than the 2.40 of reserved, as the price is spread over more hours; the running costs stay 1.15 dollars per busy GPU hour, however long the server lasts. A GPU that is outdated after two years has barely paid for itself: so much hangs on the years of depreciation.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_util():
    mo.md(r"""
    ### Exercise 4. What 100% means

    Your training runs, and `nvidia-smi` shows 100% under GPU-Util for your GPU.
    """)
    return


@app.cell(hide_code=True)
def choice_util_cell():
    choice_util = L.choice(
        "util",
        question="What does that 100% tell you?",
        options={
            "cores": "That all the cores of the GPU compute all the time, so your code cannot make the GPU go any faster",
            "power": "That the GPU draws the most power it may, such as 700 W for an H100",
            "right": "That some work ran on the GPU during each sample period, however much of the GPU it used",
            "pays": "That the server pays for itself sooner, as its GPU utilization is 100%",
        },
        correct="right",
        why={
            "right": "NVML counts the share of the time in which some work ran on the GPU, not how much of the GPU it kept busy. A training at 100% there may still leave most cores idle; the next lesson shows where the time goes.",
            "cores": "NVML counts time in which some work ran, not cores at work. Could a GPU run one small piece of work for the whole sample period?",
            "power": "Power is a separate reading of NVML. Does work on a few cores draw as much power as work on all of them?",
            "pays": "The GPU utilization of this lesson counts the hours over the years in which the GPU computes useful work. Does one moment of training say how busy the GPU is over five years?",
        },
    )
    choice_util
    return (choice_util,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [What compute costs in the cloud](/course/open/sys-cloud-costs?lang=en) gave the prices of renting a GPU, and [Measuring the energy of your own run](/course/open/sys-measure-energy?lang=en) the energy a run uses. This lesson puts everything a GPU costs on one bill: the price, written off over the years, power and cooling, space, support and staff, spread over the hours in which the GPU really computes. The next lesson is *Where the time goes: a profiler*: how you find out what your GPU does in the hours you pay for.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_util, result_book, result_busy, result_total):
    L.wrap_up(result_total, result_busy, result_book, choice_util)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
