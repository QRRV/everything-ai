# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-energy-water-minerals. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-energy-water-minerals", "en")
    C = L.checks   # per_year, share_in and intensity, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en) and [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="One country refines 95% of the world's gallium, a metal for chips; the rest comes from refiners elsewhere, each far smaller. What does the Herfindahl index of this market say?",
        options={
            "largest": "About 95, the largest share",
            "right": "At least 9,025 points: highly concentrated",
            "moderate": "Between 1,000 and 1,800 points: moderately concentrated",
            "unknown": "Nothing yet, as the index needs every share of the market, down to the smallest refiner",
        },
        correct="right",
        why={
            "right": "Right: 95 squared is already 9,025, and the other shares only add to it, so the market is far above 1,800. What does it mean for makers of chips when one country refines nearly all of a metal?",
            "largest": "The index adds up the squares of the shares, so the largest share alone gives 95 times 95. How many points is that? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "moderate": "The largest share alone gives 95 times 95 points, and the other shares only add to it. Which side of 1,800 is that? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "unknown": "The other shares can only add to the index, so the largest share alone gives a floor: 95 times 95. Which side of 1,800 is that? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_pue():
    quick_pue = L.choice(
        "quick-pue",
        question="The computers of a training run use 2,000,000 kWh, in a data center with a PUE of 1.5. How many kWh does the run take from the grid?",
        options={
            "divide": "1,333,333 kWh, divided by the PUE",
            "right": "3,000,000 kWh: the computers' kWh times the PUE",
            "same": "2,000,000 kWh, as the PUE counts only the cooling and not the computers themselves",
            "add": "3,500,000 kWh",
        },
        correct="right",
        why={
            "right": "Right: the PUE divides all the energy from the grid by the energy of the computers, so the grid gives 1.5 times 2,000,000 kWh. How much CO2 those kWh bring depends on the grid, as you see below. Where would you build to keep it low?",
            "divide": "The PUE divides all the energy from the grid by the energy of the computers, so the grid gives more than the computers use, not less. What do you do with the PUE? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "same": "The PUE divides all the energy from the grid, cooling and losses included, by the energy of the computers. How much does the grid give, then? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
            "add": "The PUE is a factor, not an amount to add: all the energy from the grid divided by the energy of the computers. What do you multiply by it? See [Power and cooling: the data center](/course/open/sys-data-centers?lang=en).",
        },
    )
    quick_pue
    return (quick_pue,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), you saw that few firms have the compute for the largest models, and you measured how concentrated a market is with the Herfindahl index. In [Power and cooling: the data center](/course/open/sys-data-centers?lang=en), you turned the GPU hours of one run into kilowatt-hours, and with PUE and WUE worked out what the run asks from the grid and from the water supply. This lesson zooms out from one run to all the data centers of the world. How much electricity do they use, and how fast does that grow? How much CO2 does that electricity bring, and why does that depend on where a data center stands? And what do data centers need in water and in minerals, such as gallium, of which one country refines nearly all? Then you work out in code the growth per year, the share of data centers in the world's electricity, and the grams of CO2 per kWh of a grid.

    **An everyday example.** You charge an electric car. The car itself gives off nothing, but the electricity comes from somewhere: from a coal plant, a gas plant, a nuclear plant or a wind farm. The same charge brings far more CO2 in a country with a lot of coal than in one with a lot of wind or nuclear power. The car stays the same; the grid makes the difference. A data center works the same way.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_clean = L.guess(
        "clean-share",
        question="Which share of the electricity of the world's data centers came from renewable sources, such as wind, solar and hydropower, in 2024? Answer before you read on.",
        options={
            "small": "About 7%",
            "right": "About 27%",
            "half": "About 57%, more than half",
            "most": "About 87%",
        },
        reveal="**About 27%.** By the International Energy Agency, renewable sources gave 27% of the electricity of data centers in 2024, natural gas 26% and nuclear power 15%. The IEA expects renewables to give about half by 2030. How much CO2 a kWh brings depends on the mix of the grid, as you read below.",
    )
    guess_clean
    return (guess_clean,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **How much electricity.** What follows is the state in December 2026. The International Energy Agency (IEA) counts the electricity of the world's data centers in terawatt-hours, TWh: a TWh is a billion kWh. In its report *Energy and AI* of April 2025, it put their use at 415 TWh in 2024, "roughly 1.5% of the world’s total electricity consumption". For 2030, it expected 945 TWh, "roughly equivalent to the current annual electricity consumption of Japan". AI drives the growth: servers for AI used 15% of the energy of data centers in 2024, and their use grows fastest. In 2026, in *Key questions on energy and AI*, the IEA wrote that the electricity of data centers "grew by 17% in 2025", to 485 TWh, and expects it to keep "roughly doubling from 485 TWh in 2025 to 950 TWh in 2030", "accounting for around 3% of global electricity demand by that date". The US, Europe and China use 85% of it. To 2030, the IEA expects the use of data centers in the US to grow by 130%, in China by 170%, and in Europe by 70%.

        **Growth on growth.** From 415 TWh to 945 TWh in six years is 14.7% more each year: every year grows on top of the year before, so the factor of 2.28 for all six years is 1.147 multiplied by itself six times. The electricity of the world grows too. By Ember, a research group on energy: "Global electricity demand increased by 4% (+1,172 TWh) in 2024." Since data centers grow faster than the world, their share rises: if both keep their rate, from 1.5% in 2024 to about 2.7% in 2030. Seen from the world, that is still modest: by the IEA, data centers make up "around 10 percent of global electricity demand growth by 2030, which is less than industrial motors". Seen from one place, it can be a lot: a large data center needs a strong connection to the grid, and the IEA expects that limits of the grid could delay about a fifth of the data centers planned for 2030.

        **How clean a kWh is.** **Grid carbon intensity** is the amount of CO2 a grid emits for each kWh of electricity it delivers, in grams of CO2 per kWh. It depends on the mix of sources that make the electricity. Over the whole life of a plant, by the medians that the IPCC, the climate panel of the United Nations, gave in 2014, coal emits about 820 grams of CO2 per kWh, gas 490, solar power 48, hydropower 24, nuclear power 12 and wind on land 11. By Ember, coal gave 34.4% of the world's electricity in 2024, down from 40.8% in 2007, gas 22%, hydropower 14.3%, nuclear 9%, wind 8.1% and solar 6.9%: "The share of fossil sources declined to 59.1% in 2024". Give each source its share of a kWh, and the world's mix comes to about 399 grams per kWh. In the EU, "renewables accounted for nearly half (47%) of EU power generation", nuclear gave 24% and coal 9.8%, and the mix comes to about 172 grams. Ember itself counts what the plants emit while they run, and finds for the world: "Emissions intensity dropped by 2.3% to 473 grams of CO2 per kilowatt hour (gCO2/kWh)".

        **Where a data center stands.** Countries differ even more. RTE, which runs the grid of France, reports France "with 19.6 gCO2e per kWh generated in 2025, well ahead of most other countries", thanks to nuclear power and hydropower, while "the average in the European Union (plus Switzerland, Norway and the United Kingdom) is 175 gCO2e per kWh". By CBS, the statistics office of the Netherlands, Dutch electricity gave 200 grams of CO2 per kWh in 2024. The same training run, at the same PUE, brings about ten times as much CO2 in the Netherlands as in France. For all data centers together, the IEA counted 180 million tons of CO2 in 2024, and in 2026 it expected around 350 million tons in 2035, "about 2% of global electricity sector emissions by that date". Large tech firms buy a lot of renewable power: by the IEA, the tech sector "accounted for around 40% of all corporate power purchase agreements for renewables signed in 2025".

        **Water.** Data centers use water to cool their computers, as you saw with WUE. By estimates of Rystad Energy, a firm that studies energy, data centers used 222 billion liters of water directly for cooling in 2025, and that could grow to nearly 644 billion liters by 2030, close to three times as much. Down To Earth, which reported the estimates, adds: "These figures only capture direct cooling-water consumption". The power plants that make the electricity use water too. A report of the United Nations University, which counts that water as well, puts the water of data centers in 2030 at up to 9.3 trillion liters, as much as "the annual domestic water needs of 1.3 billion people".

        **Minerals.** Chips, servers, cables and batteries need minerals, by the IEA "such as copper, aluminium, silicon, gallium, rare earth elements and battery minerals". For some of them, a single country dominates: "China accounts for 95% of gallium refining", and by 2030 the demand of data centers for gallium could equal up to a tenth of today's supply. A market with one share of 95% has a Herfindahl index of at least 9,025, far above 1,800.

        **What it means.** Three sums turn these numbers into answers. A growth per year makes periods of different lengths comparable: the factor for all years, `end / start`, is the factor for one year multiplied by itself once for each year. A share follows from two growths: each year, the part grows by its own rate and the whole by the rate of the world. And the grams per kWh of a grid follow from its mix: each source adds its share of a kWh times its grams.

        **From research to code.** `per_year(start, end, years)` gives the growth per year, as a fraction such as `0.147`, that takes an amount from `start` to `end` in a number of `years`. `share_in(share, dc_rate, world_rate, years)` follows the share of data centers in the world's electricity, in percent, year by year, when data centers grow by `dc_rate` a year and the world by `world_rate`. `intensity(mix)` adds up the grams of CO2 per kWh of a mix such as `C.WORLD`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the electricity of the world's data centers in 2024, 2025 and 2030, the last bar dashed as it is expected: 14.7% more each year. In the middle, the mix of the grid in 2024 for the world and for the EU: a part for each source as wide as its share, coal and gas filled, and on the right the grams of CO2 per kWh that the medians of the IPCC give, about 399 for the world and 172 for the EU. The dashed end of each bar is the rest of the sources. At the bottom, the water for cooling in 2025 against 2030, and the share of China in the refining of gallium.

        **The data in code.** `C.WORLD` is `[("coal", 34.4, 820), ("gas", 22, 490), ("hydro", 14.3, 24), ("nuclear", 9, 12), ("wind", 8.1, 11), ("solar", 6.9, 48)]`: each row a source, its share of the world's electricity in 2024 in percent, and its grams of CO2 per kWh by the medians of the IPCC. `C.EU` holds the mix of the EU in the same form. `C.TWH_2024` is `415`, `C.TWH_2025` is `485`, `C.TWH_2030` is `945` and `C.TWH_2030_NEW` is `950`, in TWh. `C.SHARE` is `1.5`, the share of data centers in the world's electricity in 2024 in percent, `C.GROWTH` is `0.147`, their growth per year to 2030, and `C.WORLD_GROWTH` is `0.04`, the growth of the world's electricity in 2024. `C.per_year`, `C.share_in` and `C.intensity` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **grid carbon intensity** | grid KAR-bun in-TEN-si-tee | the amount of CO2 a grid emits for each kWh of electricity it delivers, in grams of CO2 per kWh; it depends on the mix of sources, such as coal, gas, wind and nuclear power | `C.intensity(C.WORLD)` |
        """),
        L.watch_out("The numbers are measurements and forecasts of a moment: this lesson gives the state in December 2026, the IEA raised its own numbers between 2025 and 2026, and a forecast for 2030 can still be far off."),
        L.watch_out("The medians of the IPCC count the whole life of a plant and are the same for every country, while Ember counts what the plants emit while they run; and the rows here leave out the rest of the sources, 5.3% of the world's electricity. So the world's mix gives about 399 grams per kWh here and 473 at Ember."),
        L.watch_out("A share of the world says little about one place: data centers make up about a tenth of the growth of the world's electricity to 2030, but a few large ones can strain a local grid and a local water supply."),
        L.watch_out("Counts of water differ by what they include: the 222 billion liters of Rystad Energy count only the cooling water on the site, while the United Nations University counts the water of the power plants as well."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh what data centers ask from the world:

        1. Find the electricity, with its year and its source, and say whether it is a measurement or a forecast.
        2. Turn two amounts into a growth per year, so periods of different lengths compare.
        3. Compare that growth with the growth of all electricity: the share rises only when data centers grow faster.
        4. Find the mix of the grid where a data center stands, and work out its grams of CO2 per kWh.
        5. Multiply the kWh by those grams for the CO2.
        6. Count the water and the minerals too, and say what each number includes.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How fast does the electricity of data centers grow, which share of the world's electricity do they take, and how clean is the grid? The cell shows the growth per year from 2024 to 2030, and from 2025 by the newer numbers. Then the share of data centers in 2030, if they grow 14.7% a year and the world 4%. Then the grams of CO2 per kWh of the world's mix and of the EU's. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(round(C.per_year(C.TWH_2024, C.TWH_2030, 6), 4), round(C.per_year(C.TWH_2025, C.TWH_2030_NEW, 5), 4))
    print(round(C.share_in(C.SHARE, C.GROWTH, C.WORLD_GROWTH, 6), 2))
    print(round(C.intensity(C.WORLD), 1), round(C.intensity(C.EU), 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.147 0.1439`: from 415 to 945 TWh in six years is 14.7% more each year, and the newer numbers give 14.4% a year from 2025. `2.7`: at those rates, the share of data centers rises from 1.5% to about 2.7% of the world's electricity in 2030; the IEA itself expects around 3%. `398.6 171.9`: the world's mix gives about 399 grams of CO2 per kWh, and the mix of the EU, with more nuclear power, wind and solar, about 172. For the 415 TWh of 2024, the world's mix comes to about 165 million tons of CO2, 415 billion kWh times 399 grams, close to the 180 million tons of the IEA. In Exercise 1, you write `per_year`; in Exercise 2, `share_in`; and in Exercise 3, `intensity`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_per_year():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Growth per year

        `per_year(start, end, years)` gives the growth per year, as a fraction such as `0.147`, that takes an amount from `start` to `end` in a number of `years`. Each year grows on top of the year before, so the amount is multiplied by the same factor every year. The factor for all years together is `end / start`. The factor for one year is the number that, multiplied by itself `years` times, gives `end / start`: in Python, `x ** (1 / n)` is that number for an `x` and an `n`, as `9 ** (1 / 2)` is `3.0`. `return ...` gives the growth back. Replace the `...` with the factor for one year, minus 1, as a growth of 0.147 is a factor of 1.147.

        The check calls `per_year(415, 945, 6)`, which should give `0.147`. Then `per_year(485, 950, 5)`, which should give `0.1439`. Then more cases, with a fall and a single year, such as `per_year(200, 100, 1)`, among them.
        """),
        L.task("Make `per_year` give the growth per year."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_year():
    box_per_year = L.code_box("per_year", lines=3)
    box_per_year
    return (box_per_year,)


@app.cell(hide_code=True)
def check_per_year(box_per_year):
    result_per_year = L.check("per_year", box_per_year.value)
    result_per_year
    return (result_per_year,)


@app.cell(hide_code=True)
def hints_per_year():
    L.hints(
        "per_year",
        [
            "`start` and `end` are the amounts, and `years` the number of years. `end / start` is the factor for all years, `**` raises a number to a power, and `x ** (1 / n)` is the number that, multiplied by itself `n` times, gives `x`. How do you get from the factor for one year to the growth?",
            "Check by hand: in `per_year(415, 945, 6)`, 945 / 415 is about 2.277, and 1.147 multiplied by itself six times is about 2.277 too, so the growth is about 0.147. A hidden case is `per_year(1, 8, 3)`: 2 times 2 times 2 is 8, so the factor for one year is 2, and it should give `1`, a growth of 100% a year.",
            "`    return (end / start) ** (1 / ___) - 1`",
        ],
        why="`(end / start) ** (1 / years) - 1` finds the factor for one year that, multiplied by itself `years` times, gives the factor for all years, and takes off 1, so a factor of 1.147 becomes a growth of 0.147.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_in():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The share, year by year

        `share_in(share, dc_rate, world_rate, years)` follows the share of data centers in the world's electricity, in percent. `share` starts as the share of the first year, such as `1.5`. Each year, the electricity of data centers is multiplied by `1 + dc_rate`, and all the world's electricity by `1 + world_rate`. A share is a part divided by the whole: when the part is multiplied by one number and the whole by another, the share is multiplied by the first and divided by the second. `for year in range(years):` runs once for each year, with `year` counting along, and `share = ...` gives `share` its value for the next year. `return share` gives the last value back. Replace the `...` with the share of the year after.

        The check calls `share_in(1.5, 0.147, 0.04, 6)`, which should give `2.6994`. Then `share_in(1.5, 0.147, 0.147, 6)`, which should give `1.5`. Then more cases, with zero years and a world that does not grow, among them.
        """),
        L.task("Make `share_in` follow the share year by year."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_in():
    box_share_in = L.code_box("share_in", lines=5)
    box_share_in
    return (box_share_in,)


@app.cell(hide_code=True)
def check_share_in(box_share_in):
    result_share_in = L.check("share_in", box_share_in.value)
    result_share_in
    return (result_share_in,)


@app.cell(hide_code=True)
def hints_share_in():
    L.hints(
        "share_in",
        [
            "`share` is the share of this year, `dc_rate` the growth of data centers and `world_rate` the growth of the world's electricity. The electricity of data centers is multiplied by `1 + dc_rate` each year, and the whole by `1 + world_rate`. What happens to a part divided by a whole when both grow?",
            "Check by hand: in the first year of `share_in(1.5, 0.147, 0.04, 6)`, the share becomes 1.5 times 1.147 divided by 1.04, about 1.65%, and after six such years about 2.70%. A hidden case is `share_in(10, 1, 0, 2)`: data centers double each year and the world stays the same, so 10 becomes 20 and then 40, and it should give `40`.",
            "`        share = share * (1 + dc_rate) / (1 + ___)`",
        ],
        why="`share * (1 + dc_rate) / (1 + world_rate)` multiplies the share by the growth of the part and divides it by the growth of the whole, so the share rises only when data centers grow faster than the world.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_intensity():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Grams of CO2 per kWh

        `intensity(mix)` gives the grams of CO2 per kWh of a grid. `mix` is a list of rows such as `C.WORLD`, and `for source, share, per_kwh in mix:` goes through the rows, with the name of the `source`, its `share` of the electricity in percent, and its grams of CO2 per kWh, `per_kwh`. Each source makes only its share of each kWh: a source with a share of 50% makes half a kWh, and gives half its grams. `grams` starts at `0`, and `grams = grams + ...` adds what each source gives. `return grams` gives the sum back. Replace the `...` with the grams that one source adds: its share as a fraction, times its grams per kWh.

        The check calls `intensity([("coal", 60, 820), ("gas", 40, 490)])`, which should give `688`. Then `intensity([("wind", 50, 11), ("solar", 50, 48)])`, which should give `29.5`. Then more cases, with `C.WORLD`, `C.EU` and a mix of one source, among them.
        """),
        L.task("Make `intensity` add up the grams of every source."),
    ])
    return


