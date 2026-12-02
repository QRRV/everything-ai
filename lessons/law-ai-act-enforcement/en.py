# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-enforcement. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-enforcement", "en")
    C = L.checks   # top_fine, max_fine and enforcer, the caps, the companies, the models and systems, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_school():
    quick_school = L.choice(
        "quick-school",
        question="A school puts cameras in its classrooms that read from the faces of pupils whether they pay attention. Which layer of the AI Act is that in?",
        options={
            "high": "High-risk, like all emotion recognition",
            "right": "Forbidden: it reads emotions at school, without a medical reason",
            "allowed": "Allowed with fewer rules: no one is identified",
            "police": "Forbidden only when the school shares the images with the police, since the bans of Article 5 are about law enforcement alone",
        },
        correct="right",
        why={
            "right": "Right: by Article 5(1)(f), emotion recognition at work and at school is forbidden, unless the system is meant for medical or safety reasons. Who checks that a school keeps to this ban?",
            "high": "Emotion recognition is high-risk in most places, but at work and at school Article 5 goes further. What does point (f) say? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "allowed": "The ban of point (f) is about reading emotions, whether or not anyone is identified. What does point (f) say? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "police": "Only point (h) is about law enforcement; the ban on emotion recognition holds for everyone at work and at school. What does point (f) say? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
        },
    )
    quick_school
    return (quick_school,)


