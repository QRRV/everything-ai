# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-incidents. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-incidents", "en")
    C = L.checks   # count, deadline and by_source, the registry, the kinds of serious incident, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_index():
    quick_index = L.choice(
        "quick-index",
        question="In the Foundation Model Transparency Index of December 2025, IBM scored 95 of 100. What does that score say?",
        options={
            "safe": "IBM's models are the safest of the 13 companies",
            "right": "IBM discloses 95 of the 100 things the index asks about",
            "correct": "95% of the answers of IBM's models are correct",
            "incidents": "IBM's models caused 5 incidents, one for each point it lost, so that the score counts the harm done after release",
        },
        correct="right",
        why={
            "right": "Right: the index counts what a developer makes public, before and around the release of a model. It says nothing about what goes wrong once people use the model. Who keeps track of that?",
            "safe": "A score counts what a developer discloses. Does it say whether its models are safe? See [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en).",
            "correct": "The index does not test the answers of a model. What does it check? See [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en).",
            "incidents": "The index checks what a developer discloses on 100 indicators. Does it count incidents? See [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en).",
        },
    )
    quick_index
    return (quick_index,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="For the Adelie penguins, `df.groupby(\"species\")[\"body_mass_g\"].count()` gave 151, and `df.groupby(\"species\").size()` gave 152. Why the difference?",
        options={
            "right": "One Adelie has no body mass: `.count()` skips a missing value, and `.size()` counts every row",
            "twice": "`.size()` counts one penguin twice",
            "rounded": "`.count()` rounds the number down",
            "species": "`.size()` also counts a penguin of another species, since a group always holds one row more than its own species",
        },
        correct="right",
        why={
            "right": "Right: `.size()` gives the number of rows in each group, missing values or not. In this lesson, each row of a table is one report: what does `.size()` count then?",
            "twice": "`.size()` counts each row once. What differs between the two? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "rounded": "Both give whole numbers of penguins. What does `.count()` leave out? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "species": "A group holds only the rows with its own value. What does `.count()` leave out? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en), documents told the outside world what a system is meant to do, before and around its release. Once a system is in use, things go wrong that nobody wrote down beforehand. In March 2018, a test vehicle of Uber that drove itself struck and killed a pedestrian in Tempe, Arizona. The investigators of the NTSB found that its system had detected the pedestrian 5.6 seconds before the crash; they put the probable cause with the safety driver, who did not watch the road, and named Uber's weak assessment of safety risks and its weak safety culture as contributing. Aviation has long kept records of its accidents and near misses, so that a mistake made once is not made again. This lesson is about doing the same for AI: databases that collect incidents, the duty of the AI Act to watch a system after release and report serious incidents, and what a count of the reports can and cannot tell you. With [One number per group: groupby](/course/open/data-groupby?lang=en), you count the reports of a made-up registry per year, work out the deadline for a report, and split the counts by who reported.

    **An everyday example.** In a hospital, the staff report not only the mistakes that hurt someone, but the near misses as well: the wrong medicine, caught just before it was given. Each report is small, but together they show where the same mistake keeps nearly happening, so that the hospital can change the step that invites it.
    """)
    return


@app.cell(hide_code=True)
def predict_incidents():
    guess_incidents = L.guess(
        "incidents",
        question="The AI Incident Database collects reports of harm in which AI systems were involved. For 2024, it held 233 incidents, a record at the time. How many did the AI Index of 2026 give for 2025? Answer before you read on.",
        options={
            "fewer": "About 150",
            "same": "About 230",
            "right": "362",
            "all": "More than 10,000, since every wrong answer of a chatbot counts as an incident",
        },
        reveal="**362.** \"Documented AI incidents continued to rise, with the AI Incident Database recording 362 in 2025, up from 233 in 2024.\" Is AI going wrong more often, or are more people watching? An editor of the database says the attention plays a part. In Exercise 1, you count the reports of a made-up registry per year.",
    )
    guess_incidents
    return (guess_incidents,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **AI incident.** An AI incident is an event in which an AI system is involved in harm, or nearly in harm. The AI Incident Database, introduced in November 2020 by Sean McGregor through the Partnership on AI, defines one as "An alleged harm or near harm event to people, property, or the environment where an AI system is implicated." It "is inspired by, and combines the strengths of, similar databases in aviation and computer security." Anyone can submit a report, such as a news article; editors check each submission and join the reports about one event into one incident. On 3 December 2026, the newest incident had number 1858; incident 4 is the crash in Tempe. The idea behind it, in McGregor's words: "Avoiding repeated AI failures requires making past failures known."

        **Incidents and hazards.** Since November 2023, the OECD has run its own monitor, which reads "reputable international news outlets" by itself: language models sort each news item into an incident, a hazard, or neither, on average 30 incidents and hazards a day. In an incident, an AI system directly or indirectly leads to harm: to health, to critical infrastructure, to human rights or other duties under the law, or to property, communities or the environment. A hazard is an event that "could plausibly lead to an AI incident": the near miss of aviation.

        **Post-market monitoring.** The AI Act does not wait for the news. Article 72 asks every provider of a high-risk AI system to set up a post-market monitoring system, in proportion to the system and its risks, that "actively and systematically" collects and analyzes data on how the system performs once it is in use. The plan for that monitoring is part of the technical documentation of the system.

        **Reporting serious incidents.** Article 73 asks the provider to report each serious incident to the market surveillance authority of the Member State where it happened. A serious incident directly or indirectly leads to the death of a person or serious harm to someone's health, a serious and irreversible disruption of critical infrastructure, an infringement of EU rules that protect fundamental rights, or serious harm to property or the environment. The provider reports as soon as it has established a link between the system and the incident, or a reasonable likelihood of one, and at the latest 15 days after it becomes aware of the incident. Two kinds are urgent: after a serious disruption of critical infrastructure, and after a widespread infringement, one that harms people in several Member States at once, the deadline is two days. After a death, it is 10 days. A first report may be incomplete, with a complete one after it. Providers of general-purpose AI models with systemic risk report serious incidents to the AI Office "without undue delay". In September 2025, the Commission put out draft guidance and a form for these reports, for comment. After a change of the AI Act in July 2026, the rules on which systems count as high-risk apply from 2 December 2027 for most of them, and from 2 August 2028 for those in products such as machines and medical devices.

        **Counting incidents.** A count per year shows a trend, and it shows who reports. The AI Index counts the incidents of the AI Incident Database: 233 in 2024, "a record high and a 56.4% increase over 2023.", and 362 in 2025. Its authors warn that the coverage is "skewed toward English-language media and high-visibility incidents". Daniel Atherton, an editor of the database, told TIME in January 2026 that the rise "is, in part, a reflection of increased media scrutiny of the technology". So a rise can mean more harm, more attention, or both, and a count split by source shows where the rise comes from.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The loop by which incidents teach. A system is in use; something goes wrong, or nearly wrong; someone reports it, to an authority or to a database; the report is analyzed, to find what went wrong and why; and that leads to a change, such as a fix, a new rule or a warning, which goes back into the system in use. Under the loop: counting the reports shows a trend, and it shows who reports.

        **The data in code.** `C.REPORTS` is a made-up registry of 80 reports: a pandas table with a row for each report and three columns. `"year"` runs from 2019 to 2025; `"sector"` is where it happened, such as `"health"`; `"source"` is who sent the report: `"news"`, `"company"` or `"user"`. `C.YEARS` is the list of the years and `C.SOURCES` the list of the three sources. `C.KINDS` is the list of the six kinds of serious incident the lesson uses, after Article 73: `["death", "harm to health", "critical infrastructure", "fundamental rights", "widespread infringement", "property or environment"]`, and `C.URGENT` the two urgent ones: `["critical infrastructure", "widespread infringement"]`. The registry and its numbers are made up by the course; its shape follows the AI Incident Database, which leans on the news.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI incident** | AY-EYE IN-si-dent | an event in which an AI system is involved in harm, or nearly in harm, to people, property or the environment | `C.REPORTS` |
        | **post-market monitoring** | POHST-mar-kit MON-i-ter-ing | watching how a system performs once it is in use, which the AI Act asks of every provider of a high-risk AI system | `C.YEARS` |
        | **serious incident** | SEER-ee-us IN-si-dent | under the AI Act, an incident that leads to a death, serious harm to health, a serious disruption of critical infrastructure, an infringement of fundamental rights, or serious harm to property or the environment | `C.KINDS` |
        | **hazard** | HAZ-erd | for the OECD, an event that could plausibly lead to an AI incident | |
        | `df.groupby(c).size()` | | the number of rows in each group of the column `c`, missing values or not | `C.REPORTS.groupby("source").size()` |
        | `df[df[c] == v]` | | the rows of `df` whose column `c` is `v` | `C.REPORTS[C.REPORTS["source"] == "user"]` |
        | `x in a_list` | | `True` when `x` is one of the items of `a_list` | `"death" in C.URGENT` gives `False` |
        """),
        L.watch_out("This lesson is not legal advice. The duties of the AI Act are summarized here as the course read the consolidated text of 27 July 2026, on 3 December 2026. The registry in the exercises is made up by the course, and simplified: the real deadlines run from the day the provider, or the deployer, becomes aware of the incident."),
        L.watch_out("A count of reports is not a count of incidents. A database holds what someone noticed and reported, mostly in English-language news, so a rising trend can mean more harm, more attention, or both. And the numbers keep changing as late reports come in: \"The number of AI incidents is continually updated, including for previous years.\""),
        L.watch_out("Report the near misses too. A harm that nearly happened costs nothing and teaches the same lesson, and the AI Incident Database asks: \"When in doubt of whether an event qualifies as an incident, please submit it!\""),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To learn from incidents with an AI system:

    1. Before release, write down what you will watch once the system is in use: which data, which signs of harm, and who looks at them.
    2. Collect reports from every source: your own monitoring, the users, the news, and the people affected; near misses too.
    3. When something serious happens, decide its kind and its deadline, and report in time, with an incomplete first report if need be.
    4. Look for the cause in the system and the organization, not only in the person who was there at the time, and change the system, the rule or the warning.
    5. Count the reports per year and per source, and ask each time what the count shows: more harm, or more reporting.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the registry of the lesson? The cell counts the reports, shows the first three, counts the reports per source, keeps the reports of the users, and asks two kinds whether they are urgent. Run the cell.
    """)
    return


@app.cell
def example_reports():
    print(len(C.REPORTS))
    print(C.REPORTS.head(3))
    print(C.REPORTS.groupby("source").size())
    users = C.REPORTS[C.REPORTS["source"] == "user"]
    print(len(users), users["year"].min())
    print("death" in C.URGENT, "widespread infringement" in C.URGENT)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The registry holds 80 reports. The first three are from 2019: one from the news, in transport, and two from companies, in health and finance. `C.REPORTS.groupby("source").size()` gives 21 reports from companies, 40 from the news and 19 from users, in the order of the names. `C.REPORTS["source"] == "user"` gives `True` or `False` for each row, and `C.REPORTS[...]` with that between the square brackets keeps the 19 rows of the users; the earliest is from 2020, so no user reported anything in 2019. `"death" in C.URGENT` gives `False`, and `"widespread infringement" in C.URGENT` gives `True`. In Exercise 1, `count` counts the reports per group of any column; in Exercise 2, `deadline` gives the most days a provider has to report a serious incident of one kind; in Exercise 3, `by_source` counts the reports of one source per year.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Reports per year

        `count(reports, column)` gives the number of reports in each group of a column: a pandas Series with a number for each value of the column. `reports` is a table like `C.REPORTS`, and `column` the name of one of its columns, such as `"year"`. Replace the `...` with the number of rows of `reports` in each group of `column`.

        The check calls `count(C.REPORTS, "year")`, which should give, per year, `{2019: 3, 2020: 4, 2021: 6, 2022: 8, 2023: 12, 2024: 20, 2025: 27}`. Then `count(C.REPORTS.head(10), "year")`, which should give `{2019: 3, 2020: 4, 2021: 3}`. Then more cases, with a count per source, a count per sector, and the last rows of the registry among them.
        """),
        L.task("Make the function count the rows of each group of the column."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=3)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "`reports.groupby(column)` splits the rows into groups, one for each value in the column. The quick check showed `.size()` and `.count()`: which of the two counts every row of each group?",
            "Check by hand with `count(C.REPORTS, \"year\")`: in 2019, the news sent 1 report, the companies 2 and the users none, so 2019 has 3 rows. So the check expects 3 for 2019.",
            "`    return reports.groupby(column).___()`",
        ],
        why="`reports.groupby(column).size()` gives the number of rows in each group of the column, missing values or not. The check first shows cases that count by year, so a function that always groups by `\"year\"` goes wrong in the other cases, such as `count(C.REPORTS, \"source\")`, which should give `{\"company\": 21, \"news\": 40, \"user\": 19}`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_deadline():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The deadline for a report

        `deadline(kind, urgent)` gives the most days a provider has to report a serious incident of one kind: 10 for a death, 2 for a kind in the list `urgent`, and 15 for any other kind. `kind` is one of the kinds, such as `"harm to health"`, and `urgent` a list like `C.URGENT`. The function first returns 10 for a death; when the condition after the second `if` holds, it returns 2, and otherwise 15. Replace the `...` with a condition: `kind` is in `urgent`.

        The check calls `deadline("critical infrastructure", C.URGENT)`, which should give `2`. Then `deadline("harm to health", C.URGENT)`, which should give `15`. Then more cases, with a widespread infringement, a death, and a list with other urgent kinds among them.
        """),
        L.task("Make the condition hold for a kind in the list of urgent kinds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_deadline():
    box_deadline = L.code_box("deadline", lines=7)
    box_deadline
    return (box_deadline,)


@app.cell(hide_code=True)
def check_deadline(box_deadline):
    result_deadline = L.check("deadline", box_deadline.value)
    result_deadline
    return (result_deadline,)


@app.cell(hide_code=True)
def hints_deadline():
    L.hints(
        "deadline",
        [
            "`urgent` is a list, and `kind` one kind. Which word asks whether a value is one of the items of a list?",
            "Check by hand with `deadline(\"critical infrastructure\", C.URGENT)`: the kind is not a death, and it is one of the two items of `C.URGENT`, so the function should stop at `return 2`.",
            "`    if kind ___ urgent:`",
        ],
        why="`kind in urgent` holds for a kind in the list of urgent kinds, whatever the list holds. The check first shows cases in which critical infrastructure is the urgent kind, so a function with `kind == \"critical infrastructure\"` goes wrong in the other cases, such as `deadline(\"widespread infringement\", C.URGENT)`, which should give `2`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_by_source():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Reports per source

        `by_source(reports, source)` gives the number of reports of one source in each year. `reports` is a table like `C.REPORTS`, and `source` one of the sources, such as `"user"`. `chosen` keeps the rows of `reports` for which the condition between the square brackets holds, and `chosen.groupby("year").size()` counts them per year. Replace the `...` with a condition: the column `"source"` of `reports` is `source`.

        The check calls `by_source(C.REPORTS, "news")`, which should give, per year, `{2019: 1, 2020: 1, 2021: 2, 2022: 3, 2023: 6, 2024: 11, 2025: 16}`. Then `by_source(C.REPORTS.head(10), "news")`, which should give `{2019: 1, 2020: 1, 2021: 2}`. Then more cases, with the companies, the users, and the last rows of the registry among them.
        """),
        L.task("Make the condition hold for the rows whose source is the one asked for."),
    ])
    return


