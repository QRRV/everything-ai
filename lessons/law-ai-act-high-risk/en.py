# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-high-risk. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-high-risk", "en")
    C = L.checks   # way_out, high_risk and high_risk_names, the systems, areas and tasks, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_retrain():
    quick_retrain = L.choice(
        "quick-retrain",
        question="A logistics firm uses a CV screener, a high-risk system, and retrains it in a way that its provider did not plan; the screener stays high-risk. Who is the provider of the retrained screener?",
        options={
            "maker": "The firm that made the screener",
            "right": "The logistics firm, which made the change",
            "both": "Both, each for half of the duties",
            "nobody": "Nobody, since a changed system falls outside the AI Act until the firm that made it checks it again and places it on the market as a new version",
        },
        correct="right",
        why={
            "right": "Right: by Article 25(1)(b), a substantial modification that keeps a system high-risk makes the party that makes it the provider. Article 25 only applies to high-risk systems: how does a system become one?",
            "maker": "By Article 25(2), the firm that made the screener stops being its provider after such a change. Who made the change? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
            "both": "Article 25 moves the whole role of provider, and the provider before it only has to help. Who made the change? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
            "nobody": "The Act keeps covering the changed system, and Article 25 says who its provider is. Who made the change? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
        },
    )
    quick_retrain
    return (quick_retrain,)