@app.cell(hide_code=True)
def quick_check_replay():
    quick_replay = L.choice(
        "quick-replay",
        question="A day after a riot, the police search the recordings of the street cameras with face recognition, to find the suspects. Which layer of the AI Act is that in?",
        options={
            "forbidden": "Forbidden: face recognition by the police",
            "right": "High-risk: point (h) is about live identification",
            "allowed": "Allowed with fewer rules: it is verification",
            "scrape": "Forbidden, since searching recordings for faces counts as the untargeted scraping of facial images under point (e)",
        },
        correct="right",
        why={
            "right": "Right: point (h) of Article 5 forbids live identification in public, and identification afterward on recordings is high-risk by point 1 of Annex III. Whom could you complain to if you thought the police broke the rules?",
            "forbidden": "Point (h) forbids live identification in a public space, with three exceptions; a search afterward, on recordings, is not live. What does point (h) say about the time? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "allowed": "Verification confirms that one person is who that person claims to be; this search compares the faces of many people with a list. Which layer is identification afterward in? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "scrape": "Point (e) is about building a face database by collecting faces without a target; this search looks for specific suspects. What does point (h) say about the time? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
        },
    )
    quick_replay
    return (quick_replay,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In the lessons on the AI Act so far, you read what the Act forbids, which systems are high-risk, and what people must be told. A rule only matters when someone checks it, and when breaking it costs more than keeping it. In [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en), you saw the bans on faces and bodies; in this lesson, you find out who checks them, how high a fine can go, and what you can do yourself when an AI system decides about you. You write functions for the caps of Article 99 and for who supervises a model or a system.

    **An everyday example.** A parking fine of 100 euros hurts a student, while a large company pays it without noticing. A fine that should stop a company from breaking a rule has to grow with the company, and the AI Act ties its fines to what a company sells in a year.
    """)
    return


@app.cell(hide_code=True)
def predict_giant():
    guess_giant = L.guess(
        "giant",
        question="A company that sells for 100 billion euros a year, worldwide, puts a system on the market that Article 5 forbids. What is the highest fine the AI Act allows? Answer before you read on.",
        options={
            "fixed": "35 million euros, the same for everyone",
            "right": "7 billion euros, 7% of its turnover",
            "eu": "7% of what it sells in the EU alone",
            "warning": "Only a warning the first time, since the AI Act gives every company one chance to take a forbidden system off the market",
        },
        reveal="**7 billion euros.** By Article 99(3), breaking a ban of Article 5 costs up to 35 million euros or 7% of the company's total worldwide turnover of the previous financial year, whichever is higher. 7% of 100 billion is 7 billion euros, two hundred times the fixed amount. For such a company, 35 million euros would be a small cost of doing business. In Exercise 1, you write the function for this cap.",
    )
    guess_giant
    return (guess_giant,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who checks.** By Article 70, each EU country sets up or designates "at least one notifying authority and at least one market surveillance authority", and makes a market surveillance authority its single point of contact; their contact details had to be public by 2 August 2025. A market surveillance authority checks whether the AI systems on the market follow the AI Act: it can ask for documents, impose fines and order a system off the market. For general-purpose AI models, such as a large language model, the European Commission supervises the providers itself, through its AI Office, which Article 64 sets up in these words: "The Commission shall develop Union expertise and capabilities in the field of AI through the AI Office." Since the Digital Omnibus on AI, by Article 75, "The AI Office shall be exclusively competent" for two groups of AI systems as well: a system built on a general-purpose AI model of the same provider, and a system that is or is part of a very large online platform or search engine. The first group has exceptions, which stay with the countries: systems in products of Annex I, such as toys; in critical infrastructure; for law enforcement, border management and financial institutions; and for the courts. Notified bodies, which you met with the CE marking, check some high-risk systems before they reach the market, and do not supervise the market. In the course, `C.ITEMS` holds fourteen models and systems, and the picture shows who does what.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Fines.** By Article 99, each country sets its own penalties, which "shall be effective, proportionate and dissuasive", and the Act caps the fines in three steps. Breaking a ban of Article 5 costs up to 35 million euros or 7% of the company's total worldwide turnover of the previous financial year, "whichever is higher". Breaking another duty, such as those of providers and deployers or the duties of Article 50, costs up to 15 million euros or 3%. Giving "incorrect, incomplete or misleading information" to the authorities or to notified bodies costs up to 7.5 million euros or 1%. These are caps: the authority weighs how serious the breach was and how long it lasted, the size of the company, whether it cooperated, and whether it acted on purpose. Article 99 applies since 2 August 2025. Providers of general-purpose AI models are fined by the Commission itself, up to 3% or 15 million euros, whichever is higher, by Article 101, from 2 August 2026. In the course, `C.RULES` holds the three caps of Article 99, in millions of euros. In Exercise 1, `top_fine(kind, turnover)` gives the cap for a large company.
        """),
        mo.md(r"""
        **Small companies.** For small and medium-sized enterprises, SMEs, start-ups among them, Article 99(6) turns the rule around: each fine goes up to the percentage or the amount, "whichever thereof is lower". In the EU, an SME employs fewer than 250 people and has a turnover of no more than 50 million euros, or a balance sheet total of no more than 43 million. The Digital Omnibus on AI added paragraph 6a for small mid-caps: companies that are not SMEs, employ fewer than 750 people, and have a turnover of no more than 150 million euros, or a balance sheet total of no more than 129 million. For them, the lower of the two holds for paragraphs 4 and 5, but not for the bans of paragraph 3. In the course, a company is a dictionary with the keys `"name"`, `"turnover"` and `"size"`, and `C.FIRMS` holds eight of them. In Exercise 2, `max_fine(kind, firm)` follows paragraphs 6 and 6a, and in Exercise 3, `enforcer(item)` says who supervises a model or a system.
        """),
        mo.md(r"""
        **Complaints and explanations.** By Article 85, anyone can complain to a market surveillance authority: "any natural or legal person having grounds to consider that there has been an infringement". The authority takes complaints into account in its checks, and by Article 75a the AI Office may open an investigation after a complaint as well. A complaint does not replace a court: other administrative and legal routes stay open. Article 86 gives a right to explanation. When a deployer takes a decision on the basis of the output of a high-risk system of Annex III, apart from the critical infrastructure of point 2, and the decision has legal effects or affects a person in a similarly significant way that the person considers harmful to health, safety or fundamental rights, that person can ask the deployer for "clear and meaningful explanations of the role of the AI system in the decision-making procedure", and for the main elements of the decision. Article 86 applies only where other EU law, such as the GDPR, does not already give that right.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **market surveillance authority** | MAR-kit sur-VAY-lunss aw-THOR-i-tee | a national body that checks whether AI systems on the market meet the AI Act; it can ask for documentation, impose fines and order a system to be withdrawn | `"national"` |
        | **AI Office** | ay-EYE OF-iss | the office within the European Commission that supervises general-purpose AI models and, since the Digital Omnibus on AI, some AI systems built on them, and that supports the enforcement of the AI Act | `"office"` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The amounts are caps, not prices: a real fine depends on the case, and each country sets its own rules below them. Who supervises what is simplified: the AI Office supervises providers, and deployers only when they belong to the same company as the provider."),
        L.watch_out("A turnover is what a company sells in a year, not its profit. The percentages of Article 99 are of the total worldwide annual turnover, so a company with a small office in the EU still risks a share of everything it sells across the world."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the cap of a fine, and who supervises:

    1. Which rule was broken? A ban of Article 5 is paragraph 3, another duty paragraph 4, and wrong information paragraph 5.
    2. Take the percentage of the total worldwide annual turnover of the previous financial year.
    3. For a large company, the cap is the higher of the amount and that share.
    4. For an SME, it is the lower of the two; for a small mid-cap, the lower for paragraphs 4 and 5, and the higher for a ban.
    5. Is it a general-purpose AI model, a very large platform or search engine, or a system on a model of the same provider outside the exceptions? Then the AI Office supervises it; in every other case, a market surveillance authority of a country does.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.RULES` holds the three caps of Article 99: for each kind of breach, `"ban"`, `"duty"` and `"info"`, a dictionary with `"amount"`, the fixed amount in millions of euros, and `"percent"`, the percentage of the turnover. `C.FIRMS` holds eight companies, made up by the course: `"name"` holds the name, `"turnover"` the total worldwide annual turnover of the previous financial year in millions of euros, and `"size"` is `"sme"` for an SME, `"smc"` for a small mid-cap or `"large"`. Run the cell.
    """)
    return