@app.cell(hide_code=True)
def exercise_by_source():
    box_by_source = L.code_box("by_source", lines=4)
    box_by_source
    return (box_by_source,)


@app.cell(hide_code=True)
def check_by_source(box_by_source):
    result_by_source = L.check("by_source", box_by_source.value)
    result_by_source
    return (result_by_source,)


@app.cell(hide_code=True)
def hints_by_source():
    L.hints(
        "by_source",
        [
            "`reports[\"source\"]` is the column with the source of each report, and `reports[...]` with a column of `True` and `False` between the square brackets keeps the rows with `True`, which go into `chosen`. Which sign asks whether each value of the column equals `source`?",
            "Check by hand with `by_source(C.REPORTS, \"news\")`: the news sent 1 report in 2019 and 16 in 2025. So the check expects 1 for 2019 and 16 for 2025.",
            "`    chosen = reports[reports[\"source\"] ___ source]`",
        ],
        why="`reports[reports[\"source\"] == source]` keeps the reports of one source, and `groupby(\"year\").size()` counts them per year. The check first shows cases for the news, so a function that always keeps `\"news\"` goes wrong in the other cases, such as `by_source(C.REPORTS, \"user\")`, which should give `{2020: 1, 2021: 1, 2022: 2, 2023: 3, 2024: 5, 2025: 7}`: no user reported anything in 2019, so 2019 does not appear as a group.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_attention():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In January 2026, TIME wrote about the rise in reported AI incidents: by the count of the AI Index, the AI Incident Database recorded 233 incidents for 2024 and 362 for 2025. TIME asked Daniel Atherton, an editor of the database, what the rise means.
    """)
    return


@app.cell(hide_code=True)
def choice_attention_cell():
    choice_attention = L.choice(
        "attention",
        question="What did the editor say the rise reflects, in part?",
        options={
            "only": "Only more harm: every incident in the world ends up in the database",
            "right": "More attention from the media to AI",
            "law": "The AI Act, which makes every company report each incident to the database",
            "nothing": "Nothing real: the database counts each incident once for every article written about it, so that the true number has stayed the same since 2020",
        },
        correct="right",
        why={
            "right": "Right: Atherton called the rise \"in part, a reflection of increased media scrutiny of the technology\", and added that journalists cover only a part of the real incidents. More harm and more attention can both be true. Which of your three functions shows who reports?",
            "only": "The database holds what someone reported, and the AI Index warns that its coverage leans toward English-language news. Does every incident reach it?",
            "law": "The AI Act asks providers of high-risk AI systems to report serious incidents to an authority, not to this database. What did the editor point to?",
            "nothing": "The editors join the reports about one event into one incident, so one event counts once. What did the editor point to?",
        },
    )
    choice_attention
    return (choice_attention,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Cards, registers and indexes: transparency as governance](/course/open/gov-transparency-artifacts?lang=en), documents said what a system is meant to do before its release; here, reports say what went wrong after it, and the loop of the picture turns those reports into changes. In [One number per group: groupby](/course/open/data-groupby?lang=en), `.size()` counted penguins per group; here it counts reports. By your `count`, the made-up registry grew from 3 reports in 2019 to 27 in 2025, 35% more than the 20 of 2024. By your `deadline`, a provider has 2 days for critical infrastructure and for a widespread infringement, 10 for a death, and 15 for the other three kinds. By your `by_source`, the news sent 16 of the 27 reports of 2025, against 1 of the 3 in 2019, while the companies stayed between 2 and 4 a year: much of the rise comes from who is watching. Next on the route of this domain comes *Releasing responsibly: from staged release to open weights*: before a system comes out, how much of it to release, and to whom.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_attention, result_by_source, result_count, result_deadline):
    L.wrap_up(result_count, result_deadline, result_by_source, choice_attention)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