@app.cell(hide_code=True)
def exercise_intensity():
    box_intensity = L.code_box("intensity", lines=6)
    box_intensity
    return (box_intensity,)


@app.cell(hide_code=True)
def check_intensity(box_intensity):
    result_intensity = L.check("intensity", box_intensity.value)
    result_intensity
    return (result_intensity,)


@app.cell(hide_code=True)
def hints_intensity():
    L.hints(
        "intensity",
        [
            "`share` is the share of a source in percent, and `per_kwh` its grams of CO2 per kWh. `grams` adds up what every source gives. A share of 34.4 percent is 0.344 of each kWh: `/` divides and `*` multiplies. How many grams does one source add?",
            "Check by hand: in `intensity([(\"coal\", 60, 820), (\"gas\", 40, 490)])`, coal adds 0.6 times 820, which is 492 grams, and gas 0.4 times 490, which is 196, together 688. A hidden case is a mix of coal alone, at 100%: it should give `820`.",
            "`        grams = grams + share / ___ * per_kwh`",
        ],
        why="`share / 100 * per_kwh` turns the share in percent into a fraction of each kWh and multiplies it by the grams of the source, so `grams` adds up the CO2 of every source for one kWh of the mix.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Where should it stand?

    A firm plans a data center that will take 100 million kWh of electricity a year from the grid. It can build in a region whose grid emits 400 grams of CO2 per kWh, or in one whose grid emits 30 grams, with the same computers and the same PUE.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does the choice of place do to the CO2 of its electricity each year?",
        options={
            "nothing": "Nothing, as the kWh are the same",
            "right": "About 40,000 against 3,000 tons of CO2 a year",
            "small": "About 400 against 30 tons",
            "servers": "Less than better servers would save, as the computers use most of the power anyway",
        },
        correct="right",
        why={
            "right": "Right: 100 million kWh times 400 grams is 40,000 tons of CO2, and times 30 grams 3,000 tons, so the same computers bring more than thirteen times as much CO2 on the first grid. What else would you weigh before choosing the place, such as the water?",
            "nothing": "The kWh are the same, but each kWh brings the grams of its grid: 400 in one place and 30 in the other. How many tons is that for 100 million kWh?",
            "small": "100 million kWh times 400 grams is 40 billion grams, and a ton is a million grams. How many tons is that?",
            "servers": "Better servers save a part of the kWh, but the grid decides the grams of every kWh that is left, here 400 against 30. How many tons does each place give?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), you measured with the Herfindahl index how few firms hold compute; here, you saw the same in minerals, as China refines 95% of the gallium, an index of at least 9,025. In [Power and cooling: the data center](/course/open/sys-data-centers?lang=en), you worked out what one run asks from the grid and from the water supply; here, your `per_year` and `share_in` scaled that up to all data centers: 14.7% more electricity each year, and a share that rises from 1.5% to about 2.7% by 2030. Your `intensity` showed that the place decides the CO2: about 399 grams per kWh on the world's grid, and about 172 on the grid of the EU. Next on the route of this domain comes *Who bears the cost? Local impact, reporting and AI for sustainability*: where these costs land, and who pays them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_intensity, result_per_year, result_share_in):
    L.wrap_up(result_per_year, result_share_in, result_intensity, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