@app.cell
def example_fines():
    _rule = C.RULES["duty"]
    _firm = C.FIRMS[3]
    print(_rule, _firm)
    print(_firm["turnover"] * _rule["percent"] / 100)
    print(max(4, 9), min(4, 9))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.RULES["duty"]` is a dictionary itself, so `_rule["percent"]` gives `3`. The camera maker is a small mid-cap with a turnover of 120 million euros, and 3% of 120 million is `120 * 3 / 100`: you multiply by the percentage and divide by 100, which gives `3.6`, or 3.6 million euros. `max` gives the higher of two numbers, and `min` the lower, so the last line prints `9 4`. For another duty, 3.6 million is less than 15 million, so by paragraph 6a the camera maker's cap is 3.6 million euros, where a large company with the same turnover would risk up to 15 million. In Exercise 1, you write `top_fine`, in Exercise 2, `max_fine`, and in Exercise 3, `enforcer`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_top_fine():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The cap for a large company

        `top_fine(kind, turnover)` gives the cap of Article 99 for a large company, in millions of euros. `kind` is `"ban"`, `"duty"` or `"info"`, and `turnover` is the total worldwide annual turnover of the previous financial year, in millions of euros. In the box, `RULES` is the course's table of the three caps, the same as `C.RULES`: `amount` holds the fixed amount, and `percent` the percentage. Replace the `...` with an expression that gives the higher of `amount` and `percent` percent of `turnover`.

        The check calls `top_fine("ban", 2000)`, which should give `140`. Then `top_fine("duty", 1000)`, which should give `30`, and `top_fine("info", 5000)`, which should give `50`. Then more cases, with turnovers from 1 million to 100 billion euros among them.
        """),
        L.task("Make `top_fine` give the higher of the fixed amount and the percentage of the turnover."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top_fine():
    box_top_fine = L.code_box("top_fine", lines=5)
    box_top_fine
    return (box_top_fine,)


@app.cell(hide_code=True)
def check_top_fine(box_top_fine):
    result_top_fine = L.check("top_fine", box_top_fine.value)
    result_top_fine
    return (result_top_fine,)


@app.cell(hide_code=True)
def hints_top_fine():
    L.hints(
        "top_fine",
        [
            "`amount` is the fixed amount in millions of euros, and `percent` the percentage of the turnover. A percentage of `turnover` is `turnover` times `percent`, divided by 100, and `max` gives the higher of two numbers: which two numbers go between its parentheses?",
            "Check by hand with `top_fine(\"ban\", 100)`, a company with a turnover of 100 million euros: 7% of 100 million is 7 million, less than the fixed 35 million. So the check expects `35`.",
            "`    return ___(amount, turnover * ___ / ___)`",
        ],
        why="`max(amount, turnover * percent / 100)` gives the higher of the two caps, as \"whichever is higher\" asks. In the cases that the check shows first, the percentage is always above the amount, so leaving out `max` and the amount only shows up as wrong in the other cases, such as a company with a turnover of 100 million euros.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_max_fine():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Small companies

        `max_fine(kind, firm)` gives the cap for the company `firm`, a dictionary like the ones in `C.FIRMS`, and `turnover` holds `firm["turnover"]`. `firm["size"]` is `"sme"` for an SME, `"smc"` for a small mid-cap and `"large"` for a large company. In the box, `low_fine(kind, turnover)` gives the lower of the amount and the percentage, and `top_fine(kind, turnover)` the higher: both are the course's own functions, so a slip in Exercise 1 does not carry over. Replace the `...` with the condition for the lower of the two: an SME, or a small mid-cap when `kind` is not `"ban"`.

        The check calls `max_fine("ban", C.FIRMS[6])`, which should give `140`. Then `max_fine("ban", C.FIRMS[1])`, which should give `2.8`, and `max_fine("duty", C.FIRMS[5])`, which should give `24`. Then more cases, with all eight companies of `C.FIRMS` and all three kinds among them.
        """),
        L.task("Give the condition for the lower of the two: an SME, or a small mid-cap for a breach that is not a ban."),
    ])
    return


@app.cell(hide_code=True)
def exercise_max_fine():
    box_max_fine = L.code_box("max_fine", lines=6)
    box_max_fine
    return (box_max_fine,)


@app.cell(hide_code=True)
def check_max_fine(box_max_fine):
    result_max_fine = L.check("max_fine", box_max_fine.value)
    result_max_fine
    return (result_max_fine,)


@app.cell(hide_code=True)
def hints_max_fine():
    L.hints(
        "max_fine",
        [
            "`firm[\"size\"]` holds the size of the company, and `==` asks whether it is `\"sme\"` or `\"smc\"`. `kind != \"ban\"` asks whether the breach is not a ban: which word joins the two parts for a small mid-cap, and which word makes either an SME or that pair enough?",
            "Check by hand with `max_fine(\"ban\", C.FIRMS[3])`, the camera maker: a small mid-cap with a turnover of 120 million euros. Paragraph 6a leaves the bans out, so the higher of 35 million and 8.4 million holds. So the check expects `35`.",
            "`    if firm[___] == ___ or firm[___] == ___ and kind != ___:`",
        ],
        why="`firm[\"size\"] == \"sme\" or firm[\"size\"] == \"smc\" and kind != \"ban\"` asks paragraphs 6 and 6a at once: an SME always gets the lower of the two, a small mid-cap only for paragraphs 4 and 5. Python joins with `and` before `or`, so no brackets are needed. In the cases that the check shows first, no company is a small mid-cap, so leaving out the second part, or its exception for bans, only shows up as wrong in the other cases, such as the camera maker.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_enforcer():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who supervises

        `enforcer(item)` gives `"office"` when the AI Office supervises the model or system `item`, and `"national"` when a market surveillance authority of a country does. `item` is a dictionary like the ones in `C.ITEMS`. The first `if` already gives `"office"` for a general-purpose AI model, where `item["what"]` is `"model"`, and for a very large platform or search engine, where `item["platform"]` is `True`. `item["own_model"]` is `True` for a system built on a general-purpose AI model of the same provider, and `item["area"]` holds the field of an exception, one of `excepted`, or `""` for none. Replace the `...` with the condition of the second group: a system on a model of the same provider, outside the exceptions.

        The check calls `enforcer(C.ITEMS[1])`, which should give `"office"`. Then `enforcer(C.ITEMS[2])`, which should give `"national"`, and `enforcer(C.ITEMS[0])`, which should give `"office"`. Then more cases, with all fourteen models and systems of `C.ITEMS` among them.
        """),
        L.task("Give the condition of the second group: a system on a model of the same provider, outside the exceptions."),
    ])
    return