@app.cell(hide_code=True)
def quick_check_two_roles():
    quick_two_roles = L.choice(
        "quick-two-roles",
        question="A hospital builds its own triage system and uses it in its emergency department. Which roles does the hospital have under the AI Act?",
        options={
            "deployer": "Only deployer: it uses the system",
            "right": "Both provider and deployer",
            "provider": "Only provider",
            "none": "None, since a hospital that builds a system for its own wards never places it on the market, and the Act only covers systems that are sold",
        },
        correct="right",
        why={
            "right": "Right: the hospital develops the system and puts it into service under its own name, and it uses the system at work. A provider of a high-risk system has the most duties: is a system for emergency triage high-risk?",
            "deployer": "Using the system makes the hospital its deployer, and building it adds a second role. Which one? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
            "provider": "Building the system and putting it into service makes the hospital its provider, and using it at work adds a second role. Which one? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
            "none": "Putting a system into service for its own use counts as well as placing it on the market. Which two roles follow? See [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en).",
        },
    )
    quick_two_roles
    return (quick_two_roles,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most duties of the AI Act are for high-risk systems: their providers have to manage risks, use data of good quality, keep logs, write instructions and let people oversee the system, and their deployers have duties of their own, as you saw in [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en). Whether a system is high-risk is the first question a firm asks about it, and Article 6 answers it with two lists and a way out. In this lesson, you read Article 6 and Annex III, and you write functions that say whether a system of Annex III has the way out, whether a system is high-risk, and which systems in a list are.

    **An everyday example.** Think of a pharmacy. Most medicines are on the open shelf, and some are on a list: those come only with a prescription and the questions of the pharmacist. The list does not name every pill one by one: it names kinds of medicine and what they are for, and a weak form of a listed medicine can still be on the open shelf. Annex III is such a list for AI, and Article 6(3) says when a listed use stays on the open shelf.
    """)
    return


@app.cell(hide_code=True)
def predict_fraud():
    guess_fraud = L.guess(
        "fraud",
        question="A bank uses two AI systems: one scores whether people who apply for a loan can pay it back, the other flags card payments that look like fraud. Which of the two does Annex III make high-risk? Answer before you read on.",
        options={
            "both": "Both: the bank uses them on its customers",
            "right": "Only the credit scorer",
            "fraud": "Only the fraud detector",
            "none": "Neither, since a bank is a private firm, and Annex III only covers systems that public authorities use for their services and benefits",
        },
        reveal="**Only the credit scorer.** Point 5 of Annex III, \"Access to and enjoyment of essential private services and essential public services and benefits\", names systems that evaluate the creditworthiness of people or give them a credit score, except systems used to detect financial fraud. A loan can decide whether someone can buy a home or start a business; a fraud detector flags payments, and does not decide who gets credit. In Exercise 2, you write the function that says whether a system is high-risk.",
    )
    guess_fraud
    return (guess_fraud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two routes.** Article 6 gives two routes by which an AI system becomes high-risk. The first, in paragraph 1, runs through products: a system is high-risk when it is a safety component of a product, or is itself a product, "covered by the Union harmonisation legislation listed in Annex I", and that product has to undergo a third-party conformity assessment before it is placed on the market. Annex I lists EU laws on the safety of products, among them the laws on toys, lifts and medical devices. Since the Digital Omnibus, a system used only for something other than safety, such as helping users, making a product run better or checking quality, is not a safety component, unless its failure would put health or safety in danger. The second route, in paragraph 2: "AI systems referred to in Annex III shall be considered to be high-risk". Annex III lists uses in eight areas: biometrics; critical infrastructure, such as water, gas, electricity and road traffic; "Education and vocational training"; "Employment, workers' management and access to self-employment"; essential private and public services and benefits, such as credit and emergency triage; law enforcement; migration, asylum and border control; and "Administration of justice and democratic processes". In the course, a system is a dictionary with the keys `"name"`, `"annex_i"`, `"third_party"`, `"area"`, `"task"` and `"profiling"`, and `C.ANNEX_III` holds the eight areas as short words.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The way out.** Not every system in an area of Annex III is high-risk. By Article 6(3), a system of Annex III is not high-risk when it poses no significant risk of harm to health, safety or fundamental rights, including by not materially influencing the outcome of a decision, and that holds when it only does one of four small tasks: (a) a narrow procedural task, such as sorting documents by type; (b) improving the result of an activity that a person already finished, such as the wording of a report; (c) detecting patterns in decisions, or departures from earlier patterns, without replacing or influencing the human assessment without proper human review; (d) a task that prepares an assessment, such as indexing files. The last line of the paragraph closes the way out again: a system of Annex III "shall always be considered to be high-risk where the AI system performs profiling of natural persons". Profiling means using personal data to evaluate aspects of a person, for example to predict how that person will do at work or behave. By Article 6(4), a provider that takes the way out writes down its assessment before it places the system on the market, registers the system, and shows the documents to the authorities when they ask. In Exercise 1, `way_out(system)` says whether a system has this way out, and in Exercise 2, `high_risk(system, annex_iii)` follows both routes.
        """),
        mo.md(r"""
        **When the rules apply.** In general, the AI Act applies from 2 August 2026, and the Digital Omnibus moved the rules for high-risk systems to later dates: from "2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III", and from 2 August 2028 for the systems of Annex I. Article 6(5) asks the Commission for guidelines with practical examples of systems that are high-risk and systems that are not. Whether a system is high-risk also decides when Article 25 can move the role of provider, as you saw in [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en). In Exercise 3, `high_risk_names(systems, annex_iii)` gives the names of the high-risk systems in a list.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **high-risk AI system** | HY-risk ay-eye SIS-tum | an AI system that the AI Act allows on the market only under strict requirements, because it can seriously affect health, safety or fundamental rights, for example in hiring, education, credit or law enforcement | `high_risk(system, annex_iii)` |
        | **Annex III** | AN-eks THREE | the annex of the AI Act that lists the uses of AI that make a system high-risk, in eight areas such as employment, education, essential services and law enforcement; a system for such a use can still fall outside if it only does a small task and profiles nobody | `C.ANNEX_III` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The keys of a system are a simplification: whether a use falls in an area of Annex III, whether a task is narrow, or whether a system profiles people can take a lawyer to answer, and Annex III names its uses in more detail than eight words, with exceptions such as the systems that detect financial fraud."),
        L.watch_out("High-risk does not mean forbidden. A high-risk system may be placed on the market and used, under the requirements of Chapter III: its provider manages its risks, uses data of good quality, writes technical documentation, keeps logs, lets people oversee the system and has it checked before it goes on the market, and its deployer has the duties you saw in the lesson on roles. Only a few uses are forbidden outright, by Article 5."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To tell whether an AI system is high-risk:

    1. Check the first route: is the system a safety component of a product of Annex I, or such a product, that a third party has to check before it goes on the market? Then it is high-risk.
    2. Otherwise, find the area of its use in Annex III. A use outside the eight areas is not high-risk under Article 6.
    3. For a use in Annex III: does the system profile people? Then it is high-risk, whatever its task.
    4. If it profiles nobody: does it only do one of the four small tasks of Article 6(3)? Then it is not high-risk, and its provider writes down why. Otherwise it is high-risk.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SYSTEMS` holds twelve systems, made up by the course. Each is a dictionary: `"name"` holds its name; `"annex_i"` and `"third_party"` say whether it is part of a product of Annex I and whether a third party has to check that product; `"area"` holds the area of Annex III that its use falls in, or an empty string for none; `"task"` holds `"influences"` for a system that sways the decision, or one of the four small tasks; and `"profiling"` says whether it profiles people. `C.ANNEX_III` holds the eight areas, and `C.TASKS` the five tasks. Run the cell.
    """)
    return


