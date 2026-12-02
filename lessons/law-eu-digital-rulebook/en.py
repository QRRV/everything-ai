# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-eu-digital-rulebook. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-eu-digital-rulebook", "en")
    C = L.checks   # very_large, gatekeeper and overdue, the six services, the six firms and the seven incidents, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_office():
    quick_office = L.choice(
        "quick-office",
        question="Since the Digital Omnibus on AI, who supervises an AI system that is part of a very large online platform, by Article 75 of the AI Act?",
        options={
            "national": "The market surveillance authority of the country where the provider has its seat",
            "right": "The AI Office of the European Commission",
            "notified": "A notified body",
            "nobody": "Nobody: a platform only falls under the DSA",
        },
        correct="right",
        why={
            "right": "Right: by Article 75, the AI Office alone is competent for an AI system that is, or is part of, a very large online platform or search engine. Which law decides whether a platform is very large?",
            "national": "A market surveillance authority supervises most AI systems, but Article 75 makes an exception for very large platforms. Who supervises them? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "notified": "A notified body checks some high-risk systems before they reach the market, and does not supervise. Who does? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "nobody": "A platform can fall under the DSA and the AI Act at once. Which body did Article 75 name? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_office
    return (quick_office,)


@app.cell(hide_code=True)
def quick_check_and_or():
    quick_and_or = L.choice(
        "quick-and-or",
        question="What does this program show?\n\n```python\nturnover, value, users = 9, 40, 30\nprint(turnover >= 7.5 or value >= 75 and users >= 45)\n```",
        options={
            "left": "False, since Python reads from left to right",
            "error": "An error",
            "right": "True, since `and` goes first",
            "users": "False, since `users` is below 45",
        },
        correct="right",
        why={
            "right": "Right: Python joins with `and` first, so the line reads `turnover >= 7.5 or (value >= 75 and users >= 45)`, and `turnover >= 7.5` is `True`. In this lesson, a firm needs the turnover or the market value, and enough users as well: where do the parentheses go then?",
            "left": "Python does not simply go from left to right: `and` comes before `or`. Which part does `and` join first? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "error": "Comparisons give `True` or `False`, and `and` and `or` join them without an error. Which one comes first? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "users": "`users >= 45` is `False`, but `and` joins it only with `value >= 75`. What does `or` join then? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_and_or
    return (quick_and_or,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), you saw who enforces the AI Act. An AI product often falls under several EU laws at once. A chatbot that searches the web, the feed of a social network, a smart speaker with a voice assistant: each has duties of its own, from laws that are not about AI at all. Since 31 August 2026, ChatGPT is a very large online search engine under the Digital Services Act, on top of what the AI Act asks of it. In this lesson, you check whether a service is very large under the DSA, whether a firm is a gatekeeper under the DMA, and which reports the maker of a connected product is late with under the Cyber Resilience Act.

    **An everyday example.** A restaurant follows rules for food safety, for fire safety, for its staff and for its terrace, each from a different law and checked by a different authority. A digital product works the same way: the AI Act is one rule book among several.
    """)
    return


@app.cell(hide_code=True)
def predict_chatgpt():
    guess_chatgpt = L.guess(
        "chatgpt",
        question="On 31 August 2026, the European Commission designated ChatGPT as a very large online search engine under the DSA, a status that starts at 45 million average monthly active recipients in the EU. How many did OpenAI report for the search function of ChatGPT, over the six months to March 2026? Answer before you read on.",
        options={
            "just": "About 46 million, just above the line",
            "right": "About 159 million",
            "billion": "About 1 billion",
            "none": "None: a chatbot cannot be a search engine under the DSA, whatever its number of users",
        },
        reveal="**About 159 million.** According to Euronews, the search function of ChatGPT \"averaged about 159 million monthly active users in the bloc for the six months ending March 2026\", as OpenAI reported. The Commission designated ChatGPT as a very large online search engine, and Reddit and Roblox as very large online platforms, and gave the three services four months to comply, until January 2027.",
    )
    guess_chatgpt
    return (guess_chatgpt,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four laws beside the AI Act.** The AI Act is about AI systems and models. Other EU laws are about the services and products that AI runs in: the Digital Services Act (DSA) about online platforms and search engines, the Digital Markets Act (DMA) about the largest digital firms, the Data Act about the data of connected products, and the Cyber Resilience Act (CRA) about the security of products with digital elements, software included. Each one has its own duties, dates and fines. The picture shows what each one asks, as of 2 December 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The DSA: very large platforms.** The DSA applies to all online platforms since 17 February 2024. A platform that uses recommender systems sets out in its terms and conditions "the main parameters used in their recommender systems", and the options to change them (Article 27). A platform or search engine with a number of average monthly active recipients in the EU "equal to or higher than 45 million" is very large (Article 33). The number is "calculated as an average over the period of the past six months", and providers publish it. The Commission designates each one by a decision, and the extra duties apply four months later. The first 19 were designated in April 2023, among them Google Search, YouTube, Facebook, Instagram, TikTok and Amazon Store; on 31 August 2026, ChatGPT followed as a very large online search engine, with Reddit and Roblox as very large online platforms. A very large one must identify and assess the systemic risks of its service, take measures against them, be audited at least once a year, keep a public repository of its advertisements, and offer "at least one option for each of their recommender systems which is not based on profiling" (Article 38).
        """),
        mo.md(r"""
        **Researchers, and fines.** By Article 40, vetted researchers can get data from very large platforms to study systemic risks. A delegated act of 2 July 2025 sets out how: "Before accessing internal data, researchers must be vetted by a DSC", a Digital Services Coordinator, the authority of a member state. The Commission can fine a very large platform up to 6% of its total worldwide annual turnover (Article 74). Its first fine under the DSA came on 5 December 2025: 120 million euros for X, for the deceptive design of its blue checkmark, for its advertising repository, and for not giving researchers access to public data.
        """),
        mo.md(r"""
        **The DMA: gatekeepers.** The DMA applies since 2 May 2023. By Article 3, a firm is presumed to be a gatekeeper when its EU turnover was at least 7.5 billion euros in each of the last three financial years, or its market value at least 75 billion euros in the last one; when it offers the same core platform service, such as a search engine, a social network or an app store, in at least three member states; and when that service had at least 45 million monthly active end users and 10,000 yearly active business users in the EU in each of the last three years. A firm can argue that it should not count despite the numbers, and the Commission can designate a firm below them. It has designated seven: Alphabet, Amazon, Apple, Booking, ByteDance, Meta and Microsoft. Among the rules: "They cannot rank their own products or services higher than those of other companies." A breach costs up to 10% of the worldwide turnover, and up to 20% when it happens again. On 23 April 2025, the Commission fined Apple 500 million euros and Meta 200 million euros.
        """),
        mo.md(r"""
        **The Data Act: data from connected products.** The Data Act "applies since 12 September 2025". A connected product, such as a car or a smart appliance, makes data as it is used. Its user can get that data for free, directly or by asking the data holder to share it with a third party of their choice, such as a repair shop or the maker of an app, but not with a gatekeeper under the DMA (Article 5). The third party has limits too: "the data obtained cannot be used to develop a competing connected product". From 12 January 2027, cloud providers may no longer charge for switching to another provider. The Digital Omnibus, proposed in November 2025, would change the Data Act; on 2 December 2026, it is a position of the Council, and not yet a law.
        """),
        mo.md(r"""
        **The CRA: secure connected products.** The Cyber Resilience Act covers "all products with digital elements made available in the EU", hardware and software, such as routers, cameras and apps; an app with an AI model is one too. Since 11 September 2026, a maker that learns of an actively exploited vulnerability or a severe incident reports it, through a single reporting platform, to the computer security team (CSIRT) of its member state and to ENISA, the EU agency for cybersecurity. Makers "submit an early warning within 24 hours of becoming aware, and a full notification within 72 hours." A final report follows, for a vulnerability no later than 14 days after a fix is available. "The main obligations introduced by the Act will apply from 11 December 2027": products then have to meet its security requirements, and the CE marking shows that they comply.
        """),
        mo.md(r"""
        **The laws in Python.** `C.VLOP_USERS` is `45_000_000`. `C.SERVICES` holds six online services made up by the course, each a dictionary with `"name"`, `"kind"`, which is `"platform"` or `"search engine"`, and `"months"`, the active recipients in the EU in each of the past six months. `C.DMA` holds the thresholds of a gatekeeper, `{"turnover": 7.5, "value": 75, "countries": 3, "users": 45_000_000, "business": 10_000}`, with the turnover and the market value in billions of euros. `C.FIRMS` holds six firms made up by the course, each with a `"name"` and the same keys as `C.DMA`: the lowest EU turnover and the lowest numbers of users of the last three years, and the market value of the last one. `C.DEADLINES` is `{"early warning": 24, "notification": 72}`, the hours a maker has for each report, and `C.INCIDENTS` holds seven incidents made up by the course, each with `"name"`, the product, `"hours"`, the hours since the maker became aware, and `"sent"`, the list of reports sent.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Digital Services Act** | DIJ-ih-tul SUR-vih-sez AKT | the EU law of 2022 on online platforms and search engines: how they handle illegal content and explain their recommender systems, and, for the very large ones, how they deal with systemic risks | `C.VLOP_USERS` |
        | **Digital Markets Act** | DIJ-ih-tul MAR-kits AKT | the EU law of 2022 with rules for the largest digital firms, the gatekeepers, such as not ranking their own products above those of others | `C.DMA` |
        | **very large online platform** | VER-ee LARJ ON-lyne PLAT-form | an online platform with 45 million or more average monthly active recipients in the EU, designated by the Commission, with more duties under the DSA; a search engine of that size is a very large online search engine | `very_large(service)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026: designations, fines and dates change, and the Digital Omnibus may change the Data Act. Look up the current text of a law before you rely on it."),
        L.watch_out("The course's checks are simpler than the laws. The Commission designates very large platforms and gatekeepers by a decision, a firm can argue against the numbers, and the CRA has more reports and exceptions than the two in `C.DEADLINES`."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out which of the four laws asks something of an AI product, as the course simplifies it:

    1. Find out what the product is: an online platform or search engine, a service of a large digital firm, a connected product, or a product with digital elements, such as an app.
    2. For a platform or search engine, take the average of its active recipients in the EU over the past six months; from 45 million, the Commission can designate it as very large.
    3. For a firm, check the thresholds of a gatekeeper: the turnover or the market value, at least three member states, 45 million end users and 10,000 business users.
    4. For a connected product, let its users get the data it makes, and share the data with a third party of their choice that is not a gatekeeper.
    5. For a product with digital elements, report an actively exploited vulnerability with an early warning within 24 hours and a notification within 72 hours.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell shows chirp, the first service of the course, the threshold of the DSA next to the thresholds of the DMA, nest, the second firm, and the deadlines of the CRA next to the router. Run the cell.
    """)
    return


@app.cell
def example_rulebook():
    print(C.SERVICES[0])
    print(C.VLOP_USERS, C.DMA)
    print(C.FIRMS[1])
    print(C.DEADLINES, C.INCIDENTS[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Chirp, `{'name': 'chirp', 'kind': 'platform', 'months': [50000000, 48000000, 47000000, 46000000, 44000000, 45000000]}`, had 44 million recipients in one month, but its average over the six months is about 46.7 million, above `45000000`. Nest, `{'name': 'nest', 'turnover': 9, 'value': 20, 'countries': 27, 'users': 60000000, 'business': 50000}`, has a market value far below 75 billion euros, but a turnover of 9 billion, above `7.5`, and enough countries and users. The router, `{'name': 'router', 'hours': 30, 'sent': []}`, has sent nothing after 30 hours: past the 24 hours of the early warning, and within the 72 of the notification. In Exercise 1, `very_large` says whether a service is very large; in Exercise 2, `gatekeeper` says whether a firm is a gatekeeper; in Exercise 3, `overdue` gives the reports a maker is late with.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_very_large():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Is this service very large?

        `very_large(service)` says whether the service `service` is very large under the DSA, as the course simplifies it: its average number of active recipients over the past six months is at least 45 million. In the box, `VLOP_USERS` is given: it is the same as `C.VLOP_USERS`. The function starts `total` at `0`, and adds the `users` of each month of `service["months"]` to it. Replace the `...` with a condition that is `True` when the average of the months, the total divided by the number of months, is at least `VLOP_USERS`.

        The check calls `very_large(C.SERVICES[0])`, which should give `True`. Then `very_large(C.SERVICES[1])`, which should give `False`. Then `very_large(C.SERVICES[2])`, which should give `True`. Then more cases, with pixa, forum, askbot, and a service just under 45 million, among them.
        """),
        L.task("Make `very_large` give `True` when the average of the six months is at least `VLOP_USERS`, and `False` when it is lower."),
    ])
    return


@app.cell(hide_code=True)
def exercise_very_large():
    box_very_large = L.code_box("very_large", lines=6)
    box_very_large
    return (box_very_large,)


@app.cell(hide_code=True)
def check_very_large(box_very_large):
    result_very_large = L.check("very_large", box_very_large.value)
    result_very_large
    return (result_very_large,)


@app.cell(hide_code=True)
def hints_very_large():
    L.hints(
        "very_large",
        [
            "`total` holds the sum of the months, and `len` gives how many months `service` keeps under `\"months\"`. Which sign asks whether a number is at least `VLOP_USERS`?",
            "Check by hand with `very_large(C.SERVICES[2])`: stall has a total of 270 million over six months, an average of exactly 45 million. So the check expects `True`.",
            "`    return total / ___(service[___]) >= ___`",
        ],
        why="`total / len(service[\"months\"]) >= VLOP_USERS` is `True` when the average reaches 45 million, equal included. In the cases that the check shows first, the last month is on the same side of the line as the average, so looking at the last month only shows up as wrong in the other cases, such as `very_large(C.SERVICES[3])`, pixa.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gatekeeper():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Is this firm a gatekeeper?

        `gatekeeper(firm)` says whether the firm `firm` meets the thresholds of a gatekeeper under the DMA, as the course simplifies Article 3. In the box, `DMA` is given: it is the same as `C.DMA`. The function works out three conditions: `big`, the size of the firm; `wide`, at least three countries; and `many`, enough end users and business users. It returns `True` when all three hold. Replace the `...` with a condition that is `True` when `firm` has at least the turnover of `DMA`, or at least its market value.

        The check calls `gatekeeper(C.FIRMS[0])`, which should give `True`. Then `gatekeeper(C.FIRMS[1])`, which should give `True`. Then `gatekeeper(C.FIRMS[2])`, which should give `False`. Then more cases, with comet, local, quiet, and a firm right at every threshold, among them.
        """),
        L.task("Make `big` `True` when the firm has the turnover or the market value of a gatekeeper."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gatekeeper():
    box_gatekeeper = L.code_box("gatekeeper", lines=6)
    box_gatekeeper
    return (box_gatekeeper,)


@app.cell(hide_code=True)
def check_gatekeeper(box_gatekeeper):
    result_gatekeeper = L.check("gatekeeper", box_gatekeeper.value)
    result_gatekeeper
    return (result_gatekeeper,)


@app.cell(hide_code=True)
def hints_gatekeeper():
    L.hints(
        "gatekeeper",
        [
            "`big` is about the size of the firm: `firm` and `DMA` keep the turnover under `\"turnover\"` and the market value under `\"value\"`. Which word joins two conditions when one of the two is enough?",
            "Check by hand with `gatekeeper(C.FIRMS[1])`: nest has a turnover of 9 billion, above 7.5, a market value of 20 billion, 27 countries, 60 million end users and 50,000 business users. So the check expects `True`.",
            "`    big = firm[___] >= DMA[___] ___ firm[___] >= DMA[___]`",
        ],
        why="`firm[\"turnover\"] >= DMA[\"turnover\"] or firm[\"value\"] >= DMA[\"value\"]` is `True` when one of the two is large enough. In the cases that the check shows first, the turnover alone decides, so asking only for the turnover shows up as wrong in the other cases, such as `gatekeeper(C.FIRMS[3])`, comet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_overdue():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which reports are late?

        `overdue(case)` gives the reports of `DEADLINES` that the maker in the incident `case` is late with, in the order of `DEADLINES`: the reports that were not sent while more hours have passed than their deadline. In the box, `DEADLINES` is given: it is the same as `C.DEADLINES`. The function starts with an empty list `late`, goes through each `report` of `DEADLINES`, and adds it to `late` with `late.append`. Replace the `...` with a condition that is `True` when `report` is missing from the reports that `case` sent, and the hours of `case` are more than the deadline of `report`.

        The check calls `overdue(C.INCIDENTS[0])`, which should give `["early warning"]`. Then `overdue(C.INCIDENTS[1])`, which should give `["early warning", "notification"]`. Then `overdue(C.INCIDENTS[2])`, which should give `[]`. Then more cases, with the camera, the kettle, the watch, and a product that sent only its notification, among them.
        """),
        L.task("Make `overdue` give each report that was not sent and whose deadline is past."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overdue():
    box_overdue = L.code_box("overdue", lines=7)
    box_overdue
    return (box_overdue,)


@app.cell(hide_code=True)
def check_overdue(box_overdue):
    result_overdue = L.check("overdue", box_overdue.value)
    result_overdue
    return (result_overdue,)


@app.cell(hide_code=True)
def hints_overdue():
    L.hints(
        "overdue",
        [
            "`case` keeps the reports it sent under `\"sent\"` and its hours under `\"hours\"`, and `DEADLINES[report]` is the deadline of `report`. Which two words ask whether `report` is missing from a list, and which word joins two conditions that must both hold?",
            "Check by hand with `overdue(C.INCIDENTS[2])`: the lamp has sent nothing after 24 hours, and within 24 hours includes hour 24 itself. So the check expects `[]`.",
            "`        if report ___ in case[___] and case[___] > DEADLINES[___]:`",
        ],
        why="`report not in case[\"sent\"] and case[\"hours\"] > DEADLINES[report]` keeps each report that was not sent and whose deadline is past. In the cases that the check shows first, nothing was sent yet, so leaving out the sent reports shows up as wrong in the other cases, such as `overdue(C.INCIDENTS[3])`, the camera.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A video platform with a model

    A video platform asks what the DSA means for its feed.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A video platform has 60 million average monthly active recipients in the EU, and the Commission designated it as very large. It orders every feed with a model trained on what each person watched. What does the DSA ask of it?",
        options={
            "nothing": "Nothing: the DSA is only about illegal content",
            "right": "Assess the systemic risks, and offer a feed that is not based on profiling",
            "time": "Show everyone the newest videos first, and switch the model off",
            "dma": "Ask every user for consent under the DMA, since a platform with 45 million users is always a gatekeeper too",
        },
        correct="right",
        why={
            "right": "Right: a very large platform has to assess and reduce its systemic risks, and by Article 38, offer at least one option of its recommender system that is not based on profiling. What does Article 27 ask of every platform, large or small?",
            "nothing": "The DSA also asks platforms to explain their recommender systems, and very large ones to deal with systemic risks. What does Article 38 ask for?",
            "time": "The DSA does not ban the model: it asks for at least one more option. Which option does Article 38 ask for?",
            "dma": "A gatekeeper also needs a large turnover or market value, and the Commission designates it under the DMA, not under the DSA. What does the DSA itself ask?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), the AI Office and the national authorities enforced the AI Act; here, four more laws apply to the services and products that AI runs in, and the Commission itself enforces the DSA and the DMA for the largest firms. By your `very_large`, chirp, stall, forum and askbot are very large: stall right at 45 million, and pixa not, though its last month is far above. By your `gatekeeper`, atlas, nest and comet are gatekeepers: nest by its turnover, comet by its market value. By your `overdue`, the router, the speaker and the camera are late with a report, and the lamp is just in time. In *Human rights and AI: the Council of Europe treaty, the ECHR and the Charter*, you see the rights that these laws rest on.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_gatekeeper, result_overdue, result_very_large):
    L.wrap_up(result_very_large, result_gatekeeper, result_overdue, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
