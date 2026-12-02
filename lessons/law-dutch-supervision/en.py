# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-supervision. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-supervision", "en")
    C = L.checks   # supervisor, share and rules_on, the numbers of the Court of Audit, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_system():
    quick_system = L.choice(
        "quick-system",
        question="In its report Opgave AI of 2021, the WRR called AI a system technology. What does that term mean?",
        options={
            "computers": "A technology that only works inside large computer systems",
            "right": "A technology that ends up in many domains and changes society over decades",
            "rules": "A set of rules for AI systems",
            "fast": "A technology that will replace most jobs within a few years, as the steam engine did in its own time",
        },
        correct="right",
        why={
            "right": "Right: like the steam engine, electricity and the computer, AI works in many domains, keeps improving, and changes society together with new rules, skills and institutions, over decades. Which five tasks did the WRR name for that?",
            "computers": "The term is about how far a technology spreads, not about where it runs: the WRR compared AI with the steam engine and electricity. What do those have in common? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
            "rules": "The WRR asked for rules, as one of its five tasks, but the term itself says what kind of technology AI is. Which kind? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
            "fast": "The WRR stressed the opposite: a system technology changes society slowly, over decades. Which comparison did it make? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
        },
    )
    quick_system
    return (quick_system,)


@app.cell(hide_code=True)
def quick_check_growth():
    quick_growth = L.choice(
        "quick-growth",
        question="A share grew from 13.1% in 2021 to 33.0% in 2025. By how many percentage points did it grow per year, on average?",
        options={
            "total": "By about 20 points",
            "right": "By about 5 points per year",
            "last": "By about 33 points",
            "five": "By about 4 points, since the series holds five shares for the five years",
        },
        correct="right",
        why={
            "right": "Right: 33.0 minus 13.1 is 19.9 points, over 4 years, and `19.9 / 4` is `4.975`. Why do you divide by 4, and not by the 5 shares?",
            "total": "About 20 points, 19.9 to be exact, is the growth over all four years together. How much is that per year? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
            "last": "33 is the share in 2025 itself, not how much it grew. How much did it grow per year? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
            "five": "Five shares lie only four years apart: from 2021 to 2025 is 4 years. What do you divide by, then? See [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en).",
        },
    )
    quick_growth
    return (quick_growth,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Rules for AI work only when someone checks that they are kept. In [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en), you saw how the Dutch government steers AI with funding, plans and a vision. This lesson is about supervision: who in the Netherlands checks algorithms and AI, and what they found. The AI Act lets every EU country choose its own supervisors, and the Netherlands is still settling who does what. In this lesson, you write a function that picks the supervisor of an AI system as the draft Dutch act would, a function that turns the counts of the Court of Audit into percentages, and a function that gives which parts of the AI Act apply on a day.

    **An everyday example.** A restaurant gets a visit from the food inspector, a lift is checked by an inspection body, and a bank answers to the central bank. Each sector has its own supervisor, with its own knowledge of the sector. AI ends up in all those sectors at once, so a country has to choose: one new supervisor for all AI, or the supervisors it already has, each in its own sector?
    """)
    return


@app.cell(hide_code=True)
def predict_systems():
    guess_systems = L.guess(
        "systems",
        question="In 2024, the Court of Audit asked 70 organizations of the Dutch central government which AI systems they used, tried out or had stopped using. How many systems did they name? Answer before you read on.",
        options={
            "right": "About 430",
            "few": "About 40",
            "hundred": "About 100",
            "thousands": "About 5,000, since every ministry runs hundreds of them",
        },
        reveal="**About 430**: 433 AI systems, named by 69 of the 70 organizations, and 40 of the 69 said they used AI. Only 120 of the systems were in use; 167 were experiments and 141 had been stopped. In Exercise 2, you work out what share of all systems such a group is.",
    )
    guess_systems
    return (guess_systems,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who will supervise the AI Act.** The AI Act lets each EU country choose its own market surveillance authorities, which check that the AI systems on its market keep the rules, and it set 2 August 2025 as the date to name them. The Netherlands missed that date. The Dutch Data Protection Authority (AP) and the Dutch Authority for Digital Infrastructure (RDI) advised the government three times on how to set up the supervision, together with about 20 other supervisors; their final advice came on 7 November 2024. On 20 April 2026, the government put a draft implementation act, the Uitvoeringswet AI-verordening, out for consultation, until 1 June 2026. It follows the advice and names ten market surveillance authorities, as the picture shows. The AP supervises the prohibited practices, most high-risk systems of Annex III, such as AI for hiring, education and benefits, and the transparency duties. The RDI and the Human Environment and Transport Inspectorate (ILT) supervise AI in critical infrastructure. AI in a product of Annex I keeps the supervisor that the product already has, such as the Netherlands Food and Consumer Product Safety Authority (NVWA) for toys, the Health and Youth Care Inspectorate (IGJ) for medical devices and the Dutch labor inspectorate (NLA) for lifts. The Dutch Authority for the Financial Markets (AFM) and De Nederlandsche Bank (DNB) supervise AI used by financial institutions. For AI in the courts, two of the highest judicial officers take that role: the Procurator General at the Supreme Court and the president of the Administrative Jurisdiction Division of the Council of State. The RDI is the single point of contact for the AI Act, and the RDI and the AP share the coordination: the RDI for Annex I, the AP for Annex III.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The AP and its DCA.** Since early 2023, the AP is the coordinating supervisor for algorithms and AI in the Netherlands, through a new directorate: the Department for the Coordination of Algorithmic Oversight (DCA). It started after the childcare benefits scandal, over which the Dutch cabinet resigned in January 2021, with about 1 million euros in its first year, rising to 3.6 million by 2026. The DCA does not check single algorithms: it maps the risks of algorithms and AI, helps supervisors work together, and gives guidance. Every six months, the AP publishes its Report AI & Algorithms Netherlands (RAN); in the edition of February 2026, four of the nine gauges of its AI impact barometer were red, against two in the edition before. The prohibitions of the AI Act apply since 2 February 2025, and the AP prepares their supervision, but it is not yet formally their supervisor: the implementation act is not yet in force. In October 2026, by the magazine Binnenlands Bestuur, the AP set up a directorate for the supervision of AI.
        """),
        mo.md(r"""
        **The Court of Audit.** The Netherlands Court of Audit is "an independent institution, separate from the government and parliament": it audits how the central government spends its money, and since 2021 its algorithms as well. In January 2021, it published a framework for auditing algorithms; in May 2022, it audited nine algorithms of the government with it, and three met all basic requirements. On 16 October 2024, in Focus on AI in central government, it reported what 69 organizations told it about their AI: 433 systems, of which only 22 were in the Algorithm Register. For the 287 systems in use or in an experiment, a risk assessment was made for 132, and the organizations judged 30 of the 287 to be high risk, by their own reading. Unlike the AP and the RDI, the Court of Audit checks only the government itself, and it cannot give fines: it reports to parliament.
        """),
        mo.md(r"""
        **The numbers.** `C.STATUS` holds the 433 systems of the Court of Audit by status: `"in use"`, `"experiment"`, `"terminated"` and `"unknown"`. `C.RISK` holds the 287 systems in use or in an experiment by risk class, and `C.ASSESSED` the same 287 by whether a risk assessment was made. `C.REGISTERED` holds the 433 by whether they are in the Algorithm Register. `C.SYSTEMS` holds eight AI systems that the course made up, each a dict with the keys `"product"`, `"user"` and `"area"`; `C.PRODUCTS` holds products of Annex I with their supervisor, and `C.FINANCIAL` a set of the users that count as financial institutions in this lesson. `C.STARTS` holds the day from which each part of the AI Act applies, after the changes of the Digital Omnibus on AI, written as a whole number of the form YYYYMMDD: `20250202` is 2 February 2025.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **algorithm supervision** | AL-guh-rith-um soo-per-VIZH-un | checking that organizations use algorithms and AI within the rules, by a supervisor that may ask for information, give orders and impose fines; in the Netherlands, the AP coordinates it, and the draft implementation act of the AI Act divides it among ten market surveillance authorities | `supervisor(system, products, financial)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026. The implementation act is a draft: the course found no sign that it reached parliament by then, it may still change, and until it is in force, no Dutch authority has the powers of a market surveillance authority under the AI Act. `supervisor` follows the draft as the course simplifies it: a real system can fall under more than one supervisor."),
        L.watch_out("The numbers of the Court of Audit are what the organizations themselves reported in 2024, the risk class of each system included. They show how the central government used AI then, not how it does now, and not how other governments, such as municipalities, use it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find who would supervise an AI system in the Netherlands, by the draft implementation act as the course simplifies it:

    1. Is the system part of a product of Annex I, such as a toy, a lift or a medical device? Then the supervisor of that product.
    2. If not, is it used by a financial institution, such as a bank or an insurer? Then the AFM and DNB.
    3. If not, is it used in critical infrastructure, such as the power grid? Then the RDI and the ILT.
    4. If not, the AP, which supervises most other systems.
    5. Is the system used by the central government? Then the Court of Audit may audit it as well, whoever supervises it.
    6. Check the day: which parts of the AI Act apply on the day you ask?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SYSTEMS` holds the eight course-made systems, and `C.PRODUCTS` the products with their supervisor. The cell takes the talking doll from `C.SYSTEMS`, shows its dict, looks up its product in `C.PRODUCTS`, tests two users against `C.FINANCIAL` with `in`, and shows a count of `C.STATUS` and a start day of `C.STARTS`. Run the cell.
    """)
    return