@app.cell(hide_code=True)
def exercise_enforcer():
    box_enforcer = L.code_box("enforcer", lines=8)
    box_enforcer
    return (box_enforcer,)


@app.cell(hide_code=True)
def check_enforcer(box_enforcer):
    result_enforcer = L.check("enforcer", box_enforcer.value)
    result_enforcer
    return (result_enforcer,)


@app.cell(hide_code=True)
def hints_enforcer():
    L.hints(
        "enforcer",
        [
            "`item[\"own_model\"]` is `True` for a system on a general-purpose AI model of the same provider. `item[\"area\"]` holds the field of an exception, and `not in` asks whether a value is missing from the list `excepted`: which word joins the two parts?",
            "Check by hand with `enforcer(C.ITEMS[5])`, the police photo search: built on a model of the same provider, but for law enforcement, one of the exceptions. So the check expects `\"national\"`.",
            "`    if item[___] and item[___] not in ___:`",
        ],
        why="`item[\"own_model\"] and item[\"area\"] not in excepted` asks both parts of Article 75(1)(a): a system on a model of the same provider, and none of the exceptions. In the cases that the check shows first, no system is in a field of an exception, so leaving out `item[\"area\"] not in excepted` only shows up as wrong in the other cases, such as the police photo search.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A refused loan

    Article 86 is not about fines, but about a person who meets a high-risk system. Rating how likely a person is to pay back a loan is in point 5 of Annex III.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A bank refuses your loan after a high-risk system rated how likely you are to pay it back. What does Article 86 let you ask for, and from whom?",
        options={
            "right": "Explanations of the role the system played, from the bank",
            "code": "The source code of the system, from its provider",
            "nothing": "Nothing: a person at the bank signed the decision",
            "fine": "A fine for the bank, paid out to you, since refusing a loan with a high-risk system breaks the AI Act",
        },
        correct="right",
        why={
            "right": "Right: the bank is the deployer, and Article 86 gives you clear and meaningful explanations of the role of the system and the main elements of the decision. Where could you go if you think the bank broke the AI Act?",
            "code": "Article 86 asks for explanations, not for code, and it asks them of the deployer that took the decision. Who took the decision here?",
            "nothing": "Article 86 is about a decision that a deployer takes on the basis of the output of a high-risk system, and the bank took its decision that way. What may you ask the bank for?",
            "fine": "A fine goes to the state, within the caps of Article 99, and a high-risk system may be used when it follows the rules. What may you ask the bank for?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en), you saw which uses of faces and bodies the AI Act forbids; here you saw what breaking such a ban can cost, and who checks it. By your `top_fine`, the percentage decides the cap above a turnover of 500 million euros for a ban or another duty, and above 750 million for wrong information. By your `max_fine`, 13 of the 24 caps of `C.FIRMS` use the lower of the two: the chatbot start-up risks at most 140,000 euros for a ban, and the online shop 140 million. By your `enforcer`, the AI Office supervises five of the fourteen models and systems, and the countries the other nine. In *The GDPR meets AI: models, lawful bases and enforcement*, you see how the data protection rules of the EU apply to AI, and how regulators have already acted.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_enforcer, result_max_fine, result_top_fine):
    L.wrap_up(result_top_fine, result_max_fine, result_enforcer, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
