# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-data-centers. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-data-centers", "en")
    C = L.checks   # the runs, the made-up year and sites, the demo, and the pictures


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
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="A run uses 256 GPUs for 10 days. How many GPU hours is that?",
        options={
            "days": "2,560: 256 GPUs times 10 days",
            "hours": "6,144: 256 GPUs times 24 hours",
            "right": "61,440: 256 × 10 days × 24 hours",
            "minutes": "3,686,400: 256 × 10 × 24 × 60, as a GPU hour counts minutes",
        },
        correct="right",
        why={
            "right": "256 × 10 × 24 = 61,440 GPU hours. This lesson turns GPU hours into the energy a run takes.",
            "days": "A day has 24 hours, and each GPU counts every one of them. What do 10 days come to in hours? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "hours": "That is one day of 256 GPUs. How many days does the run take? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "minutes": "A GPU hour is one GPU used for one hour, so there is nothing to count in minutes. What is 256 × 10 × 24? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def quick_check_more():
    quick_more = L.choice(
        "quick-more",
        question="A run takes 30 days on 1,000 GPUs. The lab moves it to 3,000 GPUs of the same kind. What happens to its GPU hours?",
        options={
            "right": "They stay about the same, and the run takes about 10 days",
            "triple": "They triple, as three times as many GPUs run",
            "third": "They drop to a third, and so does the bill",
            "ninth": "They drop to a ninth: three times as many GPUs, each running a third as long",
        },
        correct="right",
        why={
            "right": "3,000 GPUs for 10 days use 720,000 GPU hours, as many as 1,000 GPUs for 30 days. The energy of this lesson follows the GPU hours too.",
            "triple": "Three times as many GPUs finish the work sooner. How many days does the run take then? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "third": "Each GPU now runs a third as long, but there are three times as many. What is 3,000 × 10 × 24? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "ninth": "The run takes a third as long, and three times as many GPUs count every hour of it. What do the two together give? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_more
    return (quick_more,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The GPU hours of [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en) cost money, and they cost energy. A large model is trained in a building with tens of thousands of GPUs, and those GPUs need power, need cooling, and often need water for the cooling. A lab that wants a bigger cluster first has to find a site with enough power from the grid, and a town near a new data center wants to know how much of its water goes to it. This lesson works out what a run asks from the grid and from the water supply, with two numbers that every data center reports.

    **An everyday example.** A laptop on your lap gets warm while it works, and its fan spins faster. All the energy it takes from the socket ends up as heat in the room. A data center is a building full of computers that turn power into heat all day, and getting that heat out takes energy too.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="In 2024, what share of all the electricity in the world went to data centers, do you think?",
        options={
            "tiny": "About 0.1%",
            "right": "About 1.5%",
            "tenth": "About 10%",
            "quarter": "About 25%: a quarter of all power, most of it for AI",
        },
        reveal="**About 1.5%**: around 415 TWh, according to the report Energy and AI of the IEA, the International Energy Agency, from 2025. A terawatt-hour, TWh, is a billion kilowatt-hours. The IEA expects data centers to use about 945 TWh in 2030, more than twice as much, with AI as the biggest reason. The idea below shows where that energy goes inside one building.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Watts and kilowatt-hours.** A watt, W, says how fast something uses energy: an H100 GPU uses up to 700 W when it works hard. Energy is power times time, the way GPU hours are GPUs times hours. A **kilowatt-hour**, kWh, is 1,000 watts for one hour: one H100 at 700 W for one hour uses 0.7 kWh. A megawatt-hour, MWh, is 1,000 kWh.

        **The data center.** A **data center** is a building full of servers, with the power, cooling and network to run them. A server for AI holds several GPUs: a DGX H100 holds 8 and uses up to 10.2 kW, about 1.3 kW per GPU, as its CPUs, memory and network draw power too. Every watt the servers use ends up as heat. Fans, pumps and chillers carry that heat out of the building, and the transformers and batteries that bring the power in lose a part of it on the way.

        **PUE.** **PUE**, power usage effectiveness, divides all the energy a data center takes from the grid by the energy that reaches its computers. A PUE of 1.0 would mean nothing goes to cooling and conversion; at 1.5, every kWh in the computers brings half a kWh on top. In the survey of the Uptime Institute of 2025, data centers averaged 1.54. Google reported 1.09 for its own data centers in 2025, and Microsoft 1.17 for July 2024 to June 2025. Google's 0.09 kWh on top of each kWh is about 83% less than the 0.54 of the average.

        **WUE.** Many data centers cool with water: in a cooling tower, water evaporates and takes heat with it. **WUE**, water usage effectiveness, counts the liters of water a data center uses per kWh its computers use. The Green Grid, a group of companies in the field, introduced it in 2011. Microsoft reported 0.30 liters per kWh for July 2023 to June 2024, down from 0.49 in 2021. Cooling with air or with a closed loop of liquid saves water but costs more energy: Microsoft's newest designs use no water for cooling, which saves more than 125 million liters per data center per year, and their PUE goes up a little.

        **What a run asks.** With these numbers, a run's GPU hours become the energy of its computers, the energy from the grid, and the water on the site.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **watt** (W) | "wot" | how fast something uses energy | `watts` |
        | **kilowatt-hour** (kWh) | "KILL-uh-wot OW-er" | the energy of 1,000 watts for one hour | `kwh` |
        | **data center** | "DAY-tuh center" | a building full of servers, with the power, cooling and network to run them | |
        | **PUE** | "P U E" | all the energy a data center takes from the grid, divided by the energy its computers use | `pue` |
        | **WUE** | "W U E" | the liters of water a data center uses per kWh its computers use | `wue` |
        """),
        L.watch_out("PUE counts the energy beside the computers, not what the computers do with theirs. A hall of idle servers can have a fine PUE."),
        L.watch_out("WUE counts only the water on the site. The power plants that make the electricity use water too, often more."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out what a run asks from the grid and from the water supply:

    1. Multiply the GPU hours by the watts of one GPU, and divide by 1,000: the kWh of the computers.
    2. Multiply that by the PUE: the kWh from the grid.
    3. Multiply the kWh of the computers, not the kWh from the grid, by the WUE: the liters of water on the site.
    4. For the PUE of a whole year, add up the energy of all months first, and divide once.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    GPT-3's training used about 1,287,000 kWh in the computers, according to David Patterson and others in 2021. The cell takes the PUE and the WUE that Pengfei Li and others used in 2023 for an average data center in the United States, and works out the energy from the grid and the water on the site. Run the cell.
    """)
    return


@app.cell
def example_gpt3():
    it_energy = 1287000          # kWh in the computers
    pue = 1.17                   # an average data center in the United States
    wue = 0.55                   # liters of water per kWh in the computers
    grid_energy = it_energy * pue
    print("from the grid:", round(grid_energy), "kWh")
    print("for cooling and conversion:", round(grid_energy - it_energy), "kWh")
    print("water on the site:", round(it_energy * wue), "liters")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The run took 1,505,790 kWh from the grid, and 218,790 kWh of it went to cooling and conversion. On the site, 707,850 liters of water were used up: the 700,000 liters that Li and others reported. They also counted the water of the power plants that made the electricity, and came to 5.4 million liters in all.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From GPU hours to kilowatt-hours

        `it_kwh(gpu_hours, watts)` should give back the energy of a run's GPUs in kWh: `gpu_hours` GPU hours, with each GPU using `watts` watts. GPU hours times watts gives watt-hours, and 1,000 watt-hours make one kWh. Replace the `...` so that `kwh` gets that energy. The check calls `it_kwh(30840000, 700)`: the 30,840,000 GPU hours of Llama 3.1 405B on H100 GPUs, at the 700 W that Meta counts per GPU. That should give `21588000`: about 21.6 million kWh.
        """),
        L.task("Make `it_kwh` give back the kWh of all the GPU hours."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=4)
    box_energy
    return (box_energy,)


@app.cell(hide_code=True)
def check_energy(box_energy):
    result_energy = L.check("energy", box_energy.value)
    result_energy
    return (result_energy,)


@app.cell(hide_code=True)
def hints_energy():
    L.hints(
        "energy",
        [
            "Multiply `gpu_hours` by `watts` for the watt-hours, and give `kwh` the kilowatt-hours. A kilowatt-hour is more energy than a watt-hour, so there are fewer of them.",
            "One GPU of 700 W for one hour: 1 × 700 = 700 watt-hours, which is 0.7 kWh.",
            "`    kwh = gpu_hours * ___`",
        ],
        why="`kwh = gpu_hours * watts / 1000` turns GPU hours and watts into kilowatt-hours. Llama 3.1 405B: 21,588,000 kWh at its GPUs alone; the rest of each server, the cooling and the conversion of power come on top.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_year():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The PUE of a year

        A made-up data center opens in January and fills up over the year. In the first months its cooling runs for a building that is nearly empty, so its PUE is high. The check's list `YEAR` holds a dict for each month, with `"it"`, the kWh of the computers that month, and `"pue"`, that month's PUE; it begins with `{"it": 100000, "pue": 2.0}` and `{"it": 200000, "pue": 1.8}`. `yearly_pue(months)` should give back the PUE of the whole year: all the kWh from the grid divided by all the kWh in the computers. For each `month` in `months`, the function adds up `it` with `it = it + month["it"]`. Replace the `...` with the line that adds up `grid` in the same way: the kWh that the month takes from the grid. The check calls `yearly_pue(YEAR)`: that should give about `1.313`, and not the mean of the twelve PUEs, about `1.429`.
        """),
        L.task("Make `grid` add up the kWh each month takes from the grid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_year():
    box_year = L.code_box("year", lines=8)
    box_year
    return (box_year,)


@app.cell(hide_code=True)
def check_year(box_year):
    result_year = L.check("year", box_year.value)
    result_year
    return (result_year,)


@app.cell(hide_code=True)
def hints_year():
    L.hints(
        "year",
        [
            "A month's PUE is its kWh from the grid divided by its kWh in the computers. Turn that around: the kWh from the grid is the kWh in the computers times the PUE. Add that to `grid`, the way `month` adds to `it`.",
            "January: 100,000 kWh in the computers at a PUE of 2.0 takes 200,000 kWh from the grid. February: 200,000 × 1.8 = 360,000.",
            "`        grid = grid + ___`",
        ],
        why="`grid = grid + month[\"it\"] * month[\"pue\"]` adds up the energy from the grid, and `grid / it` divides once at the end. The made-up year: 10,240,000 kWh for 7,800,000 kWh in the computers, about 1.313.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_site():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Where to train

        A lab wants to run GPT-3's training again, 1,287,000 kWh in the computers, and can choose between four made-up sites in the check's list `SITES`. Each site is a dict with `"name"`, `"pue"` and `"wue"`: site A cools with cooling towers, B with chillers that work like a fridge, C with outside air and a little water on hot days, and D with a closed loop of liquid. The water supply allows the run at most `max_liters` liters. `pick_site(kwh, sites, max_liters)` should give back the name of the site that takes the fewest kWh from the grid among the sites whose water stays within `max_liters`, and `None` when no site does. For each `site`, the function works out `grid` and `water`. `best` holds the name of the best site so far and starts as `None`, Python's value for nothing; `best_grid` holds its kWh from the grid. Replace the `...` with the test that lets a site take the place of `best`: its water stays within the limit, and either no site was chosen yet or its `grid` is lower than `best_grid`. The check calls `pick_site(1287000, SITES, 500000)`: that should give `"C"`.
        """),
        L.task("Make `pick_site` choose the site with the least energy from the grid within the water limit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_site():
    box_site = L.code_box("site", lines=11)
    box_site
    return (box_site,)


@app.cell(hide_code=True)
def check_site(box_site):
    result_site = L.check("site", box_site.value)
    result_site
    return (result_site,)


@app.cell(hide_code=True)
def hints_site():
    L.hints(
        "site",
        [
            "Two things must hold: `water` stays within `max_liters`, and the site beats `best`. The site beats `best` when no site was chosen yet, which `best is None` asks, or when its `grid` is lower than `best_grid`. Put parentheses around that second part, so the `or` stays inside it.",
            "Site A takes 1,415,700 kWh from the grid but 2,316,600 liters, so it is out. Of B, C and D, C takes the least from the grid.",
            "`        if water <= max_liters and ___:`",
        ],
        why="`if water <= max_liters and (best is None or grid < best_grid):` keeps the site with the least energy among the sites that fit. Without the parentheses, Python joins the `and` first, and a site with too much water can win on its `grid`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### The same run at another PUE

    Llama 3.1 405B's run used 21,588,000 kWh at its GPUs, the answer of Exercise 1. The bar shows what the run takes from the grid at the PUE you choose: the gray part for the GPUs stays the same, and the purple part for cooling and conversion grows. The scale below marks Google, Microsoft and the survey's average.
    """)
    return


@app.cell(hide_code=True)
def demo_pue():
    L.explore("pue", "PUE", lambda _v: C.frame(_v, L.lang), start=1.0, values=C.DEMO_VALUES, role="",
              task="Go from 1.0 to 2.0: at which PUE does a third of the energy go beside the GPUs?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    At Google's 1.09, the run takes about 23.5 million kWh from the grid; at the average of 1.54, about 33.2 million, nearly 10 million kWh more for the same model. At a PUE of 1.5, a third of all the energy goes beside the GPUs. And the GPUs' 700 W is the least the run used: the rest of each server comes on top, before the PUE counts anything.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cooling():
    mo.md(r"""
    ### Exercise 4. Water or energy

    A data center in a dry region cools with cooling towers, in which water evaporates. The town asks it to stop using its water, and the data center switches to a closed loop of liquid with fans and chillers, which uses no water for cooling.
    """)
    return


@app.cell(hide_code=True)
def choice_cooling_cell():
    choice_cooling = L.choice(
        "cooling",
        question="What happens to its PUE and its WUE?",
        options={
            "both-down": "Both go down: less water also means less work",
            "right": "The WUE drops to about 0, and the PUE goes up a little",
            "same": "Neither changes: PUE and WUE count only the computers",
            "both-up": "Both go up, as fans and chillers need water to run and also need more power than the cooling towers",
        },
        correct="right",
        why={
            "right": "Evaporating water carries heat away for very little energy. Fans and chillers do the same work with power, so a bit more energy goes beside the computers: the PUE goes up. Microsoft says the same of its designs without water. Saving water costs energy, and saving energy can cost water.",
            "both-down": "Evaporating water carries heat away cheaply. What takes over that work in a closed loop, and what does it run on?",
            "same": "PUE divides all the energy by the energy of the computers, and WUE divides the water by the energy of the computers. Which part of the building do both count beside the computers?",
            "both-up": "A closed loop keeps its liquid inside and evaporates nothing. Which of the two numbers counts water?",
        },
    )
    choice_cooling
    return (choice_cooling,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The GPU hours of [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en) become kilowatt-hours with the watts of one GPU. The PUE turns them into the energy from the grid, and the WUE into the water on the site; for a whole year, the energy is added up before dividing. The next lesson is *Reading MLPerf and the TOP500*: how the lists that rank chips and computers are made, and what they do and do not say.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_cooling, result_energy, result_site, result_year):
    L.wrap_up(result_energy, result_year, result_site, choice_cooling)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