@app.cell
def example_systems():
    _system = C.SYSTEMS[10]
    print(_system)
    print(_system["area"] in C.ANNEX_III, _system["area"] in ["education", "employment"])
    print(_system["profiling"] or _system["annex_i"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The case indexer is used in the area `"justice"`. `in` asks whether a value is in a list: `"justice"` is one of the eight areas of `C.ANNEX_III`, so the first answer is `True`, and it is not in the list `["education", "employment"]`, so the second is `False`. `or` gives `True` when at least one of its two sides is `True`: the case indexer profiles nobody and is not a product of Annex I, so both sides are `False`, and so is the answer. `and` gives `True` only when both sides are `True`, and `not` turns `True` into `False`. In Exercise 1, you write `way_out`, in Exercise 2, `high_risk`, and in Exercise 3, `high_risk_names`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_way_out():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A way out of Annex III

        `way_out(system)` gives `True` when a system of Annex III has the way out of Article 6(3), and `False` otherwise. `system` is a dictionary like the ones in `C.SYSTEMS`. The list `ways` holds the four small tasks, and a system has the way out when its task, `system["task"]`, is one of them and it profiles nobody, so that `system["profiling"]` is `False`. Replace the `...` with that condition.

        The check calls `way_out(C.SYSTEMS[7])`, which should give `True`. Then `way_out(C.SYSTEMS[1])`, which should give `False`, and `way_out(C.SYSTEMS[0])`, which should give `False`. Then more cases, with the twelve systems of `C.SYSTEMS` and ten kinds of system among them.
        """),
        L.task("Give a system a way out when its task is one of the four in `ways` and it profiles nobody."),
    ])
    return


@app.cell(hide_code=True)
def exercise_way_out():
    box_way_out = L.code_box("way_out", lines=6)
    box_way_out
    return (box_way_out,)


@app.cell(hide_code=True)
def check_way_out(box_way_out):
    result_way_out = L.check("way_out", box_way_out.value)
    result_way_out
    return (result_way_out,)


@app.cell(hide_code=True)
def hints_way_out():
    L.hints(
        "way_out",
        [
            "`system[\"task\"]` holds the task of the system, `ways` the four small tasks, and `in` asks whether a value is in a list. `system[\"profiling\"]` is `True` for a system that profiles people, and the last line of Article 6(3) takes the way out away from such a system: which word turns `True` into `False`, and which word joins the two parts?",
            "Check by hand with `way_out(C.SYSTEMS[11])`, the risk profiler: it prepares an assessment for the police, one of the four small tasks, and it profiles people, so the last line of Article 6(3) takes the way out away. So the check expects `False`.",
            "`    if system[___] in ___ and not system[___]:`",
        ],
        why="`system[\"task\"] in ways and not system[\"profiling\"]` asks both parts of Article 6(3): one of the four small tasks, and no profiling. In the cases that the check shows first, the only system with a small task profiles nobody, so leaving out `not system[\"profiling\"]` only shows up as wrong in the other cases, such as the risk profiler.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_high_risk():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The two routes of Article 6

        `high_risk(system, annex_iii)` gives `True` when Article 6 makes the system `system` high-risk, and `False` otherwise; `annex_iii` is a list of areas, such as `C.ANNEX_III`. The first `if` is the route of Annex I: a part of a product that a third party has to check. The second route is Annex III: the area of the system, `system["area"]`, is in `annex_iii`, and the system has no way out. In the box, `way_out` is the course's own version of Exercise 1, so a slip there does not carry over. Replace the `...` with the condition of the second route.

        The check calls `high_risk(C.SYSTEMS[0], C.ANNEX_III)`, which should give `True`. Then `high_risk(C.SYSTEMS[2], C.ANNEX_III)`, which should give `False`, and `high_risk(C.SYSTEMS[5], C.ANNEX_III)`, which should give `True`. Then more cases, with all twelve systems among them.
        """),
        L.task("Make a system high-risk when its area is in `annex_iii` and it has no way out."),
    ])
    return


@app.cell(hide_code=True)
def exercise_high_risk():
    box_high_risk = L.code_box("high_risk", lines=7)
    box_high_risk
    return (box_high_risk,)


@app.cell(hide_code=True)
def check_high_risk(box_high_risk):
    result_high_risk = L.check("high_risk", box_high_risk.value)
    result_high_risk
    return (result_high_risk,)


