# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-who-bears-the-cost. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-who-bears-the-cost", "en")
    C = L.checks   # first_year, covered and net, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grams():
    quick_grams = L.choice(
        "quick-grams",
        question="A data center takes 10 million kWh a year from a grid that emits 200 grams of CO2 per kWh, as the Dutch grid did in 2024. How much CO2 does its electricity bring each year?",
        options={
            "low": "200 tons, the grams of the grid",
            "right": "2,000 tons: 10 million kWh times 200 grams",
            "high": "20,000 tons",
            "none": "None, if the firm buys as much renewable power elsewhere as it uses, as many large tech firms do",
        },
        correct="right",
        why={
            "right": "Right: 10 million kWh times 200 grams is 2 billion grams, and a ton is a million grams, so 2,000 tons. Who feels that CO2, and who feels the grid and the water of the data center itself?",
            "low": "The grams count for each kWh, and the data center takes 10 million of them. How many tons is 10 million times 200 grams? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
            "high": "10 million kWh times 200 grams is 2 billion grams, and a ton is a million grams. How many tons is that? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
            "none": "Power bought elsewhere does not change the grams of the grid the data center takes its electricity from. What does that grid give for 10 million kWh at 200 grams? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
        },
    )
    quick_grams
    return (quick_grams,)


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="Data centers use 1.5% of the world's electricity. Their electricity grows 15% a year, and the world's 4% a year. What happens to their share?",
        options={
            "points": "It rises by 11 percentage points a year",
            "right": "It rises, by about 10.6% of itself each year",
            "same": "It stays 1.5%",
            "falls": "It falls, as the world's electricity is far larger than that of data centers",
        },
        correct="right",
        why={
            "right": "Right: each year the share is multiplied by 1.15 and divided by 1.04, about 1.106, so 1.5% becomes about 1.66% after a year. Where would that growth be felt most?",
            "points": "A share grows by a factor, not by the difference of the rates in points: 1.5% times 1.15, divided by 1.04. What is that factor? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
            "same": "The share stays the same only when both grow at the same rate. What happens when data centers grow faster? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
            "falls": "The size of the whole does not decide, the two rates do: the share is multiplied by 1.15 and divided by 1.04. Which of the two is larger? See [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en), you counted what all the world's data centers ask: 415 TWh of electricity in 2024, about 1.5% of the world's, CO2 that depends on the grid where they stand, billions of liters of water, and minerals such as gallium. A share of the world says little about one place, though. This lesson asks where those costs land, and who bears them. Why does one small country carry a large part of the burden? How does the EU make data centers and AI models say how much energy and water they use? And can AI save more CO2 elsewhere than it costs itself? Then you work out in code in which year data centers first used a given share of a country's electricity, which share of the electricity a duty to report sees, and the net effect of AI on CO2.

    **An everyday example.** A new highway runs past a village. Drivers from all over the country use it and save time. The noise, the land it takes and the jams at the exit belong to the village. Whether the road is worth it depends on whom you ask, and on whether anyone measures the noise. A large data center works the same way: its users are everywhere, while its grid, its water and its land are local.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_local = L.guess(
        "local-share",
        question="Which share of Ireland's metered electricity did data centers use in 2024? Answer before you read on.",
        options={
            "world": "About 2%, close to the world's 1.5%",
            "some": "About 7%",
            "right": "About 22%",
            "half": "About 45%, nearly half",
        },
        reveal="**About 22%.** By the CSO, the statistics office of Ireland, data centers used 22% of the country's metered electricity in 2024, up from 5% in 2015: more than all urban households together, at 18%. Worldwide, data centers use about 1.5% of all electricity. Below, you read why, and who bears it.",
    )
    guess_local
    return (guess_local,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Where the burden lands.** What follows is the state in December 2026. Data centers cluster where land, a strong grid, fast connections and a cool climate come together, and Ireland is the clearest case in Europe. By the CSO, the statistics office of Ireland: "The percentage share of metered electricity consumption used by data centres rose to 22% in 2024 from 5% in 2015". In GWh, a million kWh each, that is 6,969 of the 31,903 GWh that all metered customers used, 5.6 times what data centers used in 2015. And: "In 2024, urban households accounted for 18% and rural households for 10% of total metered electricity consumption". Data centers used more than all the homes in Irish towns and cities together. By the Irish Examiner, the share rose to 23% in 2025. Of all the extra electricity Ireland used from 2015 to 2024, 7,303 GWh, data centers took 5,731 GWh: 78.5%. Their users are all over Europe and the world; the grid, the water and the land they take are Irish. Where a grid is near its limit, a new data center competes with new homes and firms for the same connection, and a stronger grid is usually paid for through the bills of everyone connected to it.

        **Energy reporting.** **Energy reporting** is the duty to measure and publish how much energy and water a data center or an AI model uses, so that others can check, compare and plan. In the EU, the Energy Efficiency Directive of 2023 brought such a duty for data centers with an "installed information technology (IT) power demand of at least 500 kW", as the government of Ireland explains: "The first reporting period was due by 15 September 2024 and covers the 2023 calendar year." Since then, the operators report by 15 May each year, to a European database. By the law firm CMS, on the rules that fill in the duty: "A total of 24 performance indicators are to be reported", among them the energy, the water, the waste heat that is reused, the share of renewable energy, and derived numbers such as PUE and WUE. And: "The performance indicators collected in this manner are published at European Union level and Member State level." So the public sees totals, not one data center. On 21 September 2026, the European Commission proposed a common rating scheme for data centers above 500 kW: "The first sustainability labels for individual data centres are expected to be displayed in 2027." The EU wants to triple the capacity of its data centers by 2035, so the rule weighs more each year. For AI models themselves, the AI Act asks the provider of a general-purpose AI model to document, among other things, the "known or estimated energy consumption of the model"; where it is unknown, "the energy consumption may be based on information about computational resources used."

        **AI for sustainability.** **AI for sustainability** is the use of AI to cut energy or emissions elsewhere, such as in heating, transport or industry, weighed against the energy and the CO2 of the AI itself. The IEA gives examples. In buildings, "an optimised heating, ventilation and air conditioning control can save around 10% in energy consumption"; in transport, better routes and driving save 5 to 10%. Together, the widespread adoption of existing AI applications "could lead to 1 400 Mt of CO2 emissions reductions in 2035 in the Widespread Adoption Case", where a Mt is a million tons: about four times what the IEA expected all data centers to emit in 2035 in its base case, and three times as much as in a case where AI takes off faster. For now, by the IEA, "Data centres account for around 180 Mt of indirect CO2 emissions today". The IEA adds two warnings. First, "there is currently no momentum that could ensure the widespread adoption" of these applications. Second, a saving need not last: "They could be negated by rebound effects". A rebound is the part of a saving that disappears because the saving itself makes people use more: when self-driving cars make travel easy, people may leave the train for the car, and the energy saved by better driving goes into more driving. AI for sustainability is one side of a scale; the sustainability of AI, its own electricity, water and CO2, is the other.

        **What it means.** Three sums weigh these costs. A share of one country, year by year, shows when data centers became a large user: go through the years and stop at the first share that is at least a level. A duty to report with a limit sees only the data centers at or above it: count the electricity of those that report against the electricity of all. And AI for sustainability counts net: what is saved, minus the part a rebound eats, minus the CO2 of the AI itself.

        **From research to code.** `first_year(rows, level)` goes through the rows of a country, each a year with the GWh of data centers and of all customers, and gives the first year in which data centers used at least `level` percent, or `None` if they never did. `covered(centers, limit)` gives the share, in percent, of the electricity of a region's data centers that comes from data centers with an IT power of at least `limit` kW. `net(saved, rebound, own)` gives what is left of a saving of CO2 after a rebound, minus the CO2 `own` of the AI itself.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the share of data centers in Ireland's metered electricity for each year from 2015 to 2024, worked out from the GWh of the CSO, with the 18% of urban households in 2024 as a dashed line; under it, the 1.5% of the world. In the middle, the EU's duty to report in four lines. At the bottom, in millions of tons of CO2 a year, what AI could save in 2035 if it were widely used, against what data centers emitted in 2024 and are expected to emit in 2035; a dashed bar is a possibility or an expectation.

        **The data in code.** `C.IRELAND` is a list of rows such as `(2024, 6969, 31903)`: a year, the GWh of data centers and the GWh of all metered customers, from 2015 to 2024. `C.CENTERS` holds eight made-up data centers, each a row such as `("A", 60000, 440000)`: a name, the IT power in kW and the electricity of a year in MWh. `C.LIMIT` is `500`, the limit of the duty to report in kW. `C.SAVED` is `1400`, `C.OWN_2024` is `180` and `C.OWN_2035` is `350`, in millions of tons of CO2. `C.WORLD_SHARE` is `1.5`. `C.first_year`, `C.covered` and `C.net` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **energy reporting** | EN-er-jee ri-POR-ting | the duty to measure and publish how much energy and water a data center or an AI model uses, such as the yearly reports of data centers from 500 kW in the EU, and the energy use that the AI Act asks for a general-purpose model | `C.covered(C.CENTERS, C.LIMIT)` |
        | **AI for sustainability** | AY-EYE for suh-stay-nuh-BIL-i-tee | the use of AI to cut energy or emissions elsewhere, such as in heating or transport, weighed against the energy and the CO2 of the AI itself and against a rebound | `C.net(C.SAVED, 0, C.OWN_2035)` |
        """),
        L.watch_out("The numbers are of a moment: this lesson gives the state in December 2026, and the duty to report, the rating scheme and the AI Act are young, so their details can still change."),
        L.watch_out("The CSO prints its shares in whole percent: the 22% of 2024 is 21.84%, and the 18% of 2022 is 17.67%. A rounded share can pass a level that the real share does not."),
        L.watch_out("The 1,400 million tons of the IEA are a possibility, not a forecast: they need a wide adoption, and a rebound can eat a part of them."),
        L.watch_out("Totals per country say little about one data center, and a server room under 500 kW does not report at all."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh who bears the cost of AI:

        1. Find where the data centers stand, and their share of the local grid, not only of the world.
        2. Follow that share year by year, and say when it passed a level that matters, such as all urban homes.
        3. Check which data centers must report, and what the reports show: one data center or only totals.
        4. For a claim that AI saves energy, find the saving, the rebound and the CO2 of the AI itself.
        5. Weigh the net effect, and say who gains and who pays.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    When did data centers become a large user in Ireland, what does a duty to report see, and what is left of what AI could save? The cell shows the first year in which data centers used at least 10% of Ireland's metered electricity, and at least 20%. Then the share of the electricity of the made-up region that a limit of 500 kW sees, and a limit of 10,000 kW. Then the net effect of the 1,400 million tons that AI could save, against the 350 of data centers in 2035, without a rebound and with a rebound of half. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.first_year(C.IRELAND, 10), C.first_year(C.IRELAND, 20))
    print(round(C.covered(C.CENTERS, C.LIMIT), 2), round(C.covered(C.CENTERS, 10000), 2))
    print(round(C.net(C.SAVED, 0, C.OWN_2035)), round(C.net(C.SAVED, 0.5, C.OWN_2035)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `2020 2023`: data centers first used at least a tenth of Ireland's metered electricity in 2020, and at least a fifth in 2023. `99.27 87.57`: in the made-up region, the five data centers of at least 500 kW hold 99.27% of the electricity, and the two of at least 10,000 kW still 87.57%. A duty for large data centers sees nearly all the electricity, though three of the eight data centers never report. `1050 350`: without a rebound, AI could save 1,050 million tons of CO2 more than data centers emit in 2035; if a rebound eats half the saving, 350 are left. In Exercise 1, you write `first_year`; in Exercise 2, `covered`; and in Exercise 3, `net`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The first year past a level

        `first_year(rows, level)` gives the first year in which data centers used at least `level` percent of a country's electricity. `rows` is a list such as `C.IRELAND`, and `for year, dc_gwh, total_gwh in rows:` goes through it, with the `year`, the GWh of data centers, `dc_gwh`, and the GWh of all customers, `total_gwh`. `if ...:` tests the row; when the test holds, `return year` gives that year back at once, and the loop stops. If no row passes, the loop ends, and `return None` says that no year did. In Python, `>=` tests at least. Replace the `...` with the test: the share of data centers in percent, at least `level`.

        The check calls `first_year(C.IRELAND, 10)`, which should give `2020`. Then `first_year(C.IRELAND, 20)`, which should give `2023`. Then more cases, with a level that is never reached and a share of exactly the level, such as `first_year([(2030, 25, 100)], 25)`, among them.
        """),
        L.task("Make `first_year` find the first year at or above the level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_first_year():
    box_first_year = L.code_box("first_year", lines=6)
    box_first_year
    return (box_first_year,)


@app.cell(hide_code=True)
def check_first_year(box_first_year):
    result_first_year = L.check("first_year", box_first_year.value)
    result_first_year
    return (result_first_year,)


@app.cell(hide_code=True)
def hints_first_year():
    L.hints(
        "first_year",
        [
            "`dc_gwh` is the electricity of data centers in a year and `total_gwh` that of all customers, both in GWh; `level` is a percent, such as 20. A share in percent is the part divided by the whole, times 100, and `>=` tests at least. What do you test?",
            "Check by hand: in 2020, Ireland's data centers used 3,028 of 27,056 GWh, and 100 times 3,028 divided by 27,056 is about 11.19, at least 10, while 2019 gave 9.39; so `first_year(C.IRELAND, 10)` gives `2020`. A hidden case is `first_year(C.IRELAND, 22)`: in 2024, the share was 21.84, just under 22, so it should give `None`.",
            "`        if 100 * dc_gwh / ___ >= level:`",
        ],
        why="`100 * dc_gwh / total_gwh >= level` works out the share of data centers in percent for the row and tests whether it is at least the level, so the first row where it holds gives its year.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What a duty to report sees

        `covered(centers, limit)` gives the share, in percent, of the electricity of a region's data centers that a duty to report sees. `centers` is a list such as `C.CENTERS`, and `for name, it_kw, mwh in centers:` goes through it, with the `name` of a data center, its IT power in kW, `it_kw`, and its electricity of a year in MWh, `mwh`. `total` adds up the MWh of all of them, and `reported` only those of the data centers that must report: `reported = reported + mwh` runs only when the test after `if` holds. `return 100 * reported / total` gives the share back. The rule of the EU holds from 500 kW on, so a data center of exactly 500 kW reports too. Replace the `...` with the test: the IT power of the data center, at least `limit`.

        The check calls `covered(C.CENTERS, 500)`, which should give `99.2653`. Then `covered(C.CENTERS, 10000)`, which should give `87.5696`. Then more cases, with a limit of 0 and a data center of exactly the limit, such as `covered([("X", 500, 100), ("Y", 100, 100)], 500)`, among them.
        """),
        L.task("Make `covered` count the electricity of every data center that must report."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=9)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`it_kw` is the IT power of a data center in kW, and `limit` the power from which the duty holds. The rule says at least, so a data center of exactly the limit reports too. Which test holds for a data center at or above the limit?",
            "Check by hand: at 500 kW, A, B, C, D and E report, with 440,000, 150,000, 62,000, 12,000 and 4,800 MWh, together 668,800 of the 673,750 MWh of all eight, 99.27%. A hidden case is `covered([(\"X\", 500, 100), (\"Y\", 100, 100)], 500)`: X has exactly the limit, so it reports, and it should give `50`.",
            "`        if it_kw >= ___:`",
        ],
        why="`it_kw >= limit` lets a data center count when its IT power is at least the limit, so `reported` adds up the electricity of every data center that must report, those of exactly the limit included.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_net():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The net effect

        `net(saved, rebound, own)` weighs AI for sustainability. `saved` is the CO2 that AI saves elsewhere, in millions of tons, `rebound` the share of that saving that a rebound eats, such as `0.5` for half, and `own` the CO2 of the AI itself. With a rebound of 0.5, half of the saving is left; with 0.25, three quarters. `return ...` gives the net effect back: positive when AI saves more than it costs, negative when it costs more. Replace the `...` with what is left of the saving, minus `own`.

        The check calls `net(1400, 0, 350)`, which should give `1050`. Then `net(1400, 0.5, 350)`, which should give `350`. Then more cases, with a rebound so large that the net effect is negative, such as `net(1400, 0.9, 350)`, among them.
        """),
        L.task("Make `net` give the net effect of AI on CO2."),
    ])
    return


