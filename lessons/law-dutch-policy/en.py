# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-policy. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-policy", "en")
    C = L.checks   # per_year, gap and first_year, the numbers of CBS, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_register():
    quick_register = L.choice(
        "quick-register",
        question="By the guide of May 2025, which algorithms must be placed in the Dutch Algorithm Register in any case?",
        options={
            "all": "Every algorithm that a government body uses",
            "right": "High-risk AI systems as the AI Act defines them",
            "none": "None: publishing is a free choice for every kind",
            "investigation": "Algorithms for investigation and enforcement, since these decide the most about people",
        },
        correct="right",
        why={
            "right": "Right: category A, the high-risk AI systems as the AI Act defines them, must be placed in the register in any case, and the guide asks for the impactful algorithms too. Who chooses the category of a description?",
            "all": "The guide asks for the high-risk AI systems and the impactful algorithms, and for other algorithms only when there is a reason, such as public debate. Which category must go in, in any case? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
            "none": "No field is required by law yet, but the guide names one category that must be placed in the register in any case. Which one? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
            "investigation": "Investigation, enforcement, defense and intelligence are category D, the exceptions, which may be published partly or not at all. Which category must go in, in any case? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
        },
    )
    quick_register
    return (quick_register,)


@app.cell(hide_code=True)
def quick_check_mean():
    quick_mean = L.choice(
        "quick-mean",
        question="A table `df` has a column `\"risks\"`, with `1` where a field is filled in and `0` where it is empty. What does `df[\"risks\"].mean()` give?",
        options={
            "count": "The number of filled fields",
            "right": "The share of the rows with a filled field",
            "half": "Always 0.5, halfway between 0 and 1",
            "empty": "The share of the rows with an empty field, since an empty field is what the mean counts",
        },
        correct="right",
        why={
            "right": "Right: the mean adds up the 1s and divides by the number of rows, so it gives the share of filled fields, such as about `0.92` for the risks in the register. How do you get the share of empty fields from it?",
            "count": "That is what `.sum()` gives, the number of 1s; `.mean()` divides that number by the number of rows. What does that give? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
            "half": "The mean depends on how many 1s the column holds: it is 0.5 only when half of the fields are filled in. What does the mean add up and divide? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
            "empty": "An empty field is a 0, and a 0 adds nothing to the sum; the mean counts the 1s. Which share does it give, then? See [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en).",
        },
    )
    quick_mean
    return (quick_mean,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A government does more with AI than use it: it funds research, builds its own models, writes a vision, and listens to advisers who warn about the risks. In [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en), you counted what Dutch government bodies write about their own algorithms. This lesson zooms out: how does the Dutch government steer AI as a whole, and who shapes the public debate about it? In 2021, the WRR, the council that advises the Dutch government on long-term policy, called AI a system technology, like the steam engine and electricity: a technology that changes all of society, over decades. How far it has spread shows in numbers. In this lesson, you read numbers of CBS, Statistics Netherlands, on how many companies use AI, and write functions that give how fast a share grew per year, how far large and small companies lie apart, and the first year in which a share reached a level.

    **An everyday example.** Electricity did not reach every home at once. Factories and city streets came first, and almost every home decades later; along the way came power lines, plugs, safety rules and electricians. Whether a new technology really spreads shows in who uses it, and how fast that number grows.
    """)
    return


@app.cell(hide_code=True)
def predict_companies():
    guess_companies = L.guess(
        "companies",
        question="By CBS, what share of the Dutch companies with 10 or more employees used AI in 2025? Answer before you read on.",
        options={
            "right": "About a third",
            "tenth": "About one in ten",
            "half": "About half",
            "most": "About nine in ten: almost every company uses a chatbot by now",
        },
        reveal="**About a third**: 33%, by the provisional number of CBS. In 2021, it was 13.1%, so the share grew by 19.9 percentage points in four years. CBS counts a company as a user when it used at least one of seven AI technologies. In Exercise 1, you work out how fast such a share grows per year, and in Exercise 3, the first year in which it reached a level.",
    )
    guess_companies
    return (guess_companies,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A system technology.** In its report Opgave AI, Mission AI in English, of 11 November 2021, the WRR, the Scientific Council for Government Policy, called AI a system technology, comparable to the steam engine, electricity, the combustion engine and the computer. Such a technology works in many domains, so it ends up everywhere; it keeps improving at lower cost; and together with other technologies, it drives more innovation. The term stresses that technology and society change together: it takes decades, and new rules, skills and institutions, before a system technology works well in a society. The WRR named five tasks for that, in no fixed order, as the picture shows, and gave eleven recommendations, among them algorithm registers, to help the public grow "ai wisdom", and a coordination center for AI within the government.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the government did.** In April 2021, the National Growth Fund awarded 276 million euros, with conditions, to the first phase of AiNed, the program of the Netherlands AI Coalition (NL AIC), a public-private partnership of more than 250 participants. In November 2023, GPT-NL started: TNO, the Netherlands Forensic Institute (NFI) and SURF build an open Dutch language model, with 13.5 million euros from the Ministry of Economic Affairs (EZK). It is trained only on data whose owners gave explicit permission, such as the archives of Dutch news publishers and the news agency ANP, and data owners are paid. Since late February 2026, five organizations test a first version; its weights are not fully open, and private users cannot use it yet. On 18 January 2024, State Secretary Van Huffelen, with the ministers Adriaansens (EZK) and Dijkgraaf (Education, OCW), presented the government-wide vision on generative AI: it should be developed and used safely, fairly, in the service of human wellbeing and autonomy, and for sustainability and prosperity, along six lines of action, such as law and regulation, knowledge and skills, the government experimenting safely itself, and strong supervision. On 27 June 2025, the government committed 200 million euros to an AI factory in Groningen, if the European co-financing is granted: 70 million from the state, 60 million from the region and 70 million from Europe, for a place to build and test AI, store data safely and use a supercomputer.
        """),
        mo.md(r"""
        **The debate.** The Rathenau Institute, which studies how science and technology affect society, made a scan of generative AI at the request of the Ministry of the Interior (BZK), in Dutch in December 2023 and in English in March 2024. By the scan, generative AI amplifies known risks of digitization and adds new ones, such as easier disinformation, harder data protection, little transparency, and more influence of a few large tech companies; current and planned policy may not be enough. Among its five options for the government: make it possible to take harmful applications off the market, and encourage a public debate on whether these systems are desirable at all.
        """),
        mo.md(r"""
        **The numbers.** `C.COMPANIES` holds, for each year from 2021 to 2025, the share in percent of the Dutch companies with 10 or more employees that used AI, by CBS; the years from 2022 on are provisional. `C.SIZES` holds, for each size of company, a dict of the years 2023 to 2025 with the share of companies that used AI, among the companies with 2 or more employed persons: `"2-9"`, `"10-49"`, `"50-249"` and `"250+"` employed persons. The two series count different companies, so they cannot be mixed: in 2025, 33% of the companies with 10 or more employees used AI, and 17% of all companies with 2 or more employed persons.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **system technology** | SIS-tum tek-NOL-uh-jee | a technology that, like the steam engine, electricity and the computer, ends up in many domains, keeps improving, and drives more innovation together with other technologies, so that society and the technology change each other over decades; the WRR's term for AI | `per_year(shares)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026. Plans and budgets are dated: the 200 million euros for the AI factory depend on the European co-financing, the factory was planned to be in use in 2026, and the course could not check whether it is. A vision says what a government wants, not what it has done."),
        L.watch_out("The two series of CBS count different companies: `C.COMPANIES` the companies with 10 or more employees, `C.SIZES` the companies with 2 or more employed persons, and many numbers are provisional. A share that grows says how many companies use AI, not how much they use it, or how well it works for them."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read a claim about AI policy, as the course simplifies it:

    1. Who makes the claim: the government, an adviser such as the WRR, a research institute such as the Rathenau Institute, or a company?
    2. When was it made, and is it a plan, a budget or a result?
    3. Which of the five tasks of the WRR does it touch?
    4. Which numbers back it up, and who counted them, and how?
    5. Who pays, and under which conditions?
    6. Who takes part in the debate, and who is missing from it?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.COMPANIES` holds the shares of the companies with 10 or more employees, per year, and `C.SIZES` the shares per size of company. The cell shows `C.COMPANIES`, its first and its last year, its growth from 2021 to 2025, and the shares of the largest and the smallest companies of `C.SIZES` in 2025. Run the cell.
    """)
    return


