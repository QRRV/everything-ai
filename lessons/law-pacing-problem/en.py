# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-pacing-problem. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-pacing-problem", "en")
    C = L.checks   # known, window and start_by, the users, tests, costs, budget and lengths of a law, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_who():
    quick_who = L.choice(
        "quick-who",
        question="A made-up tool sorts CVs for hiring, a high-risk use under the AI Act. Who carries out its conformity assessment before it reaches the market?",
        options={
            "body": "A notified body, since every high-risk system needs one",
            "right": "The provider itself, by internal control",
            "court": "A court, once someone has been harmed",
            "commission": "The European Commission, which tests each high-risk system with its own staff before it may be sold",
        },
        correct="right",
        why={
            "right": "Right: for hiring, as for every area on the list apart from biometrics, Article 43 points to internal control, so the provider checks its own system. When should rules like these be made: early, or once the harms are clear?",
            "body": "Only biometrics can need a notified body; for hiring, the check is internal control. Who carries it out then? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
            "court": "A court acts after a harm, and the conformity assessment comes before the market. Who carries it out for a hiring tool? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
            "commission": "The Commission does not test each system: for hiring, the check is internal control. Who carries it out? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
        },
    )
    quick_who
    return (quick_who,)


@app.cell(hide_code=True)
def quick_check_standard():
    quick_standard = L.choice(
        "quick-standard",
        question="A provider follows a harmonized standard on logs whose reference is cited in the Official Journal. What does that give for the requirement on logs?",
        options={
            "approval": "An approval by a notified body",
            "nothing": "Nothing, since standards are only advice",
            "right": "A presumption that the requirement is met",
            "all": "A presumption that all seven requirements are met, since one cited standard covers the whole system",
        },
        correct="right",
        why={
            "right": "Right: by Article 40(1), a system that follows a cited harmonized standard is presumed to meet the requirements that the standard covers. Can standards like these keep up with a technology that changes every year?",
            "approval": "A standard gives no approval by anyone: following a cited one gives a presumption, for the requirements it covers. What does a standard on logs give? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
            "nothing": "Following a standard is a choice, but a cited one gives something in return. What? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
            "all": "The presumption holds requirement by requirement, only for what a standard covers. What does a standard on logs give? See [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en).",
        },
    )
    quick_standard
    return (quick_standard,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A new AI system can reach millions of people within months, and a law on it takes years. A lawmaker who acts early knows little about the harms; one who waits until the harms are clear finds a technology that is everywhere and hard to change. This lesson is about that problem of timing, and about the tools that lawmakers use against it: acting before the evidence is complete, and regulatory sandboxes, which the AI Act asks every member state to set up. Once you see the problem as numbers over time, you can see why a law on a new technology is always a bet.

    **An everyday example.** Think of designing a house. On paper, moving a wall costs an eraser, but you do not yet know how you will live in the house. Once you live there, you know exactly which wall is in the way, but moving it now means builders, dust and a large bill. A week in a house like it lets you learn earlier, while a change is still cheap.
    """)
    return


@app.cell(hide_code=True)
def predict_deadline():
    guess_deadline = L.guess(
        "deadline",
        question="The AI Act, as first adopted, said that every member state must have an AI regulatory sandbox running by 2 August 2026. What happened to that deadline? Answer before you read on.",
        options={
            "held": "It held: every member state had one by then",
            "earlier": "It was moved to an earlier date",
            "right": "It was moved a year later, to 2 August 2027",
            "dropped": "It was dropped, so member states may now choose whether to set up a sandbox at all",
        },
        reveal="**It was moved a year later.** The Digital Omnibus on AI changed Article 57(1), which now says that member states shall ensure that their competent authorities establish at least one AI regulatory sandbox at national level, \"which shall be operational by 2 August 2027.\" The Council of the EU wrote on 30 June 2026: \"The new regulation postpones the deadline for the establishment of AI regulatory sandboxes by competent authorities at national level until 2 August 2027\". So even the tool that should help the law keep up got more time. In Exercise 3, you count how long a law may take.",
    )
    guess_deadline
    return (guess_deadline,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Too early or too late.** In a book of 1980, David Collingridge described a problem that every lawmaker meets with a new technology: "Attempting to control a technology is difficult, and not rarely impossible, because during its early stages, when it can be controlled, not enough can be known about its harmful social consequences to warrant controlling its development; but by the time these consequences are apparent, control has become costly and slow." The **Collingridge dilemma** is the problem, named after David Collingridge (1980), that a new technology is easy to steer early on, when its effects are still unknown, and hard to steer later, when the effects are clear but it is already everywhere. Edward Parson gives an example from cars: "We put millions of dirty cars on the road first, and only then start cleaning them up." In the course's made-up technology, what is known grows with use: a thousand users for a year add a thousand user-years of evidence about the harms, and 160 thousand user-years show them well enough. In Exercise 1, `known(uses, needed)` gives for each year the share of the needed evidence that the use so far has brought, at most 1.
        """),
        mo.md(r"""
        **Law moves slowly.** Gary Marchant names a second problem: "Emerging technologies are developing at an ever accelerating pace, whereas legal mechanisms for potential oversight are, if anything, slowing down." And: "Legislation is often gridlocked, regulation is frequently ossified, and judicial proceedings are sometimes described as proceeding at a glacial pace." In 2018, Marchant said: "We call it the pacing problem, where the speed of technology outpaces the speed of governance and regulation". The **pacing problem** is the gap that opens when technology develops faster than laws and regulators can keep up with. The OECD writes that "Addressing any “pacing problem” requires, in particular, shortening timeframes throughout the policymaking process". In the made-up technology, a change to it costs 0.1 million euros in year 0 and 14 million in year 10, as it spreads. A law can only change the technology in a year in which enough is known and a change still costs no more than a budget, here 5 million euros. In Exercise 2, `window(known, cost, enough, budget)` gives those years, and in Exercise 3, `start_by(window, lag)` gives the last year in which work on a law that takes `lag` years can start and still take effect inside them.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Act before the proof.** What should a lawmaker do while too little is known? The Rio Declaration of 1992 answers for the environment: "Where there are threats of serious or irreversible damage, lack of full scientific certainty shall not be used as a reason for postponing cost-effective measures to prevent environmental degradation." The **precautionary principle** is the principle that when an activity may cause serious harm, a lack of full scientific certainty should not be a reason to postpone protective measures. It is part of EU law: environmental policy "shall be based on the precautionary principle" (Article 191(2) of the Treaty on the Functioning of the European Union), and the European Commission applies it where "scientific evidence is insufficient, inconclusive or uncertain" (COM(2000) 1). The EU has an innovation principle as well, which asks what a law does to innovation: "The Innovation Principle requires that the innovation dimension is considered when preparing and implementing EU legislation". In 2020, the Council of the EU named both principles in one paragraph, in its conclusions on regulatory sandboxes. The precautionary principle allows a law before the evidence is complete; the innovation principle asks a lawmaker to weigh what the law costs innovation.
        """),
        mo.md(r"""
        **Learn earlier, at small scale.** A third answer moves the learning earlier. The UK Financial Conduct Authority opened a regulatory sandbox for applications in June 2016; it "allows firms to test innovative products, services and business models in a live market environment, while ensuring that appropriate safeguards are in place." The AI Act has its own: Article 3(55) defines an AI regulatory sandbox as "a controlled framework set up by a competent authority which offers providers or prospective providers of AI systems the possibility to develop, train, validate and test, where appropriate in real-world conditions, an innovative AI system, pursuant to a sandbox plan for a limited time under regulatory supervision". A **regulatory sandbox** is a controlled setting in which a company can develop and test an innovative AI system for a limited time under the supervision of a regulator, who helps it meet the rules. In the made-up technology, a sandbox adds test use in years 1 and 2, 40 and 60 thousand user-years, without the technology spreading, so what is known rises earlier, while a change is still cheap.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Collingridge dilemma** | KOL-ing-rij di-LEM-uh | the problem, named after David Collingridge (1980), that a new technology is easy to steer early on, when its effects are still unknown, and hard to steer later, when the effects are clear but it is already everywhere | `window(known, cost, enough, budget)` |
        | **pacing problem** | PAY-sing PROB-lum | the gap that opens when technology develops faster than laws and regulators can keep up with | `start_by(window, lag)` |
        | **precautionary principle** | pri-KAW-shuh-ner-ee PRIN-suh-pul | the principle that when an activity may cause serious harm, a lack of full scientific certainty should not be a reason to postpone protective measures | `C.ENOUGH` |
        | **regulatory sandbox** | REG-yuh-luh-tor-ee SAND-boks | a controlled setting in which a company can develop and test an innovative AI system for a limited time under the supervision of a regulator, who helps it meet the rules | `C.TESTS` |
        """),
        L.watch_out("In this lesson, a sandbox is a regulatory sandbox: a setting in which a company tests a product under the eye of a regulator. In computing, a sandbox is something else: a closed space in which code runs without reaching the rest of a computer. The two share a name, not a meaning."),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 1 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. Laws like these change, so check the text that applies on the day you need it. The technology, its users and tests, the evidence it needs, what a change costs, the budget and how long a law takes are made up by the course; real evidence about harms does not grow with use at a fixed rate."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see whether a law on a new technology can come in time:

    1. Estimate how much is known about the harms in each year, as a share of what would be enough to act on.
    2. Estimate what a change to the technology would cost in each year, and how much a change may cost.
    3. Find the window: the years in which enough is known and a change is still affordable. With no window, look for ways to learn earlier, such as a sandbox, or to act on less evidence, as the precautionary principle allows.
    4. Count back from the window by the years that a law takes, to find the last year in which work on the law must start.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.USERS` holds the thousands of users of the made-up technology in each year, from year 0 to year 10, and `C.TESTS` the thousands of user-years of test use in a sandbox. `C.COST` holds the millions of euros that a change would cost in each year. `C.NEEDED` is the use that shows the harms well enough, `C.ENOUGH` the share of it at which a lawmaker knows enough, and `C.BUDGET` the most that a change may cost. Run the cell.
    """)
    return


@app.cell
def example_users():
    print(C.USERS)
    print(C.TESTS)
    print(C.COST)
    print(C.NEEDED, C.ENOUGH, C.BUDGET)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Without a sandbox, the use adds up to 1, 4, 12, 32, 72 and 142 thousand user-years in years 0 to 5. In year 5, 142 of the needed 160 is a share of 0.8875, at least 0.8: from year 5, enough is known. But in year 5, a change costs 7 million euros, more than the budget of 5. In year 4, a change still costs 4 million, but then 72 of 160 is known, a share of 0.45. So without a sandbox, no year is both late enough and early enough. With the tests, the use adds up to 132 by year 3, a share of 0.825, while a change costs 2 million. In Exercise 1, you compute the shares, in Exercise 2, you find the window, and in Exercise 3, you find when work on a law must start.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_known():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What is known

        `known(uses, needed)` gives for each year the share of the needed evidence that the use so far has brought. `uses` is a list with the use in each year, like `C.USERS`, and `needed` is the use that shows the harms well enough, like `C.NEEDED`. The loop goes through the years with `for u in uses:`, and `total = total + u` adds `u`, the use of one year, to `total`, the use so far. `shares.append(...)` puts the share of the year at the end of the list `shares`. A share is the use so far divided by `needed`, and it stops at 1: once all of the needed evidence is in, more use does not make it more than all. `min(a, b)` gives the smaller of two numbers. Replace the `...` with the share.

        The check calls `known([10, 20], 40)`, which should give `[0.25, 0.75]`. Then `known([5, 5, 10], 40)`, which should give `[0.125, 0.25, 0.5]`, and `known([], 10)`, which should give `[]`. Then more cases, with the use of the made-up technology, with and without the tests in a sandbox, among them.
        """),
        L.task("Give the share of the needed evidence so far, at most 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_known():
    box_known = L.code_box("known", lines=8)
    box_known
    return (box_known,)


@app.cell(hide_code=True)
def check_known(box_known):
    result_known = L.check("known", box_known.value)
    result_known
    return (result_known,)


@app.cell(hide_code=True)
def hints_known():
    L.hints(
        "known",
        [
            "`total` is the use so far, `needed` the use that shows the harms well enough, and `shares` gets one share for each year. `min` gives the smaller of the numbers between its parentheses. Which two numbers should it compare?",
            "Check by hand with `known([30, 20], 40)`: after year 0, the use so far is 30, a share of 0.75 of 40; after year 1, it is 50, more than all of the 40 needed, so the share stops at 1. So the check expects `[0.75, 1]`.",
            "`        shares.append(min(___, ___ / ___))`",
        ],
        why="`min(1, total / needed)` gives the share of the needed evidence so far, and stops at 1 once the use adds up to more than `needed`. In the cases that the check shows first, the use never adds up to more than `needed`, so `total / needed` alone only shows up as wrong in the other cases, such as the made-up technology, whose use adds up to 767 thousand user-years by year 10.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_window():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The window

        `window(known, cost, enough, budget)` gives the years in which a law can still change the technology. `known` is a list of shares, like the list that your `known` gives, `cost` is a list with the millions of euros that a change would cost in each year, like `C.COST`, `enough` is the share at which a lawmaker knows enough, and `budget` is the most that a change may cost. The loop goes through the years with `for t in range(len(known)):`, where `range(len(known))` counts 0, 1, 2 and so on up to the last year, and `years.append(t)` adds year `t` to the list `years`. A year belongs to the window when enough is known and a change costs no more than the budget. `known[t]` is the share in year `t`, and `cost[t]` the cost in year `t`; `>=` means "at least", and `<=` means "at most". Replace the `...` with that condition.

        The check calls `window([0.5, 0.9, 1], [1, 2, 3], 0.8, 5)`, which should give `[1, 2]`. Then `window([0.9, 1], [1, 2], 0.8, 5)`, which should give `[0, 1]`, and `window([0.1, 0.5], [1, 2], 0.8, 5)`, which should give `[]`. Then more cases, with the made-up technology with and without a sandbox, and changes that cost more than the budget, among them.
        """),
        L.task("Keep a year only when enough is known and a change is affordable."),
    ])
    return


@app.cell(hide_code=True)
def exercise_window():
    box_window = L.code_box("window", lines=7)
    box_window
    return (box_window,)


@app.cell(hide_code=True)
def check_window(box_window):
    result_window = L.check("window", box_window.value)
    result_window
    return (result_window,)


@app.cell(hide_code=True)
def hints_window():
    L.hints(
        "window",
        [
            "`known[t]` is the share in year `t`, and `enough` the share at which enough is known; `cost[t]` is the cost in year `t`, and `budget` the most that a change may cost. Which word joins two conditions that must both hold?",
            "Check by hand with `window([0.8, 0.9], [5, 6], 0.8, 5)`: in year 0, enough is known and a change costs 5, just within the budget; in year 1, enough is known, but a change costs 6. So the check expects `[0]`.",
            "`        if ___[t] >= ___ and ___[t] <= ___:`",
        ],
        why="`known[t] >= enough and cost[t] <= budget` keeps a year only when both hold. In the cases that the check shows first, a change is affordable in every year, so `known[t] >= enough` alone only shows up as wrong in the other cases, such as the made-up technology without a sandbox, where a change costs 7 million euros by the year in which enough is known.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_start():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. When work must start

        `start_by(window, lag)` gives the last year in which work on a law can start and still take effect inside the window. `window` is a list of years, like the list that your `window` gives, and `lag` is the number of years that the law takes, from the start of the work until it takes effect. The loop goes through the years of the window with `for year in window:`, and `start = year - lag` is the year in which work must start for the law to take effect in year `year`. Work cannot start before year 0, the year in which the technology appears. `latest` begins as `None`, which here means "no start yet", and `latest = start` keeps a possible start; the loop goes from early years to late ones, so the last start it keeps is the latest. When no start is possible, `latest` stays `None`: the law comes too late. Replace the `...` with a condition: the start is not before year 0.

        The check calls `start_by([5], 1)`, which should give `4`. Then `start_by([2, 6], 3)`, which should give `3`, and `start_by([1, 7], 2)`, which should give `5`. Then more cases, with the window of the made-up technology with a sandbox and laws of 1 to 5 years among them.
        """),
        L.task("Keep every start from year 0 on, so that the last one stays."),
    ])
    return


@app.cell(hide_code=True)
def exercise_start():
    box_start = L.code_box("start_by", lines=8)
    box_start
    return (box_start,)


@app.cell(hide_code=True)
def check_start(box_start):
    result_start = L.check("start_by", box_start.value)
    result_start
    return (result_start,)


@app.cell(hide_code=True)
def hints_start():
    L.hints(
        "start_by",
        [
            "`start` is the year in which work must start for one year of the window. Which starts are possible, and which come too late?",
            "Check by hand with `start_by([3, 4], 2)`: a law that takes 2 years can start in year 1 to take effect in year 3, or in year 2 to take effect in year 4. The last of the two starts is year 2. So the check expects `2`.",
            "`        if ___ >= ___:`",
        ],
        why="`start >= 0` keeps every start from year 0 on, so the last one stays in `latest`. In the cases that the check shows first, only one start is possible, so a function that keeps the first possible start only shows up as wrong in the other cases, such as the window of the made-up technology with a sandbox, years 3 and 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sandbox():
    mo.md(r"""
    ### Exercise 4. What a sandbox changes

    Use the pictures of your `known`, `window` and `start_by`.
    """)
    return


@app.cell(hide_code=True)
def choice_sandbox_cell():
    choice_sandbox = L.choice(
        "sandbox",
        question="In the made-up technology, a sandbox adds test use in years 1 and 2. Which side of the Collingridge dilemma does it work on?",
        options={
            "right": "It learns about the harms while a change is still cheap",
            "cost": "It makes a change cheaper in later years",
            "law": "It makes a law take fewer years",
            "rules": "It lets firms skip the rules of the AI Act during the tests, so that they can sell sooner",
        },
        correct="right",
        why={
            "right": "Right: the tests bring evidence in years 1 and 2, so enough is known from year 3, when a change costs 2 million euros; what a change costs and how long a law takes stay the same. What could a lawmaker do where no sandbox helps?",
            "cost": "With a sandbox, a change costs the same as without one: 2 million in year 3, 7 million in year 5. What moves earlier instead?",
            "law": "A law of 2 years still takes 2 years with a sandbox. What does the sandbox change instead?",
            "rules": "A sandbox does not lift the law: the tests run under the supervision of a regulator, with safeguards in place. What does the sandbox add instead?",
        },
    )
    choice_sandbox
    return (choice_sandbox,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [CE marking: how EU product law works](/course/open/law-ce-marking?lang=en), you saw how the AI Act checks systems before the market; here you saw why the timing of rules like these is hard. By your `known`, enough is known from year 5 without a sandbox, and from year 3 with one. By your `window`, no year is open without a sandbox, and years 3 and 4 are open with one. By your `start_by`, work on a law that takes 2 years must start by year 2, when 70% of the needed evidence is in, and a law that takes 5 years comes too late. In *The Brussels effect*, you see how rules made in the EU can spread across the world.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sandbox, result_known, result_start, result_window):
    L.wrap_up(result_known, result_window, result_start, choice_sandbox)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