@app.cell(hide_code=True)
def exercise_net():
    box_net = L.code_box("net", lines=3)
    box_net
    return (box_net,)


@app.cell(hide_code=True)
def check_net(box_net):
    result_net = L.check("net", box_net.value)
    result_net
    return (result_net,)


@app.cell(hide_code=True)
def hints_net():
    L.hints(
        "net",
        [
            "`saved` is the CO2 that AI saves, `rebound` the share of it that a rebound eats, and `own` the CO2 of the AI itself. If a rebound eats the share `rebound` of the saving, the share `1 - rebound` is left. What is left of `saved`, and what do you take off then?",
            "Check by hand: in `net(1400, 0.5, 350)`, half of 1,400 is left, 700, and 700 minus 350 is 350. A hidden case is `net(1400, 0.9, 350)`: a tenth of 1,400 is left, 140, and 140 minus 350 is -210, so it should give `-210`: AI then costs more CO2 than it saves.",
            "`    return saved * (1 - ___) - own`",
        ],
        why="`saved * (1 - rebound) - own` keeps the part of the saving that the rebound leaves and takes off the CO2 of the AI itself, so the net effect is below zero when AI costs more than it saves.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Who bears it?

    A firm builds a data center in a small country. Its users live all over Europe. It will take a fifth of the country's electricity, while all the world's data centers use about 1.5% of the world's.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which statement about its costs holds?",
        options={
            "spread": "The costs are spread over all its users, wherever they live",
            "right": "Its users are everywhere, but its grid, water and land are local",
            "small": "Little: 1.5% of the world's electricity is too small to matter",
            "green": "None at all, as long as the firm buys green power somewhere else in Europe for every kWh",
        },
        correct="right",
        why={
            "right": "Right: the service travels over the internet to users everywhere, while the grid, the water and the land the data center takes belong to the country and the place where it stands. What could the country ask in return, such as reports of its energy and water?",
            "spread": "The users pay for the service, but the grid it strains, the water it uses and the land it takes stay in one place. Who lives there?",
            "small": "1.5% is the share of the world; here, the data center takes a fifth of one country's electricity. Whose grid feels that?",
            "green": "Green power bought elsewhere can count on paper, but the local grid still carries a fifth of the country's electricity, and the water and the land stay local. Who bears those?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Energy, water and minerals](/course/open/soc-energy-water-minerals?lang=en), you counted what all data centers ask from the world: 415 TWh of electricity in 2024, and CO2, water and minerals that depend on the place. Here, you saw where it lands. Your `first_year` found that data centers used at least a fifth of Ireland's metered electricity from 2023 on, far above their 1.5% of the world. Your `covered` showed that a duty to report from 500 kW sees nearly all the electricity of a region, though not every data center. And your `net` weighed what AI could save against its own CO2 and a rebound: at a rebound of 75%, the 1,400 million tons of the IEA no longer outweigh the 350 of data centers in 2035. Next on the route of this domain comes *AI as a creative tool, and new art forms*: how artists sketch, vary and perform with AI, and which new art forms appear.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_covered, result_first_year, result_net):
    L.wrap_up(result_first_year, result_covered, result_net, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
