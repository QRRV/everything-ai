# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-transparency-artifacts. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-transparency-artifacts", "en")
    C = L.checks   # score, due and missing, the index, the labs, the models and the register of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en) and [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_dpia():
    quick_dpia = L.choice(
        "quick-dpia",
        question="`dpia(projects)` gave the names of the plans with two or more criteria. What does `dpia({\"camera wall\": [\"monitoring\", \"large scale\", \"new technology\"], \"app\": [\"new technology\"]})` give?",
        options={
            "app": "`[\"app\"]`",
            "right": "`[\"camera wall\"]`",
            "both": "`[\"camera wall\", \"app\"]`",
            "none": "`[]`, since a plan needs exactly two criteria, and the camera wall meets three while the app meets one",
        },
        correct="right",
        why={
            "right": "Right: the camera wall meets three criteria, and three is two or more; the app meets one. An assessment like a DPIA mostly stays inside the organization. How do people outside find out what a system does?",
            "app": "The app meets one criterion. How many does the rule of thumb ask for? See [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en).",
            "both": "The app meets only one criterion. Does it make the list? See [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en).",
            "none": "The condition was `len(criteria) >= 2`: two or more. Is three enough? See [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en).",
        },
    )
    quick_dpia
    return (quick_dpia,)


@app.cell(hide_code=True)
def quick_check_card():
    quick_card = L.choice(
        "quick-card",
        question="The course's digit reader gets 929 of 1,000 test digits right, all written by high-school students. What should its model card add to that one number?",
        options={
            "nothing": "Nothing: 929 of 1,000 says how well it works",
            "right": "The score per group of writers and per condition, with the number of digits behind each",
            "code": "The code of the reader",
            "more": "Only a larger test set of digits written by the same students, so that the one number gets more precise and no other number is needed",
        },
        correct="right",
        why={
            "right": "Right: one score over one group of writers hides for whom the reader works worse, so a card reports each group and each condition apart, with the number of examples behind it. A model card is one document that opens a model to inspection. Which others are there?",
            "nothing": "929 of 1,000 is about one group of writers only. What does a card add? See [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en).",
            "code": "A card describes a model in words and numbers; the code says little about for whom it works. What does a card add? See [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en).",
            "more": "More digits from the same group still say nothing about other writers or other conditions. What does a card add? See [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en).",
        },
    )
    quick_card
    return (quick_card,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en), an organization looked ahead at what a system can do to people. That work mostly happens inside the organization. Regulators, researchers, journalists, rightsholders and the people a system decides about can only check what is made public. The model card of [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en) is one such document; this lesson puts it next to the others, from datasheets to public registers, and next to two ways in which the outside world asks for more: the summary of training content that the AI Act asks for, and an index that scores how much developers disclose. In December 2025, the researchers behind that index found that developers disclosed less than the year before. You score made-up labs on a small index, work out when the summaries of made-up models are due, and find the gaps in the public register of a made-up town.

    **An everyday example.** A packet of food lists its ingredients and where it was made. You cannot visit the factory, but you can read the label and compare two brands, and an inspector can check whether the label is true. A label with half its lines left empty tells you something too.
    """)
    return


@app.cell(hide_code=True)
def predict_top():
    guess_top = L.guess(
        "top",
        question="In October 2023, researchers at Stanford introduced the Foundation Model Transparency Index: 100 indicators of what a developer discloses, such as the data a model learned from and how people use it, each worth one point. They scored 10 developers. What was the highest score? Answer before you read on.",
        options={
            "ninety": "92 of 100",
            "seventy": "75 of 100",
            "right": "54 of 100",
            "full": "100 of 100: at least one developer disclosed everything the index asks about",
        },
        reveal="**54.** Meta scored highest: \"Meta achieved the highest score – an unimpressive 54 out of 100.\" The lowest score was 12, and the researchers later gave the average of 2023 as 37. A score counts what a developer makes public, not whether its model is good or safe. In Exercise 1, you count the points of made-up labs, domain by domain.",
    )
    guess_top
    return (guess_top,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Transparency artifact.** Governance needs information that others can check. A transparency artifact is a document that opens part of an AI system to inspection by people outside the team that built it. Each one looks at a different part of the system, and has a different reader in mind.

        **Cards and datasheets.** A model card, after Margaret Mitchell and colleagues (2019), describes one model: what it is for and what not, and how well it does per group and per condition. A datasheet, after Timnit Gebru and colleagues (2021), describes one dataset: why it was made, what is in it, how it was collected, and what it should not be used for. A system card describes a whole system with its models and its safeguards, as OpenAI did for GPT-4 in 2023. All three are voluntary: the developer decides what goes in.

        **Public registers.** A register lists the systems an organization uses, each with fields such as the purpose, the data and the human oversight. In December 2022, the Dutch government launched the first version of the Algorithm Register, in which every government organization can publish its algorithms; no field is mandatory yet. The AI Act asks the European Commission, together with the Member States, to set up an EU database for the high-risk AI systems of Annex III: providers register their systems, and so do deployers that are public authorities or act for one. The information is to be "accessible and publicly available in a user-friendly manner.", apart from one section kept from the public.

        **Training data summary.** Article 53 of the AI Act asks every provider of a general-purpose AI model to publish a summary of the content the model was trained on. On 24 July 2025, the AI Office published the template. It has three sections: general information, a list of data sources, and relevant aspects of the data processing. The sources come in kinds: "publicly available datasets, private datasets, data scraped from online sources, user data and synthetic data." For data scraped from the web, the summary lists the top 10% of all domains that were scraped; a small or medium-sized company lists the top 5% or 1,000 domains, whichever is lower. The level of detail differs per kind of source, to protect trade secrets, so a summary names the main sources, not every single work. "The Summary must be made publicly available no later than when a model is placed on the Union market.", and it is updated every six months, or sooner when new training data change it much. The duty applies since 2 August 2025; for a model placed on the market before that day, the summary is due by 2 August 2027. From 2 August 2026, the AI Office can enforce it, with fines of up to 3% of the provider's worldwide yearly turnover or 15 million euros, whichever is higher. The summary is meant to "assist parties with legitimate interests, such as copyright holders, in exercising their rights under Union law."

        **Transparency index.** The Foundation Model Transparency Index, from researchers at Stanford, Berkeley, Princeton and MIT, does not wait for developers to fill in a form: it checks what each developer discloses against a fixed list of 100 indicators, each worth one point. The indicators fall into three domains: upstream, the resources that go into a model, such as the data, the labor and the compute; the model itself, such as its capabilities, its risks and what limits them; and downstream, how the model is distributed and used, such as the usage policy and the protection of user data. In 2023, 10 developers scored between 12 and 54. In the index of December 2025, 13 companies scored "just 40 points on average", down from 58 in 2024: IBM reached 95, the highest in the history of the index, while xAI and Midjourney scored 14, and Meta fell from 60 to 31. "Companies are most opaque about their training data and training compute", and 10 of the 13 disclosed none of the key information on environmental impact. One of the researchers, Rishi Bommasani, put the point in 2023: "If you don’t have transparency, regulators can’t even pose the right questions, let alone take action in these areas."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Where each document looks, from left to right. Upstream are the data, the labor and the compute: a datasheet and the training data summary look there. A model card looks at the model, and a system card and a public register look downstream, at the use of a system and the people it affects. A transparency index scores all three domains with one fixed list, the same for every developer.

        **The data in code.** `C.INDEX` is a small index, made up by the course: a dict of twelve indicators, each with its domain, four per domain, such as `"compute": "upstream"`. `C.DOMAINS` is the list of the three domains: `["upstream", "model", "downstream"]`. `C.REPORTS` is a dict of four made-up labs, each with the list of the indicators it discloses. `C.MODELS` is a dict of six made-up general-purpose AI models, each with the day it was placed on the EU market, written year-month-day, such as `"beta": "2025-06-30"`. `C.FIELDS` is the list of the five fields of the public register of a made-up town: `["purpose", "data", "human oversight", "risks", "contact"]`. `C.REGISTER` is a dict of five entries of that register, each a dict of the fields it has, with their texts; a field can be missing, or there with an empty text. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **transparency artifact** | trans-PAIR-uhn-see AR-ti-fakt | a document that opens part of an AI system to inspection by people outside the team, such as a model card, a datasheet or an entry in a register | `C.REGISTER` |
        | **training data summary** | TRAY-ning DAY-tuh SUM-uh-ree | the public summary of the content a general-purpose AI model was trained on, which the AI Act asks of its provider | `C.MODELS` |
        | **transparency index** | trans-PAIR-uhn-see IN-deks | a score of how much developers disclose, measured on a fixed list of indicators | `C.INDEX` |
        | **indicator** | IN-di-kay-ter | one item of an index, worth a point when the developer discloses it | `C.INDEX["compute"]` |
        | `a and b` | | `True` when `a` and `b` both hold | `True and False` gives `False` |
        | `a < b` for texts | | two texts compare character by character, so dates written year-month-day compare like the days | `"2025-06-30" < "2025-08-02"` gives `True` |
        | `a not in d` | | `True` when the dict `d` has no key `a` | `"risks" not in {"purpose": "x"}` gives `True` |
        """),
        L.watch_out("This lesson is not legal advice. The summary of training content, its template and the EU database are summarized here as the course read the sources on 3 December 2026; the page of the Commission on the template was last updated on 26 March 2026. The index, the labs, the models and the register in the exercises are made up by the course, and simplified."),
        L.watch_out("A high score is not a good model. The index counts what a developer makes public, and it \"intentionally does not focus on rating corporate responsibility.\" A model with a full card can still be unfair, and an entry in a register with every field filled in can still say little."),
        L.watch_out("Transparency has limits of its own. Trade secrets, security and privacy can be reasons to keep something back: the summary asks for less detail on some sources to protect trade secrets, and the EU database keeps one section from the public. Ask what a reader needs, not only how many fields are full."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To open an AI system to inspection, or to check one from outside:

    1. Ask who reads it and what that reader needs: a regulator, a researcher, a rightsholder, or a person the system decides about.
    2. Pick the document for the part: a datasheet for data, a model card for a model, a system card for a whole system, an entry in a register for a use, and the training data summary for a general-purpose AI model on the EU market.
    3. Fill every field; where you do not know something, write that it is unknown, and date what you write.
    4. Publish it where people look, and update it when the system changes: the training data summary every six months, or sooner.
    5. From outside, count what is disclosed against a fixed list, as an index does, and look for the fields that are missing or empty.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell counts the indicators each lab discloses, looks up one indicator and one model, compares a date, and checks two fields of the register. Run the cell.
    """)
    return


@app.cell
def example_labs():
    for lab, disclosed in C.REPORTS.items():
        print(lab, len(disclosed), "/", len(C.INDEX))
    print(C.INDEX["compute"], "compute" in C.REPORTS["Lab B"])
    print(C.MODELS["beta"], C.MODELS["beta"] < "2025-08-02")
    print("risks" not in C.REGISTER["parking scan"], C.REGISTER["benefit check"]["risks"] == "")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.REPORTS.items()` gives each lab with its list, and `len(disclosed)` counts the indicators it discloses: Lab A discloses 11 of the 12, Lab D 8, Lab B 6 and Lab C 3. `C.INDEX["compute"]` is `upstream`, and Lab B keeps its compute to itself, so `"compute" in C.REPORTS["Lab B"]` gives `False`. `C.MODELS["beta"]` is `2025-06-30`, and `"2025-06-30" < "2025-08-02"` gives `True`: beta was on the market before 2 August 2025. `"risks" not in C.REGISTER["parking scan"]` gives `True`: the entry of the parking scan has no field for its risks. The benefit check has one, but `C.REGISTER["benefit check"]["risks"] == ""` gives `True`: its text is empty. In Exercise 1, `score` counts the points of a lab in one domain; in Exercise 2, `due` gives the day by which the summary of each model must be public; in Exercise 3, `missing` finds the fields of an entry that are missing or empty.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Points per domain

        `score(index, disclosed, domain)` gives the points of a lab in one domain: the number of indicators in `index` that belong to `domain` and that the lab discloses. `index` is a dict like `C.INDEX`, `disclosed` a list like `C.REPORTS["Lab B"]`, and `domain` one of the three domains, such as `"model"`. `points` starts at 0, and the loop goes through `index.items()`, with each indicator in `indicator` and its domain in `its_domain`; when the condition after `if` holds, `points = points + 1` adds a point. Replace the `...` with a condition: `its_domain` is `domain`, and `indicator` is in `disclosed`.

        The check calls `score(C.INDEX, C.REPORTS["Lab B"], "model")`, which should give `4`. Then `score({"data sources": "upstream", "compute": "upstream", "risks": "model"}, ["data sources", "compute", "risks"], "upstream")`, which should give `2`. Then more cases, with Lab B upstream, a lab that discloses nothing, and a smaller index among them.
        """),
        L.task("Make the condition hold for an indicator of the domain that the lab discloses."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=7)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "`its_domain == domain` asks whether the indicator belongs to the domain, and `indicator in disclosed` whether the lab discloses it. Which word joins the two, so that both must hold?",
            "Check by hand with `score(C.INDEX, C.REPORTS[\"Lab B\"], \"model\")`: the four indicators of the model are capabilities, risks, evaluations and access, and Lab B discloses all four. Lab B discloses its usage policy and its user data too, but these two are downstream. So the check expects `4`.",
            "`        if its_domain == domain ___ indicator in disclosed:`",
        ],
        why="`its_domain == domain and indicator in disclosed` gives a point for an indicator of the domain that the lab discloses. The check first shows cases in which the lab discloses every indicator of the domain, so a function with only `its_domain == domain` goes wrong in the other cases, such as `score(C.INDEX, C.REPORTS[\"Lab B\"], \"upstream\")`, where Lab B discloses nothing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_due():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. When the summary is due

        `due(models)` gives for each model the day by which its summary of training content must be public: for a model placed on the market before 2 August 2025, that is 2 August 2027; for any other model, the day it was placed on the market. `models` is a dict like `C.MODELS`. `dates` starts as an empty dict, and the loop goes through `models.items()`, with the name of each model in `name` and its day in `placed`; when the condition holds, the model gets `"2027-08-02"`, and otherwise its own day. A day is written year-month-day, such as `"2025-06-30"`. Two texts compare character by character, so `"2025-06-30" < "2025-08-02"` is `True`: dates written this way compare like the days themselves. Replace the `...` with a condition: `placed` comes before `"2025-08-02"`.

        The check calls `due(C.MODELS)`, which should give `{"alpha": "2027-08-02", "beta": "2027-08-02", "gamma": "2025-09-15", "delta": "2027-08-02", "epsilon": "2026-02-01", "zeta": "2026-10-05"}`. Then `due({"eta": "2025-08-01", "theta": "2026-01-10"})`, which should give `{"eta": "2027-08-02", "theta": "2026-01-10"}`. Then more cases, with a model placed on 2 August 2025 itself, an empty dict, and a model placed in 2022 among them.
        """),
        L.task("Make the condition hold for a model placed on the market before 2 August 2025."),
    ])
    return


@app.cell(hide_code=True)
def exercise_due():
    box_due = L.code_box("due", lines=9)
    box_due
    return (box_due,)


@app.cell(hide_code=True)
def check_due(box_due):
    result_due = L.check("due", box_due.value)
    result_due
    return (result_due,)


@app.cell(hide_code=True)
def hints_due():
    L.hints(
        "due",
        [
            "`placed` is the day a model came on the market, written year-month-day, and such dates compare like the days. Which symbol asks whether one day comes before another?",
            "Check by hand with `due(C.MODELS)`: alpha, beta and delta were placed on the market before 2 August 2025 and get `\"2027-08-02\"`; gamma, epsilon and zeta came later and keep their own day.",
            "`        if placed ___ \"2025-08-02\":`",
        ],
        why="`placed < \"2025-08-02\"` holds for a model placed on the market before 2 August 2025. The check first shows cases without a model of 2 August 2025 itself, so a function with `<=` only goes wrong in the other cases, such as `due({\"iota\": \"2025-08-02\", \"kappa\": \"2024-12-01\"})`, where iota came out on the day the duty began.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Gaps in the register

        `missing(entry, fields)` gives the fields in `fields` that an entry of the register leaves open: the ones the entry does not have, and the ones with an empty text `""`. `entry` is a dict like `C.REGISTER["waste route"]`, and `fields` a list like `C.FIELDS`. `gaps` starts as an empty list, and the loop goes through `fields`, with each field in `field`; when the condition holds, `gaps.append(field)` adds it. Python reads `or` from left to right and stops at the first test that holds, so a test after `or` only runs when the test before it does not hold. Replace the `...` with a condition: `field` is not in `entry`, or `entry[field]` is `""`.

        The check calls `missing(C.REGISTER["waste route"], C.FIELDS)`, which should give `["data", "human oversight", "risks"]`. Then `missing({"purpose": "count bikes", "contact": "traffic desk"}, ["purpose", "data", "contact"])`, which should give `["data"]`. Then more cases, with the benefit check, an empty entry, and the chatbot among them.
        """),
        L.task("Make the condition hold for a field that is missing or empty."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=7)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`field not in entry` asks whether the entry lacks the field, and `entry[field] == \"\"` whether its text is empty. Which word joins the two, so that one of them is enough, and which test must come first?",
            "Check by hand with `missing(C.REGISTER[\"waste route\"], C.FIELDS)`: the waste route has only a purpose and a contact, so the data, the human oversight and the risks are missing. So the check expects `[\"data\", \"human oversight\", \"risks\"]`.",
            "`        if field not in entry ___ entry[field] == \"\":`",
        ],
        why="`field not in entry or entry[field] == \"\"` keeps a field that is missing or empty, and `entry[field]` only runs when the field is there. The check first shows cases in which no field holds an empty text, so a function with only `field not in entry` goes wrong in the other cases, such as `missing(C.REGISTER[\"benefit check\"], C.FIELDS)`, where the human oversight and the risks are empty.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decline():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In December 2025, the Foundation Model Transparency Index scored 13 companies on a new list of 100 indicators. IBM scored 95 out of 100, the highest in the history of the index.
    """)
    return


@app.cell(hide_code=True)
def choice_decline_cell():
    choice_decline = L.choice(
        "decline",
        question="What happened to the average score of the developers since 2024?",
        options={
            "rose": "It rose, from 58 to 75",
            "right": "It fell, from 58 to 40",
            "same": "It stayed at about 58",
            "law": "It rose to 95 for every company, since the AI Act now makes every developer publish all 100 indicators",
        },
        correct="right",
        why={
            "right": "Right: the average fell from 58 in 2024 to 40 in 2025. Meta went from 60 to 31 and Mistral from 55 to 18, while IBM, Writer and AI21 Labs scored highest. Which of your three functions counts what a lab discloses?",
            "rose": "About 75 was the score of the companies at the top. What happened to the average of all 13?",
            "same": "The researchers called their report *Transparency in AI is on the Decline*. Where did the average go?",
            "law": "The AI Act asks for a summary of training content, not for the 100 indicators of the index, and the 13 scores were far apart. What happened to the average?",
        },
    )
    choice_decline
    return (choice_decline,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Impact assessments: IAMA, FRIA and DPIA](/course/open/gov-impact-assessments?lang=en), an organization weighed the effects of a system, mostly inside its own walls; here, documents opened a system to people outside. The model card of [For whom does it work? Model and system cards](/course/open/sys-model-card?lang=en) is one of them. By your `score`, every made-up lab scores worst upstream, and no lab discloses its energy use: Lab B gets 4 of 4 for the model and 0 upstream, just as the index of 2025 found companies most opaque about their training data and their compute. By your `due`, three of the six models, alpha, beta and delta, have until 2 August 2027, and the summaries of gamma, epsilon and zeta had to be public on the day each came out. By your `missing`, 9 of the 25 fields of the register are gaps, 5 missing and 4 empty, and only the chatbot is complete. Next on the route of this domain comes *Learning from incidents*: from what a developer says before release to what goes wrong after it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_decline, result_due, result_missing, result_score):
    L.wrap_up(result_score, result_due, result_missing, choice_decline)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
