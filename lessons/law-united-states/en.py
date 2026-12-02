# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-united-states. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-united-states", "en")
    C = L.checks   # active, applies and large_frontier, the course's executive orders, state laws and made-up developers, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_filing():
    quick_filing = L.choice(
        "quick-filing",
        question="By the course's simplified rule, does a chat app that can mobilize people, offered only to users outside China, need an algorithm filing in China?",
        options={
            "yes": "Yes, since it can mobilize people",
            "right": "No, since it is not offered to the public in China",
            "opinion": "Only if it can sway public opinion too",
            "all": "Yes: every chat app with users anywhere must be filed with the Cyberspace Administration of China",
        },
        correct="right",
        why={
            "right": "Right: the rules cover services offered to the public in China, and the ones abroad stay outside them. Who makes the rules for AI in the US?",
            "yes": "It can mobilize people, but a filing is only needed for a service offered to the public in China. Is this app offered there? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
            "opinion": "One of the two capacities is enough, but only for a service offered to the public in China. Is this app offered there? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
            "all": "The rules cover services offered to the public in China, not every chat app in the world. Is this app offered there? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
        },
    )
    quick_filing
    return (quick_filing,)


@app.cell(hide_code=True)
def quick_check_agree():
    quick_agree = L.choice(
        "quick-agree",
        question="In the course's table of three regions, on which feature do the EU and the US agree?",
        options={
            "broad": "Both have one broad AI law",
            "right": "The laws they already had apply to AI",
            "executive": "Both make most rules through the executive",
            "register": "Both keep a register of AI systems, the EU for high-risk systems and the US for every system",
        },
        correct="right",
        why={
            "right": "Right: on that feature, and on no other, the two agree. Where do the US rules on AI come from, if not from one broad law?",
            "broad": "The EU has one, the AI Act, but the US has no broad federal AI law. Which feature do the two share? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
            "executive": "In the US, the national rules come mostly from the executive, but in the EU a parliament adopted the AI Act. Which feature do the two share? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
            "register": "The EU has a database for high-risk systems, but the US keeps no federal register. Which feature do the two share? See [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en).",
        },
    )
    quick_agree
    return (quick_agree,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many of the largest AI companies are based in the US, and their models are used all over the world. In [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en), you saw that the US has no broad federal AI law: laws it already had apply, the president sets policy through executive orders, and the states make laws of their own. This lesson looks closer at both: how federal policy changed with each president, and which state laws a company must follow. In this lesson, you write a function that finds whether an executive order was in force on a day, a function that gives the state laws that apply to a company, and a function that decides whether a developer falls under the strictest duties of California's SB 53.

    **An everyday example.** Think of a sports club. The board sets rules for the whole club by letter, and a new board can withdraw the letters of the old one. Meanwhile, each team adds rules of its own: one asks its players to warm up for ten minutes, another bans phones in the changing room. A player in two teams follows the rules of both, and the letters of the board as they stand that week.
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="Executive Order 14110, signed on 30 October 2023, asked the developers of the largest AI models to report their safety tests to the government. How long did it stay in force? Answer before you read on.",
        options={
            "right": "About 15 months",
            "term": "Four years, until the end of the president's term",
            "ten": "About ten years",
            "still": "It is still in force today, since only Congress can end an executive order",
        },
        reveal="**About 15 months**: on 20 January 2025, the first day of the next president's term, Executive Order 14148 revoked it, along with many other orders. Three days later, Executive Order 14179 set a new policy. An executive order binds the federal government only as long as no president revokes it. In Exercise 1, you work out which orders were in force on a day.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Laws that already applied.** The US has no broad federal AI law. Laws it already had apply to AI as well: a lender that decides with AI must still follow the Equal Credit Opportunity Act and the Fair Credit Reporting Act, and a landlord the Fair Housing Act. Congress did pass a narrow federal law on AI-made content: the TAKE IT DOWN Act, signed on 19 May 2025, makes it a federal crime to knowingly publish intimate images of a person without consent, real or a digital forgery, and since 19 May 2026, platforms must remove such an image within 48 hours of a valid request, with the Federal Trade Commission (FTC) enforcing it. The picture shows the three sources of rules.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Executive orders.** Most federal AI policy comes from the president, through executive orders: written orders to the federal government. An order binds the federal agencies, but it is not a law of Congress, and a next president can revoke it with a new order. Executive Order 14110 of 30 October 2023, on safe, secure and trustworthy AI, asked companies that develop the largest models to report their training plans and the results of their safety tests to the government, under the Defense Production Act; until the government set its own conditions, the duty covered models trained with more than `10**26` operations. On 20 January 2025, Executive Order 14148 revoked it, along with many other orders, and Executive Order 14179 of 23 January 2025 set the policy "to sustain and enhance America's global AI dominance". Executive Order 14141 of 14 January 2025, on AI data centers on federal land, lasted six months: Executive Order 14318 revoked it on 23 July 2025.
        """),
        mo.md(r"""
        **A new course.** On 23 July 2025, the White House published America's AI Action Plan, with "over 90 Federal policy actions" in three pillars: speeding up innovation, building AI infrastructure such as data centers, and leading in international diplomacy and security. The same day, three orders followed: Executive Order 14318 on permits for data centers, Executive Order 14319 on the AI models that federal agencies buy, which must follow two principles, truth-seeking and ideological neutrality, and Executive Order 14320 on AI exports. A plan is not a law either: it tells agencies what to do. The plan asks the budget office of the White House to weigh a state's AI rules when it hands out federal money.
        """),
        mo.md(r"""
        **The states.** Meanwhile, the states make laws of their own, and no federal law overrides them yet. In July 2025, the Senate voted 99 to 1 to strip a ten-year freeze on state AI laws from a bill. Executive Order 14365 of 11 December 2025 asked for a "minimally burdensome national policy framework for AI": a task force of the Attorney General to challenge state AI laws in court, a list of state laws that the government finds too heavy, broadband money held back from the states on that list, and a proposal for a federal law that overrides state laws, though not the ones that protect children. The order itself overrides no state law, and Congress has not adopted the framework that the White House sent it on 20 March 2026.
        """),
        mo.md(r"""
        **Five state laws.** California's SB 53, signed on 29 September 2025, applies from 1 January 2026 to frontier developers: companies that trained a frontier model, with more than `10**26` operations, fine-tuning included. Each must publish a transparency report before it releases such a model, and report a critical safety incident to the state's Office of Emergency Services within 15 days, or within 24 hours when someone could die or be seriously hurt; whistleblowers are protected. A large frontier developer, with revenues above 500 million dollars a year, must publish a frontier AI framework as well. The Attorney General of California can seek up to 1 million dollars per violation. New York's RAISE Act, signed on 19 December 2025 and amended on 27 March 2026, applies from 1 January 2027 with the same thresholds, a report within 72 hours to a new office in the state's Department of Financial Services, and fines up to 1 million dollars, or 3 million for a later violation. Texas's TRAIGA applies from 1 January 2026: it bans AI meant to push people to harm themselves or others or to commit crimes, AI meant to discriminate unlawfully, and some deepfakes, with fines up to 200,000 dollars for a violation that cannot be put right. Illinois's HB 3773, on AI in decisions about hiring and work, applies from 1 January 2026. Colorado's AI Act of 2024 never took effect: SB 26-189, signed on 14 May 2026, replaces it from 1 January 2027. A company must then give notice before it uses automated decision-making technology in a decision about a job, a home, a loan or health care, and, within 30 days after a decision against a person, a plain explanation of the technology's role, a chance to correct wrong data and a human review where that is commercially reasonable.
        """),
        mo.md(r"""
        **The data.** `C.ORDERS` holds seven executive orders on AI, by number, each a dict with the `"president"` who signed it, what it is `"about"`, the day it was `"signed"`, and the day it was `"revoked"`, or `None` for an order in force on 2 December 2026. `C.LAWS` is a list of five state laws, each a dict with its `"name"`, its `"state"`, what it is `"about"` and the day from which it is `"effective"`. A day is a piece of text, year-month-day, such as `"2025-01-20"`: since the year comes first, and months and days always have two digits, an earlier day is the smaller text as well, so `<` and `<=` compare days. `C.DEVELOPERS` holds six developers that the course made up, each a dict with the `"operations"` of its largest training run and its `"revenue"` per year, in millions of dollars. `10**26` is ten to the power 26: in Python, `**` is a power.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **executive order** | eg-ZEK-yoo-tiv OR-der | an order of the US president to the federal government: it binds the federal agencies, it is not a law of Congress, and a next president can revoke it | `active(order, day)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026, and US law on AI changes fast: orders come and go, and states pass new laws every year. `C.ORDERS` holds only orders on AI, and `C.LAWS` only five of the many state laws on AI."),
        L.watch_out("The developers in `C.DEVELOPERS` are made up, and `large_frontier` simplifies SB 53: the law counts the revenues of a developer together with its affiliates, and whether a real company falls under it depends on facts that a table leaves out."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find which US rules on AI apply to a company:

    1. Which federal laws that already existed cover what it does, such as lending, housing or hiring?
    2. Which executive orders are in force on the day you look, and whom do they bind?
    3. In which states is the company active, and from which day does each state law on AI apply there?
    4. Do the thresholds of a law cover the company, such as the operations of its models or its revenue?
    5. Who enforces each rule, and how much can a violation cost?
    6. Look again later: a president can revoke an order, and a state can pass, delay or replace a law.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell takes order 14110 from `C.ORDERS` and shows the days it was signed and revoked. It compares two pairs of days as text, and asks whether order 14179 has a day it was revoked. Then it shows the name and the first day of each law in `C.LAWS` with a for-loop, works out `10**3` and `10^3`, and asks whether the startup in `C.DEVELOPERS` earns more than 500 million dollars a year. Run the cell.
    """)
    return


@app.cell
def example_orders():
    order = C.ORDERS[14110]
    print(order["signed"], order["revoked"])
    print("2024-06-01" < "2025-01-20", "2025-06-01" < "2025-01-20")
    print(C.ORDERS[14179]["revoked"] is None)
    for law in C.LAWS:
        print(law["name"], law["effective"])
    print(10**3, 10^3)
    print(C.DEVELOPERS["startup"]["revenue"] > 500)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Order 14110 was signed on 30 October 2023 and revoked on 20 January 2025. `"2024-06-01" < "2025-01-20"` gives `True`: June 2024 came before the revocation, and `"2025-06-01" < "2025-01-20"` gives `False`. `C.ORDERS[14179]["revoked"] is None` gives `True`: `is None` asks whether a value is `None`, and this order was never revoked. Three of the five laws apply from 1 January 2026, two from 1 January 2027. `10**3` gives `1000`, but `10^3` gives `9`: in Python, `^` is not a power at all. The startup earns 300 million dollars a year, so the `>` gives `False`. In Exercise 1, `active` finds whether an order is in force on a day; in Exercise 2, `applies` gives the state laws that apply to a company; in Exercise 3, `large_frontier` decides whether a developer is a large frontier developer.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_active():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Is the order in force?

        `active(order, day)` gives `True` when an executive order is in force on a day. `order` is a dict like the ones in `C.ORDERS`, and `day` is a day as a piece of text, such as `"2024-06-01"`. An order is in force from the day it was signed, up to the day it was revoked; on that day itself, it no longer holds. The start code handles an order that was never revoked: when `order["revoked"]` is `None`, it gives back whether `order["signed"]` comes on or before `day`. Replace the `...` with a condition that is `True` when `day` falls on or after the day `order` was signed, and before the day it was revoked.

        The check calls `active(C.ORDERS[14110], "2024-06-01")`, which should give `True`. Then `active(C.ORDERS[14365], "2025-06-01")`, which should give `False`. Then more cases, with order 14110 after it was revoked and order 14141 among them.
        """),
        L.task("Make `active` give `True` from the day `order` was signed, up to the day it was revoked."),
    ])
    return


@app.cell(hide_code=True)
def exercise_active():
    box_active = L.code_box("active", lines=5)
    box_active
    return (box_active,)


@app.cell(hide_code=True)
def check_active(box_active):
    result_active = L.check("active", box_active.value)
    result_active
    return (result_active,)


@app.cell(hide_code=True)
def hints_active():
    L.hints(
        "active",
        [
            "`order[\"signed\"]` is the day the order was signed, `order[\"revoked\"]` the day it was revoked, and `day` the day you look at. All three are pieces of text, year-month-day, so `<=` and `<` compare them as days. Two things must hold: the order was signed on or before `day`, and `day` comes before the revocation. Which word joins two conditions that must both hold?",
            "Check by hand with `active(C.ORDERS[14110], \"2025-06-01\")`: the order was signed on `\"2023-10-30\"`, before this day, but it was revoked on `\"2025-01-20\"`, before this day as well. So the check expects `False`.",
            "`    return order[___] <= day and day < order[___]`",
        ],
        why="`order[\"signed\"] <= day and day < order[\"revoked\"]` is `True` from the day the order was signed, up to the day before it was revoked. In the cases that the check shows first, the order is not yet revoked on the day, so a condition that looks only at the day it was signed only shows up as wrong in the other cases, such as order 14110 in June 2025, months after it was revoked.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which state laws apply?

        `applies(laws, states, day)` gives a list of the names of the state laws that apply to a company on a day. `laws` is a list like `C.LAWS`, `states` a list of the states where the company is active, such as `["California", "New York"]`, and `day` a day as a piece of text. The start code goes through each `law` of `laws` with a for-loop, and adds `law["name"]` to the list `names` with `append` when the condition holds; after the for-loop, it gives back `names`. Replace the `...` with a condition that is `True` when the state of `law` is in `states` and `law` applies on `day` or earlier.

        The check calls `applies(C.LAWS, ["California", "New York"], "2027-06-01")`, which should give `["California SB 53", "New York RAISE Act"]`. Then `applies(C.LAWS, ["Texas"], "2026-12-02")`, which should give `["Texas TRAIGA"]`. Then more cases, with a company in Colorado and Texas and days at the end of 2025 among them.
        """),
        L.task("Make the condition of `applies` hold for a law of one of the `states` that applies on `day` or earlier."),
    ])
    return


@app.cell(hide_code=True)
def exercise_applies():
    box_applies = L.code_box("applies", lines=7)
    box_applies
    return (box_applies,)


@app.cell(hide_code=True)
def check_applies(box_applies):
    result_applies = L.check("applies", box_applies.value)
    result_applies
    return (result_applies,)


@app.cell(hide_code=True)
def hints_applies():
    L.hints(
        "applies",
        [
            "`law[\"state\"]` is the state of the law, and `law[\"effective\"]` the day from which it applies, as a piece of text. `in` asks whether a value is in a list, such as a state in `states`, and `<=` compares two days, such as a day with `day`. Two things must hold: the law is of one of the company's states, and it applies on `day` or earlier. Which word joins them?",
            "Check by hand with `applies(C.LAWS, [\"Texas\"], \"2026-12-02\")`: of the five laws, only Texas TRAIGA is of Texas, and it applies from `\"2026-01-01\"`, before this day. So the check expects `[\"Texas TRAIGA\"]`.",
            "`        if law[___] in ___ and law[___] <= ___:`",
        ],
        why="`law[\"state\"] in states and law[\"effective\"] <= day` keeps a law of one of the company's states that applies by the day. In the cases that the check shows first, every law of the company's states applies by the day, so a condition without the day only shows up as wrong in the other cases, such as a company in Colorado and Texas on 2 December 2026: the law of Colorado applies only from 1 January 2027.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_large_frontier():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A large frontier developer?

        `large_frontier(developer)` gives `True` when a developer is a large frontier developer under California's SB 53, by a rule that the course simplifies: it trained a model with more than `10**26` operations, and its revenues are above 500 million dollars a year. `developer` is a dict like the ones in `C.DEVELOPERS`, with the keys `"operations"` and `"revenue"`, the revenue in millions of dollars. The start code works out `rich`: whether `developer["revenue"]` is above 500. Replace the `...` with a condition that is `True` when `developer` trained a model with more than ten to the power 26 operations, and `rich` holds.

        The check calls `large_frontier(C.DEVELOPERS["big lab"])`, which should give `True`. Then `large_frontier(C.DEVELOPERS["small lab"])`, which should give `False`. Then more cases, with the app maker and a developer with revenues of exactly 500 million dollars among them.
        """),
        L.task("Make `large_frontier` give `True` for a developer with more than `10**26` operations for which `rich` holds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_large_frontier():
    box_large_frontier = L.code_box("large_frontier", lines=4)
    box_large_frontier
    return (box_large_frontier,)


@app.cell(hide_code=True)
def check_large_frontier(box_large_frontier):
    result_large_frontier = L.check("large_frontier", box_large_frontier.value)
    result_large_frontier
    return (result_large_frontier,)


@app.cell(hide_code=True)
def hints_large_frontier():
    L.hints(
        "large_frontier",
        [
            "`developer[\"operations\"]` is the number of operations of the developer's largest training run, and `rich` is `True` when its revenue is above 500 million dollars. In Python, ten to the power 26 is `10**26`: `**` is a power. Two things must hold: more than `10**26` operations, and `rich`. Which comparison means more than, and which word joins the two?",
            "Check by hand with `large_frontier(C.DEVELOPERS[\"small lab\"])`: its largest run used `10**24` operations, fewer than `10**26`, and it earns 40 million dollars a year. So the check expects `False`.",
            "`    return developer[___] > ___ and ___`",
        ],
        why="`developer[\"operations\"] > 10**26 and rich` asks for a frontier model and for revenues above 500 million dollars. In the cases that the check shows first, the developer has both or neither, so `rich` alone only shows up as wrong in the other cases, such as the app maker, which earns 90,000 million dollars a year but trained no frontier model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Why did the duty disappear?

    Executive Order 14110 asked the developers of the largest models to report their safety tests to the government. On 20 January 2025, the duty was gone, without a vote in Congress and without a ruling of a court.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Why could the duty disappear so fast?",
        options={
            "court": "A court struck the order down",
            "right": "It came from an executive order, and a next president can revoke an order with a new one",
            "states": "The states voted to end it",
            "expired": "Every executive order ends on its own after one year, unless Congress votes to keep it for another year",
        },
        correct="right",
        why={
            "right": "Right: an executive order binds the federal government only as long as no president revokes it, and Executive Order 14148 revoked it on the first day of the next term. What would it take to make such a duty last longer?",
            "court": "No court struck it down: the next president revoked it, with an order of their own. Where did the duty come from?",
            "states": "The states cannot end a federal order; they make laws of their own. Where did the duty come from?",
            "expired": "An executive order has no end date of its own: it holds until a president revokes it. Where did the duty come from?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Three ways to regulate AI: the EU, the US and China](/course/open/law-three-models?lang=en), you saw the US next to the EU and China; here, you looked closer at the US: laws it already had, executive orders that change with each president, and laws of the states. Your `active` found that order 14110 was in force on five of the fourteen days of the picture, and that five orders, all signed in 2025, are in force on 2 December 2026. By your `applies`, a company in all five states had none of these laws to follow on 31 December 2025, three a day later, and five from 1 January 2027. Your `large_frontier` found two large frontier developers among the six. In *The UK, Canada, Japan, Korea and Singapore*, you see how five more countries regulate AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_active, result_applies, result_large_frontier):
    L.wrap_up(result_active, result_applies, result_large_frontier, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