@app.cell(hide_code=True)
def hints_high_risk():
    L.hints(
        "high_risk",
        [
            "`system[\"area\"]` holds the area of the system, and `in` asks whether it is in the list `annex_iii`. In the box, `way_out` takes the system and gives `True` for a system with the way out of Article 6(3), and such a system is not high-risk: which word turns that answer around, and which word joins the two parts?",
            "Check by hand with `high_risk(C.SYSTEMS[7], C.ANNEX_III)`, the document sorter: it is used in the area `\"migration\"`, one of the eight areas, and it only sorts visa files by type, a narrow procedural task, and profiles nobody. So the check expects `False`.",
            "`    if system[___] in ___ and not ___(___):`",
        ],
        why="`system[\"area\"] in annex_iii and not way_out(system)` asks both parts of the second route: an area of Annex III, and no way out. In the cases that the check shows first, every system in an area of Annex III sways the decision, so leaving out `not way_out(system)` only shows up as wrong in the other cases, such as the document sorter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_names():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The high-risk systems in a list

        `high_risk_names(systems, annex_iii)` gives the names of the systems in the list `systems` that are high-risk, in their order. In the box, `high_risk` is the course's own version of Exercise 2. A list comprehension such as `[n * 2 for n in numbers if n > 0]` builds a list in one line: the part before `for` says what goes into the list, and the part after `if` which items are kept. Replace the `...` with a list comprehension that gives `system["name"]` for each system that `high_risk` calls high-risk with `annex_iii`.

        The check calls `high_risk_names(C.SYSTEMS[:3], C.ANNEX_III)`, which should give `["CV ranker", "exam grader"]`. Then `high_risk_names(C.SYSTEMS[3:5], C.ANNEX_III)`, which should give `["credit scorer", "grid balancer"]`, and `high_risk_names(C.SYSTEMS[:5], ["education"])`, which should give `["exam grader"]`. Then more cases, with all twelve systems and an empty list among them.
        """),
        L.task("Give the names of the systems in `systems` that `high_risk` calls high-risk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_names():
    box_names = L.code_box("high_risk_names", lines=3)
    box_names
    return (box_names,)


@app.cell(hide_code=True)
def check_names(box_names):
    result_names = L.check("high_risk_names", box_names.value)
    result_names
    return (result_names,)


@app.cell(hide_code=True)
def hints_names():
    L.hints(
        "high_risk_names",
        [
            "In a list comprehension, `for system in systems` goes through the list `systems`, the part before `for` is what goes into the new list, here the name of each system, and the part after `if` decides which systems are kept. In the box, `high_risk` takes one system and the list `annex_iii`, and gives `True` for a high-risk system: what goes before `for`, and what goes after `if`?",
            "Check by hand with `high_risk_names(C.SYSTEMS[5:8], C.ANNEX_III)`: the lift controller and the scan reader are parts of products of Annex I that a third party checks, and the document sorter only does a narrow procedural task. So the check expects `[\"lift controller\", \"scan reader\"]`.",
            "`    return [system[___] for system in ___ if ___(system, ___)]`",
        ],
        why="`[system[\"name\"] for system in systems if high_risk(system, annex_iii)]` keeps each system that Article 6 makes high-risk, through either route, and gives its name. In the cases that the check shows first, every system in an area of Annex III is high-risk and no system is a product of Annex I, so asking `system[\"area\"] in annex_iii` alone only shows up as wrong in the other cases, such as the lift controller and the document sorter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A system that profiles applicants

    Use the pictures of your `way_out`, `high_risk` and `high_risk_names`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A firm sells employers a system that reads job applications and writes, for each applicant, a profile of their skills and personality from their data, for the recruiter, who then decides. The firm says the system only prepares the decision. Is the system high-risk, and from when do the rules for it apply?",
        options={
            "right": "Yes: it profiles people, so the way out does not apply; from 2 December 2027",
            "prepares": "No: it only prepares the decision of the recruiter",
            "human": "No, since a person makes the final decision",
            "later": "Only once a national authority puts the system on a list of its own, since the AI Act leaves it to each member state to say which systems in hiring count as high-risk",
        },
        correct="right",
        why={
            "right": "Right: hiring is in point 4 of Annex III, and a system that profiles people is always high-risk by the last line of Article 6(3), even when it only prepares a decision. Its rules apply from 2 December 2027. Which duties does the firm then have as its provider?",
            "prepares": "Preparing an assessment is one of the four small tasks, and the last line of Article 6(3) closes the way out for a system that profiles people. What does this system do with the data of each applicant?",
            "human": "A person who decides at the end does not take a system out of Annex III; the way out asks about its task and about profiling. What does this system do with the data of each applicant?",
            "later": "Annex III is part of the AI Act itself, and the same in every member state. Which area of Annex III is hiring?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Provider, deployer, importer: roles in the value chain](/course/open/law-ai-act-roles?lang=en), you saw who has which role around an AI system; here you saw when a system is high-risk, and so when the heaviest duties of those roles apply. By your `way_out`, four of the ten kinds of system have a way out of Annex III, the four small tasks without profiling. By your `high_risk`, seven of the twelve systems are high-risk, two through Annex I and five through Annex III. By your `high_risk_names`, the risk profiler is on the list although it only prepares an assessment, since it profiles people. In *Telling people: transparency duties for chatbots and deepfakes*, you look at duties for systems with and without a high risk.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_high_risk, result_names, result_way_out):
    L.wrap_up(result_way_out, result_high_risk, result_names, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
