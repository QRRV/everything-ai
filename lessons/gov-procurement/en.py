# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-procurement. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-procurement", "en")
    C = L.checks   # complete, late and alarm, the suppliers, incidents and weeks of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_inventory():
    quick_inventory = L.choice(
        "quick-inventory",
        question="Under memorandum M-25-21, what must each US federal agency do with its AI use cases at least once a year?",
        options={
            "approve": "Have the Chief AI Officer approve each one again",
            "right": "Inventory them, and post a public version on its website",
            "stop": "Stop the ones nobody uses",
            "bought": "Nothing for the systems it buys: an inventory only lists the AI an agency builds itself, since the suppliers keep lists of their own",
        },
        correct="right",
        why={
            "right": "Right: each agency \"must inventory its AI use cases at least annually\", and an AI system bought from a supplier is one of them. Who checks what such a supplier hands over?",
            "approve": "The Chief AI Officer leads AI in the agency, but the yearly task is a list. What does each agency make of its AI use cases? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "stop": "The memo asks to know what is in use first. What does each agency make of its AI use cases? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "bought": "A bought system is in use too, and a system that is not on the list gets no owner and no checks. What does each agency make of its AI use cases? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_inventory
    return (quick_inventory,)


@app.cell(hide_code=True)
def quick_check_users():
    quick_users = L.choice(
        "quick-users",
        question="`users(usage, tool)` gave the teams that use one tool. What does `users([(\"HR\", \"ChatPal\"), (\"IT\", \"CodeMate\"), (\"sales\", \"ChatPal\")], \"ChatPal\")` give?",
        options={
            "hr": "`{\"HR\"}`",
            "right": "`{\"HR\", \"sales\"}`, the two teams with ChatPal",
            "it": "`{\"IT\"}`",
            "all": "`{\"HR\", \"IT\", \"sales\"}`, since the set grows by every team in the list, whatever its tool",
        },
        correct="right",
        why={
            "right": "Right: HR and sales use ChatPal, and IT uses CodeMate. If ChatPal comes from a supplier, who in those teams would notice when its answers get worse?",
            "hr": "HR is the first team with ChatPal, but the loop goes on. Which teams use ChatPal? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "it": "IT uses CodeMate, another tool. Which teams use ChatPal? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "all": "The set only grows when the tool of a pair is the one asked for. Which teams use ChatPal? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_users
    return (quick_users,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most organizations do not build their AI themselves: they buy it, as a service, as a model, or inside a product. In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization put its AI in an inventory and gave it owners and lines. A system from a supplier needs the same, and more: the buyer cannot look inside it, and still answers for how it is used. This lesson is about buying AI with care: what to ask a supplier before you buy, what to put in the contract, and how to keep watching once the system runs. You find the suppliers that hand in every document you ask for, the incidents a supplier reported too late, and the week in which the answers of a bought chatbot call for action.

    **An everyday example.** When you hire a builder, you look at earlier work first, you write down in the agreement what happens when something breaks, and you check the work as it goes, not only on the last day. If the roof leaks, your guests do not get wet in the house of the builder; they get wet in yours.
    """)
    return


@app.cell(hide_code=True)
def predict_deployer():
    guess_deployer = L.guess(
        "deployer",
        question="A hospital buys a high-risk AI system from a supplier. Under Article 26 of the AI Act, who must make sure the system is used according to its instructions for use? Answer before you read on.",
        options={
            "right": "The hospital, as the deployer",
            "provider": "The supplier, as the provider",
            "authority": "The national market surveillance authority",
            "nobody": "Nobody in particular: instructions for use are advice from the supplier, and a buyer may follow them or not, as long as it pays",
        },
        reveal="**The hospital, as the deployer.** Article 26 asks deployers of high-risk AI systems to take measures \"to ensure they use such systems in accordance with the instructions for use\". A deployer also hands human oversight to people with the competence, training and authority it takes, monitors the system, informs the provider when something goes wrong, suspends the use when there is a risk, and keeps the logs for at least six months. For the high-risk systems of Annex III, these duties apply from 2 December 2027. Buying a system does not hand over the responsibility for its use. In Exercise 3, a made-up city keeps watching a chatbot it bought.",
    )
    guess_deployer
    return (guess_deployer,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Third-party risk.** A risk that comes from software, data or a service that someone else made or runs is a third-party risk. The AI Risk Management Framework of the US standards institute NIST (2023) gives it a place of its own. Under GOVERN 6, "Policies and procedures are in place to address AI risks and benefits arising from third-party software and data", and under GOVERN 6.2, "Contingency processes are in place to handle failures or incidents in third-party data or AI systems": a plan for the day a bought system fails. A buyer sees less of a bought system than of its own, and it can change without notice. On AI bought by US federal agencies, the US audit office GAO named the concern that "vendors may be training their models on flawed data, and that model performance may degrade over time."

        **AI procurement.** Buying AI, from choosing what to buy and from whom to the terms of the deal, is AI procurement. In memorandum M-25-22 of April 2025, the US Office of Management and Budget asks federal agencies to buy AI with care, as GAO summarizes it (13 April 2026). Before the award, vendors should "offer knowledge transfer, data and model portability, clear licensing terms, and pricing transparency", and agencies are encouraged to "Test proposed AI solutions to understand the capabilities and limitations before awarding contracts". Documents tell you what a supplier claims; a test on your own cases tells you what the system does for you.

        **The contract.** At the award, agencies should "Include contract terms that address use of government data, intellectual property rights, privacy, and vendor lock-in". Vendor lock-in is a situation in which switching to another supplier costs so much that the buyer is stuck. In the view of the course, a contract for AI also says how fast the supplier reports an incident, and gives the buyer the right to check, an audit right. In Europe, on 5 March 2025, a community of public buyers of the EU published updated model contractual clauses for AI, the MCC-AI: "a full version for high-risk AI", aligned with the AI Act, and a light version for other AI. "The clauses largely follow the requirements for high-risk AI systems as defined under the EU AI Act." They are a model, not a law: "Private sector companies and public sector organizations are not legally required to use the MCC-AI."

        **After going live.** After the award, agencies should "Perform effective system oversight consistent with contract terms". A contract only helps when someone checks it: whether the answers stay good enough, whether incidents come in on time, and what happens when they do not. A buyer can hand over a lot of work to a supplier, but not the responsibility for what the system does to the people it serves.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The three steps side by side. Before buying, the buyer asks every supplier for the same documents: in the view of the course, at least documentation, a test report, the data sources and a security audit. In the contract, it writes down how incidents are reported, its right to check, what happens with its data, and how it can switch. After going live, it takes samples of the answers, compares them to the floor of the contract, and acts when the share stays below it. Under all three runs the same line: the buyer stays responsible for how the system is used.

        **The data in code.** `C.ASKED` is the set of the four documents a made-up city asks of every supplier of a chatbot for its residents: `"documentation"`, `"test report"`, `"data sources"` and `"security audit"`. `C.OFFERS` is a dict with, for each of the five suppliers that bid, the set of documents it hands in. `C.LIMITS` is a dict with the hours the contract allows for reporting an incident: `24` for `"serious"` and `72` for `"minor"`. `C.INCIDENTS` is a list of the incidents of the first months, each a tuple of a name, a severity and the hours the supplier took to report it, such as `("I-1", "minor", 30)`. `C.WEEKLY` is a list of eight weeks after going live, each a tuple of the week and the share of correct answers in a sample, in percent, such as `(1, 91)`; `C.FLOOR` is `87`, the floor of the contract. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI procurement** | AY-eye pro-KYOOR-ment | buying AI: choosing what to buy, from whom and on which terms, and keeping watch after the purchase | `C.OFFERS` |
        | **third-party risk** | THURD-par-tee RISK | a risk that comes from software, data or a service that someone else made or runs | `C.INCIDENTS` |
        | `a and b` | | `True` when `a` and `b` are both `True` | `True and False` gives `False` |
        """),
        L.watch_out("This lesson is not legal advice. Article 26 of the AI Act applies to deployers of high-risk AI systems, M-25-22 to US federal agencies, and the EU model clauses to nobody unless a contract takes them in; the sources are summarized here as the course read them on 3 December 2026."),
        L.watch_out("A contract here is an agreement between a buyer and a supplier. In programming, a contract means something else: the promises a function makes about what it takes and what it gives back."),
        L.watch_out("A complete set of documents is not proof that a system works. Documents tell you what to test; a test on your own cases tells you whether it works for you."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To buy an AI system with care:

    1. Put the system in the AI inventory, with an owner inside your own organization.
    2. Before you buy, ask every supplier for the same documents, such as documentation, a test report, its data sources and a security audit, and test the system on cases of your own.
    3. Write into the contract how fast the supplier reports an incident, your right to check, what may happen with your data, and how you can switch to another supplier.
    4. After going live, take samples of what the system does, compare them to what the contract asks, and agree beforehand when you act.
    5. Keep a plan for the day the system fails, and remember that the responsibility for its use stays with you.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the asked documents from A to Z, the documents of every supplier, the third incident taken apart into three names with the limit for its severity, and the fifth week with the floor. Run the cell.
    """)
    return


@app.cell
def example_buying():
    print(sorted(C.ASKED))
    for name, documents in C.OFFERS.items():
        print(name, sorted(documents))
    name, severity, hours = C.INCIDENTS[2]
    print(name, severity, hours, C.LIMITS[severity])
    print(C.WEEKLY[4], C.FLOOR)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `sorted(C.ASKED)` writes the four asked documents from A to Z. Alder hands in exactly those four, and Cedar adds a bias audit; Birch misses the data sources and the security audit, Elm misses the documentation, and Maple hands in only a demo and a price list. `name, severity, hours = C.INCIDENTS[2]` takes the third incident apart into three names: I-3, a serious incident, reported after 40 hours, while `C.LIMITS[severity]` allows 24. `C.WEEKLY[4]` is the fifth week: 86 percent correct, below the floor of 87. In Exercise 1, `complete` finds the suppliers that miss no document; in Exercise 2, `late` finds the incidents reported too late; in Exercise 3, `alarm` finds the week in which the city acts.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_complete():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Nothing missing

        `complete(offers, required)` gives the names of the suppliers in `offers` that hand in every document of `required`. `offers` is a dict like `C.OFFERS`, and `required` a set like `C.ASKED`. `found` starts as an empty list, and the loop goes through `offers.items()`, with the name of each supplier in `name` and its set of documents in `documents`; when the condition after `if` holds, `found.append(name)` adds the name. Replace the `...` with a condition: no document of `required` is missing from `documents`, so the set of the missing ones has 0 items.

        The check calls `complete(C.OFFERS, C.ASKED)`, which should give `["Alder", "Cedar"]`. Then `complete({"Fir": {"test report"}, "Hazel": {"security audit", "test report"}}, {"security audit", "test report"})`, which should give `["Hazel"]`. Then more cases, with only the documentation asked, a supplier with four documents nobody asked for, and an empty dict among them.
        """),
        L.task("Make the condition hold when no document of `required` is missing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_complete():
    box_complete = L.code_box("complete", lines=7)
    box_complete
    return (box_complete,)


@app.cell(hide_code=True)
def check_complete(box_complete):
    result_complete = L.check("complete", box_complete.value)
    result_complete
    return (result_complete,)


@app.cell(hide_code=True)
def hints_complete():
    L.hints(
        "complete",
        [
            "`documents` holds what a supplier hands in, and `required` what the buyer asks for. Which sign on sets keeps the items of `required` that are not in `documents`, and what should `len` count for that set?",
            "Check by hand with `complete(C.OFFERS, C.ASKED)`: Alder hands in the four documents, and Cedar hands in those four and a bias audit. Birch misses two documents, Elm misses the documentation, and Maple misses all four. So the check expects `[\"Alder\", \"Cedar\"]`.",
            "`        if len(required ___ documents) == 0:`",
        ],
        why="`len(required - documents) == 0` keeps a supplier when no asked document is missing. The check first shows cases in which a supplier with as many documents as asked also has the right ones, so a function with `len(documents) >= len(required)` only goes wrong in the other cases, such as `complete({\"Oak\": {\"brochure\", \"demo\", \"price list\", \"video\"}}, C.ASKED)`, where Oak hands in four documents, none of them asked.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_late():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Too late

        `late(incidents, limits)` gives the names of the incidents in `incidents` that the supplier reported later than the contract allows. `incidents` is a list like `C.INCIDENTS`, and `limits` a dict like `C.LIMITS`. `found` starts as an empty list, and the loop goes through `incidents`, with each tuple taken apart into `name`, `severity` and `hours`; when the condition holds, `found.append(name)` adds the name. Replace the `...` with a condition: `hours` is more than the limit in `limits` for `severity`.

        The check calls `late(C.INCIDENTS, C.LIMITS)`, which should give `["I-3", "I-4"]`. Then `late([("J-1", "serious", 25), ("J-2", "minor", 25)], C.LIMITS)`, which should give `["J-1"]`. Then more cases, with two reports right on their limits, other limits, and an empty list among them.
        """),
        L.task("Make the condition hold when `hours` is more than the limit for `severity`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_late():
    box_late = L.code_box("late", lines=7)
    box_late
    return (box_late,)


@app.cell(hide_code=True)
def check_late(box_late):
    result_late = L.check("late", box_late.value)
    result_late
    return (result_late,)


@app.cell(hide_code=True)
def hints_late():
    L.hints(
        "late",
        [
            "`limits[severity]` looks up the limit for the severity of this incident, such as 24 for `\"serious\"`, and `hours` holds how long the report took. Which comparison asks whether the report took more hours than that?",
            "Check by hand with `late(C.INCIDENTS, C.LIMITS)`: I-3 is serious and took 40 hours, more than 24; I-4 is minor and took 90 hours, more than 72. I-1 and I-6 are minor and took 30 and 70 hours; I-2 and I-5 are serious and took 20 and 6 hours. So the check expects `[\"I-3\", \"I-4\"]`.",
            "`        if hours ___ limits[severity]:`",
        ],
        why="`hours > limits[severity]` keeps an incident when its report took more hours than its limit. The check first shows cases in which no report took exactly as long as its limit, so a function with `>=` only goes wrong in the other cases, such as `late([(\"K-1\", \"serious\", 24), (\"K-2\", \"minor\", 72)], C.LIMITS)`, where both reports come just in time.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alarm():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Two weeks below the floor

        One week below the floor can be bad luck in the sample; the made-up contract lets the city act after two weeks in a row. `alarm(weekly, floor)` gives the first week in which the share of correct answers has been below `floor` for two weeks in a row, or `0` when that never happens. `weekly` is a list like `C.WEEKLY`, and `floor` a number. `previous` holds the share of the week before, and starts at `100`; the loop goes through `weekly`, with each tuple taken apart into `week` and `accuracy`. When the condition holds, `return week` gives the week at once; otherwise `previous = accuracy` keeps the share of this week for the next round. After the loop comes `return 0`. Replace the `...` with a condition: `previous` is below `floor`, and `accuracy` is below `floor`.

        The check calls `alarm(C.WEEKLY, 87)`, which should give `6`. Then `alarm([(1, 70), (2, 60), (3, 50)], 65)`, which should give `3`. Then more cases, with a second week below the floor that is higher than the first, a floor the shares never drop below, and an empty list among them.
        """),
        L.task("Make the condition hold when this week and the week before are both below `floor`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_alarm():
    box_alarm = L.code_box("alarm", lines=8)
    box_alarm
    return (box_alarm,)


@app.cell(hide_code=True)
def check_alarm(box_alarm):
    result_alarm = L.check("alarm", box_alarm.value)
    result_alarm
    return (result_alarm,)


@app.cell(hide_code=True)
def hints_alarm():
    L.hints(
        "alarm",
        [
            "`previous < floor` asks whether the week before was below the floor, and `accuracy < floor` whether this week is. Which word joins the two, so that both must hold?",
            "Check by hand with `alarm(C.WEEKLY, 87)`: weeks 1 to 4 score 91, 90, 92 and 89, all at 87 or more. Week 5 scores 86, below the floor, but week 4 was not; week 6 scores 84, and week 5 was below the floor too. So the check expects `6`.",
            "`        if previous < floor ___ accuracy < floor:`",
        ],
        why="`previous < floor and accuracy < floor` raises the alarm when this week and the week before are both below the floor. The check first shows cases in which the second week below the floor is always lower than the first, so a function with `accuracy < previous` only goes wrong in the other cases, such as `alarm([(1, 80), (2, 85), (3, 90)], 87)`, where week 2 is below the floor and still higher than week 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_aircanada():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A passenger asked the chatbot on the website of Air Canada about bereavement fares, lower fares for travel after a death in the family. The chatbot said a request could be made "within 90 days of the date your ticket was issued." The page on bereavement travel it linked to said the policy did not apply once the travel was done. The passenger booked, asked for the lower fare afterwards, and was refused. In Moffatt v. Air Canada, decided on 14 February 2024, the Civil Resolution Tribunal of British Columbia, a tribunal for small claims, heard the defense of Air Canada: it could not be held liable for information from its agents, servants or representatives, a chatbot included.
    """)
    return


@app.cell(hide_code=True)
def choice_aircanada_cell():
    choice_aircanada = L.choice(
        "aircanada",
        question="What did the tribunal decide?",
        options={
            "maker": "The maker of the chatbot had to pay, since it built the system",
            "right": "Air Canada had to pay: it is responsible for all the information on its website, the answers of the chatbot included",
            "nobody": "Nobody had to pay: the answer of a chatbot is not a promise",
            "link": "Air Canada had to pay, but only because its website had no link to the right policy; with such a link, the answer of the chatbot would not have counted at all",
        },
        correct="right",
        why={
            "right": "Right: the tribunal found negligent misrepresentation, called the defense \"a remarkable submission\", and wrote: \"It should be obvious to Air Canada that it is responsible for all the information on its website.\" It ordered Air Canada to pay 812.02 Canadian dollars: 650.88 in damages, 36.14 in interest and 125 in fees. The decision does not say who built the chatbot; for the passenger, that did not matter. Which of your three functions would have caught a chatbot whose answers go wrong?",
            "maker": "The decision does not even say who built the chatbot. Who answers for what the website of an airline tells its passengers?",
            "nobody": "The passenger relied on the answer, and the tribunal found that reasonable. Who answers for what the website of an airline tells its passengers?",
            "link": "The chatbot did link to the right page, and that did not help Air Canada. Who answers for what the website of an airline tells its passengers?",
        },
    )
    choice_aircanada
    return (choice_aircanada,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization put its AI in an inventory, with owners and lines; here, part of that AI came from outside, and the responsibility stayed inside. By your `complete`, two of the five suppliers hand in every document the city asks for: Alder and Cedar. By your `late`, two of the six incidents were reported too late: I-3, 16 hours over its limit, and I-4, 18 hours over. By your `alarm`, the city acts in week 6, after two weeks below the floor of 87. Air Canada found out what it costs to treat a chatbot on its own website as someone else's: the tribunal held the airline responsible for the answers. Next on the route of this domain comes *Who controls an AI company? Boards, structures and whistleblowers*: from the buyers of AI to the companies that make it, and who can stop them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_aircanada, result_alarm, result_complete, result_late):
    L.wrap_up(result_complete, result_late, result_alarm, choice_aircanada)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