@app.cell
def example_doll():
    doll = C.SYSTEMS["talking doll"]
    print(doll)
    print(doll["product"] in C.PRODUCTS, C.PRODUCTS[doll["product"]])
    print("insurer" in C.FINANCIAL, "hospital" in C.FINANCIAL)
    print(C.STATUS["in use"], C.STARTS["prohibited practices"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `doll["product"]` is `"toy"`, and `"toy" in C.PRODUCTS` gives `True`, since `in` looks at the keys of a dict; `C.PRODUCTS["toy"]` gives the supervisor of toys, `NVWA`. With a set, `in` asks whether a value is one of its members: `"insurer"` is, `"hospital"` is not. The last line gives `120`, the systems in use, and `20250202`, 2 February 2025, the day the prohibitions began to apply. Whole numbers of the form YYYYMMDD compare like days: a later day is a larger number, since the year comes first, then the month, then the day. In Exercise 1, `supervisor` picks the supervisor of a system; in Exercise 2, `share` gives a count as a percentage of all counts; in Exercise 3, `rules_on` gives the parts of the AI Act that apply on a day.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_supervisor():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who supervises this system?

        `supervisor(system, products, financial)` gives the supervisor of an AI system, by the draft implementation act as the course simplifies it. `system` is a dict like the ones in `C.SYSTEMS`, `products` a dict of products and their supervisor, like `C.PRODUCTS`, and `financial` a set of users, like `C.FINANCIAL`. The start code first gives back the supervisor of the product when `system["product"]` is in `products`. After the line you fill in, it gives back `"RDI and ILT"` when `system["area"]` is `"critical infrastructure"`, and `"AP"` for every other system. Replace the `...` with a condition that is `True` when the user of `system` is in `financial`, so that the function gives back `"AFM and DNB"`.

        The check calls `supervisor(C.SYSTEMS["credit scoring"], C.PRODUCTS, C.FINANCIAL)`, which should give `"AFM and DNB"`. Then `supervisor(C.SYSTEMS["CV screening"], C.PRODUCTS, C.FINANCIAL)`, which should give `"AP"`. Then more cases, with an insurer and a toy among them.
        """),
        L.task("Make the condition of `supervisor` hold when the user of `system` is in `financial`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_supervisor():
    box_supervisor = L.code_box("supervisor", lines=9)
    box_supervisor
    return (box_supervisor,)


@app.cell(hide_code=True)
def check_supervisor(box_supervisor):
    result_supervisor = L.check("supervisor", box_supervisor.value)
    result_supervisor
    return (result_supervisor,)


@app.cell(hide_code=True)
def hints_supervisor():
    L.hints(
        "supervisor",
        [
            "`system[\"user\"]` gives who uses the system, such as `\"bank\"`, and `in` asks whether a value is a member of a set. Which set holds the financial institutions: `products` or `financial`?",
            "Check by hand with `C.SYSTEMS[\"credit scoring\"]`: its product is `None`, which is not in `C.PRODUCTS`, and its user is `\"bank\"`, which is in `C.FINANCIAL`. So the check expects `\"AFM and DNB\"`.",
            "`    if system[___] in ___:`",
        ],
        why="`system[\"user\"] in financial` is `True` when the user of the system is one of the financial institutions in the set. In the cases that the check shows first, the only financial institution is a bank, so `system[\"user\"] == \"bank\"` only shows up as wrong in the other cases, such as the premium pricing of an insurer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What share of the systems?

        `share(counts, key)` gives the count of one group as a percentage of all counts in a dict. `counts` is a dict of groups and counts, like `C.STATUS`, and `key` is one of its groups. The start code adds up all counts with a for-loop: for each `part` of `counts`, it adds `counts[part]` to `total`. Replace the `...` with the count of `key` as a percentage of `total`.

        The check calls `share(C.STATUS, "in use")`, which should give `27.714`. Then `share(C.STATUS, "terminated")`, which should give `32.564`. Then more cases, with `C.RISK` and `C.ASSESSED`, whose counts add up to 287, among them.
        """),
        L.task("Make `share` give the count of `key` as a percentage of `total`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=6)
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
            "`counts[key]` gives the count of the group `key`, and `total` the sum of all counts. A percentage is a part divided by the whole, times `100`: which is the part, and which is the whole?",
            "Check by hand with `C.STATUS` and `\"in use\"`: 120 of the 433 systems were in use, `120 / 433` is about `0.27714`, and times 100 that is about `27.714`. So the check expects `27.714`.",
            "`    return 100 * ___[___] / ___`",
        ],
        why="`100 * counts[key] / total` divides the count of the group by the total of all counts, and makes it a percentage. In the cases that the check shows first, the counts add up to 433, so dividing by `433` only shows up as wrong in the other cases, such as the risk classes of the 287 systems.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rules_on():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which rules apply on a day?

        `rules_on(starts, day)` gives a list of the parts of the AI Act that apply on `day`. `starts` is a dict like `C.STARTS`, of parts and the day from which they apply, and `day` is a day of the form YYYYMMDD. The start code goes through each `part` of `starts` with a for-loop, and adds it to the list `parts` with `append` when the condition holds; after the for-loop, it gives back `parts`. Replace the `...` with a condition that is `True` when the start day of `part` is on or before `day`.

        The check calls `rules_on(C.STARTS, 20261202)`, which should give `["prohibited practices", "general-purpose AI", "transparency"]`. Then `rules_on(C.STARTS, 20250601)`, which should give `["prohibited practices"]`. Then more cases, with a day before any part applies and a start day itself among them.
        """),
        L.task("Make the condition of `rules_on` hold when the start day of `part` is on or before `day`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rules_on():
    box_rules_on = L.code_box("rules_on", lines=7)
    box_rules_on
    return (box_rules_on,)


@app.cell(hide_code=True)
def check_rules_on(box_rules_on):
    result_rules_on = L.check("rules_on", box_rules_on.value)
    result_rules_on
    return (result_rules_on,)


@app.cell(hide_code=True)
def hints_rules_on():
    L.hints(
        "rules_on",
        [
            "`starts[part]` gives the start day of `part`, as a whole number, and `day` is the day you ask about. A part applies when it started on `day` or earlier: which comparison is `True` when one number is smaller than another, and when the two are equal?",
            "Check by hand with `C.STARTS` and the day `20250601`, 1 June 2025: the prohibited practices start at `20250202`, which is smaller, and every other part starts at `20250802` or later, which is larger. So the check expects `[\"prohibited practices\"]`.",
            "`        if starts[___] ___ ___:`",
        ],
        why="`starts[part] <= day` is `True` when the part started on `day` or earlier. In the cases that the check shows first, no part starts on the day itself, so `<` only shows up as wrong in the other cases, such as `20271202`, the day the rules for Annex III start.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. 46% of what?

    In Focus on AI in central government, the Court of Audit wrote that a risk assessment was made for 132 (46%) of the AI systems.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="46% of which systems?",
        options={
            "all": "Of all 433 systems that the organizations named",
            "right": "Of the 287 systems in use or in an experiment",
            "in_use": "Of the 120 systems in use",
            "organizations": "Of the 70 organizations that the Court of Audit asked, since it counted organizations and not systems",
        },
        correct="right",
        why={
            "right": "Right: 132 of the 287 systems in use or in an experiment, and `100 * 132 / 287` is about 46. A percentage means little until you know what it is a percentage of. Which systems did the Court of Audit leave out, and why does that make sense?",
            "all": "132 of 433 would be about 30%. The Court of Audit counted only the systems in use or in an experiment: how many were there?",
            "in_use": "132 is more than the 120 systems in use, so the 46% must be of a larger group. Which one?",
            "organizations": "The 132 are systems, not organizations, and 46% of 70 organizations would be about 32. Which group of systems is it, then?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Dutch AI policy and the public debate](/course/open/law-dutch-policy?lang=en), you saw how the Dutch government steers AI; here, you saw who checks that the rules are kept. The AP coordinates algorithm supervision through its DCA, and by the draft implementation act of 20 April 2026, ten market surveillance authorities would share the supervision of the AI Act, each in its own field. Your `supervisor` gave six different answers for the course's eight systems. By your `share`, only about 28% of the 433 AI systems that the central government named were in use, and only about 5% were in the Algorithm Register. By your `rules_on`, the prohibitions, the rules for general-purpose AI models and the transparency duties apply on 2 December 2026, and the rules for high-risk systems follow in 2027 and 2028. In *Rules for government algorithms: the Algoritmekader and administrative law*, you see which rules a government must keep when it uses algorithms.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_rules_on, result_share, result_supervisor):
    L.wrap_up(result_supervisor, result_share, result_rules_on, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