@app.cell
def example_companies():
    print(C.COMPANIES)
    print(min(C.COMPANIES), max(C.COMPANIES))
    print(round(C.COMPANIES[2025] - C.COMPANIES[2021], 1))
    print(C.SIZES["250+"][2025], C.SIZES["2-9"][2025])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `min` and `max` of a dict look at its keys, here the years: `2021` and `2025`. From 2021 to 2025, the share grew by `19.9` percentage points: a percentage point is the difference between two percentages, so from 13.1% to 33.0% is 19.9 points, not 19.9%. In 2023, the share went down for a year, from 15.8% to 14.0%. The last line gives `66` and `14`: in 2025, 66% of the companies with 250 or more employed persons used AI, and 14% of the companies with 2 to 9. In Exercise 1, `per_year` gives how many points a share grew per year on average; in Exercise 2, `gap` gives how far the largest share of a year lies above the smallest; in Exercise 3, `first_year` gives the first year in which a share reached a level.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_per_year():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How fast does a share grow?

        `per_year(shares)` gives how many percentage points a share grew per year on average, from its first year to its last. `shares` is a dict of years and shares, such as `C.COMPANIES`. The start code already sets `first`, the first year, with `min(shares)`, and `last`, the last year, with `max(shares)`. Replace the `...` with the growth from the first year to the last, divided by the number of years between them.

        The check calls `per_year(C.COMPANIES)`, which should give `4.975`. Then `per_year(C.SIZES["250+"])`, which should give `12.0`. Then more cases, with the other sizes and a series that skips a year among them.
        """),
        L.task("Make `per_year` give the growth of `shares` per year, from `first` to `last`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_year():
    box_per_year = L.code_box("per_year", lines=5)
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
            "`shares[first]` gives the share of the first year, and `shares[last]` the share of the last year; the growth is the last share minus the first. How many years lie between `first` and `last`?",
            "Check by hand with `C.COMPANIES`: the share went from 13.1 in 2021 to 33.0 in 2025, a growth of 19.9 points in 4 years, and `19.9 / 4` is `4.975`. So the check expects `4.975`.",
            "`    return (shares[___] - shares[___]) / (___ - ___)`",
        ],
        why="`(shares[last] - shares[first]) / (last - first)` takes the growth from the first year to the last, and divides it by the number of years between them. In the cases that the check shows first, no year is missing, so dividing by `len(shares) - 1` only shows up as wrong in the other cases, such as a series with every other year.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far apart are large and small companies?

        `gap(sizes, year)` gives, for one year, how many percentage points the largest share lies above the smallest. `sizes` is a dict like `C.SIZES`, of sizes with their shares per year, and `year` is one of the years. The start code goes through each `size` in `sizes` with a for-loop, and adds `sizes[size][year]`, the share of that size in `year`, to the list `shares` with `append`. Replace the `...` with the largest share in `shares` minus the smallest.

        The check calls `gap(C.SIZES, 2025)`, which should give `52`. Then `gap(C.SIZES, 2023)`, which should give `35`. Then more cases, with the year 2024 and sizes in another order among them.
        """),
        L.task("Make `gap` give the largest share in `shares` minus the smallest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=6)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`max` gives the largest value of a list, and `min` the smallest. The list `shares` holds the shares of `year`, one for each `size` in `sizes`: which two of them do you need?",
            "Check by hand with `C.SIZES` in 2025: the shares are 14, 27, 45 and 66, so the largest is 66, the smallest is 14, and the gap is `66 - 14`, which is `52`. So the check expects `52`.",
            "`    return ___(shares) - ___(shares)`",
        ],
        why="`max(shares) - min(shares)` takes the largest share of the year and subtracts the smallest. In the cases that the check shows first, the sizes run from small to large, so `shares[-1] - shares[0]` only shows up as wrong in the other cases, such as sizes in another order.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. When did a share reach a level?

        `first_year(shares, level)` gives the first year in which a share was at least `level` percent, or `None` when it never was. `shares` is a dict of years and shares, such as `C.COMPANIES`, and `level` is a number. The start code goes through each `year` of `sorted(shares)`, the years from early to late, and gives back the first `year` for which the condition holds; after the for-loop, it gives back `None`. Replace the `...` with a condition that is `True` when the share of `year` is at least `level`.

        The check calls `first_year(C.COMPANIES, 20)`, which should give `2024`. Then `first_year(C.SIZES["50-249"], 40)`, which should give `2025`. Then more cases, with a level that no year reaches and a share exactly at the level among them.
        """),
        L.task("Make the condition of `first_year` hold when the share of `year` is at least `level`."),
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
            "`shares[year]` gives the share of `year`. Which comparison is `True` when that share is larger than `level`, and when it equals `level`?",
            "Check by hand with `C.COMPANIES` and the level 20: the shares are 13.1 in 2021, 15.8 in 2022 and 14.0 in 2023, all below 20, and 22.7 in 2024, the first that is at least 20. So the check expects `2024`.",
            "`        if shares[___] ___ ___:`",
        ],
        why="`shares[year] >= level` is `True` when the share of `year` is at least `level`. In the cases that the check shows first, no share is exactly at the level, so `>` only shows up as wrong in the other cases, such as the level 7 for the companies with 2 to 9 employed persons.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Large and small companies

    In 2025, by CBS, 66% of the companies with 250 or more employed persons used AI, and 14% of the companies with 2 to 9.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="What do these two numbers of CBS tell you?",
        options={
            "better": "That AI works better in large companies",
            "right": "That large companies use AI more often; the numbers do not say why",
            "catch_up": "That the small companies will catch up within a few years",
            "cause": "That using AI makes a company grow, since the companies that use it most are the largest ones",
        },
        correct="right",
        why={
            "right": "Right: a share says how many companies use AI, not why. Large companies may have more money, more data or more people with the skills, and a share says nothing about how well AI works for them. Which question would you ask to find out why?",
            "better": "The numbers count which companies use AI, not how well it works for them. What do they show, then?",
            "catch_up": "The numbers show the past, up to 2025, and in those years the gap grew, from 35 points in 2023 to 52 in 2025. What do they show for sure?",
            "cause": "The numbers do not show what comes first: large companies may use AI more often because they are large. What do they show for sure?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The Dutch algorithm register](/course/open/law-algorithm-register?lang=en), you counted what Dutch government bodies write about their own algorithms; here, you zoomed out to how the government steers AI as a whole. The WRR called AI a system technology, with five tasks for society; the government funded AiNed, GPT-NL and an AI factory, and wrote a vision on generative AI; and the Rathenau Institute warned that policy may not be enough. By your `per_year`, the share of the companies with 10 or more employees that use AI grew by almost 5 points per year, from 13.1% in 2021 to 33% in 2025. By your `gap`, the largest and the smallest companies lay 52 points apart in 2025, up from 35 in 2023. By your `first_year`, that share first reached 20% in 2024, and 30% in 2025. In *Who supervises algorithms in the Netherlands*, you see who checks that the rules for algorithms are kept.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_first_year, result_gap, result_per_year):
    L.wrap_up(result_per_year, result_gap, result_first_year, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
