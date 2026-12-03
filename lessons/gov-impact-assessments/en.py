# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-impact-assessments. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-impact-assessments", "en")
    C = L.checks   # dpia, to_discuss and fria, the plans, the small IAMA and the deployers of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en) and [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_respond():
    quick_respond = L.choice(
        "quick-respond",
        question="`respond(score, appetite, limit)` gave `\"stop\"` for a score at the limit or above, `\"treat\"` for a score above the risk appetite, and `\"accept\"` otherwise. What does `respond(12, 8, 20)` give?",
        options={
            "stop": "`\"stop\"`",
            "right": "`\"treat\"`",
            "accept": "`\"accept\"`",
            "between": "An error, since 12 lies between the appetite and the limit, and the function has no answer for a score in between",
        },
        correct="right",
        why={
            "right": "Right: 12 is under the limit of 20 and above the appetite of 8, so the risk gets measures that bring it down. A risk register looks at the risks of a whole organization; what does an organization ask before it uses one system that affects people?",
            "stop": "`\"stop\"` comes at a score of 20 or more. Is 12 at the limit? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "accept": "`\"accept\"` comes at a score of 8 or less. Is 12 within the appetite? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "between": "The function has an answer for every score: it checks the limit, then the appetite, and accepts the rest. Where does 12 land? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
        },
    )
    quick_respond
    return (quick_respond,)


@app.cell(hide_code=True)
def quick_check_credit():
    quick_credit = L.choice(
        "quick-credit",
        question="The credit scorer of *When is a system high-risk?* scores people who apply for a loan, and profiles them. Is it high-risk?",
        options={
            "annex_i": "Yes, through Annex I: it is a product with a check by a third party",
            "right": "Yes, through Annex III: it is in the area of essential services and profiles people, so it has no way out",
            "way_out": "No: scoring is a narrow procedural task, so it has a way out",
            "public": "No: only a system that the government itself uses can be high-risk, and a bank is a private company with customers of its own",
        },
        correct="right",
        why={
            "right": "Right: scoring the credit of people is in the area of essential services of Annex III, and a system that profiles people never has the way out. A bank that uses such a system must do more than follow the rules for deployers; which assessment does it make before first use?",
            "annex_i": "The credit scorer is not a product such as a lift or a medical device. Through which list is it high-risk? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "way_out": "The credit scorer influences the decision on a loan, and it profiles people, which closes the way out. Is it high-risk? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "public": "Article 6 looks at what a system does, not at who uses it. Is the credit scorer high-risk? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
        },
    )
    quick_credit
    return (quick_credit,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), a register held the risks of an organization, each with a response. That view starts from the organization. A system that scores benefit claims or ranks job applicants can harm the people it decides about, and they are not at the table when the system is chosen. An impact assessment brings their side in before the system is used: who it affects, what can go wrong for them, and what will limit the harm. The GDPR, the AI Act and the Dutch government each have their own form of it, and in [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en) you met the systems for which the AI Act asks the most. You find which plans of a made-up town need a DPIA, which questions of a small IAMA are still open, and which deployers must assess the impact on fundamental rights.

    **An everyday example.** Before a new road is built, a town studies what it will do to noise, air and nature, and the people who live nearby can react. The road may still come, with a noise barrier or along another route, or it may not come at all. The study comes first, while the plan can still change.
    """)
    return


@app.cell(hide_code=True)
def predict_criteria():
    guess_criteria = L.guess(
        "criteria",
        question="The European data protection authorities list nine criteria for processing that is likely to be high risk, such as scoring people, monitoring them systematically and processing data on a large scale. In most cases, how many of the nine point to a DPIA? Answer before you read on.",
        options={
            "one": "One: any of the nine is enough",
            "right": "Two",
            "five": "Five: more than half of them",
            "all": "All nine: a DPIA is only needed when a plan meets every criterion, which is why few plans need one",
        },
        reveal="**Two.** The ICO, the data protection authority of the United Kingdom, explains the European criteria like this: \"In most cases, a combination of two of these factors indicates the need for a DPIA. However, this is not a strict rule.\" Sometimes one criterion is enough, and \"If in any doubt, we would always recommend that you do a DPIA.\" An AI system often meets several at once: it scores people, decides automatically, works on a large scale, and is new technology. In Exercise 1, you find the plans of a made-up town that meet two or more.",
    )
    guess_criteria
    return (guess_criteria,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Impact assessment.** An impact assessment is a structured look, before a system is used, at what it can do to people: which people and groups it affects, which risks of harm it brings for them, and which measures limit that harm. It is written down, talked through with the people involved, and ends in a decision: go on, change the plan, or stop. This lesson takes three forms from Europe and the Netherlands.

        **DPIA.** A data protection impact assessment, or DPIA, comes from Article 35 of the GDPR. When processing personal data "is likely to result in a high risk to the rights and freedoms of natural persons.", "the controller shall, prior to the processing, carry out an assessment of the impact." Three cases always need one: systematic and extensive profiling with significant effects, processing sensitive data or data on crimes on a large scale, and systematic monitoring of a public area on a large scale. For the rest, the European data protection authorities give nine criteria: scoring, automated decisions with legal or similar effects, systematic monitoring, sensitive data, a large scale, matching or combining datasets, vulnerable people, new technology, and blocking people from a right or a service. A DPIA describes the processing, weighs whether it is necessary, assesses the risks for the people whose data it is, and names the measures.

        **FRIA.** A fundamental rights impact assessment, or FRIA, comes from Article 27 of the AI Act. Before the first use of a high-risk AI system of Annex III, three groups of deployers assess the impact on fundamental rights: bodies governed by public law, private companies that provide public services, and deployers of systems that score the creditworthiness of people or set the risk and the price of life and health insurance. Systems for critical infrastructure, point 2 of Annex III, are left out. The assessment describes how and how often the system will be used, "the categories of natural persons and groups likely to be affected by its use in the specific context;", the specific risks of harm, the human oversight, and what the deployer will do when the risks occur, with complaint mechanisms. The deployer tells the market surveillance authority the results. Where a DPIA under Article 35 of the GDPR already meets a duty of the FRIA, the deployer may refer to it, by paragraph 4 as amended in July 2026 by Regulation (EU) 2026/1744. According to artificialintelligenceact.eu, the article applies to the systems of Annex III from 2 December 2027. On 16 November 2026, the European Commission started a consultation on a draft template, a questionnaire that "follows the structure of Article 27(1)".

        **IAMA.** The IAMA, the *Impact Assessment Mensenrechten en Algoritmes* (in English: Fundamental Rights and Algorithms Impact Assessment), is the Dutch form for government organizations. Researchers of Utrecht University made it in 2021 "At the request of the Ministry of the Interior and Kingdom Relations of the Netherlands", to help an organization decide whether and how to develop and use an algorithm. It asks why an organization wants an algorithm, which data go in and what the algorithm does with them, what comes out, and what all of it means for human rights. The answers come from a conversation, and one of the makers put it like this: "IT, data managers, lawyers, really everyone involved needs to be at the table." In 2024, a report collected the lessons of 15 IAMA trajectories at Dutch government organizations. On 16 February 2026, a new version appeared: shorter, with a separate explanatory document; in Exercise 4, you find out with what it was brought in line.

        **Elsewhere.** Canada asks its federal departments to fill in the Algorithmic Impact Assessment tool, "a mandatory risk assessment tool intended to support the Treasury Board's Directive on Automated Decision-Making.": 65 questions on risk and 41 on measures give one of four impact levels, from "Little to no impact" to "Very high impact", and the higher the level, the more the directive asks, such as more human involvement in decisions. In November 2024, the Council of Europe adopted HUDERIA, a method for public and private actors that "is specifically tailored to protect and promote human rights, democracy and the rule of law."; it ends in a plan to reduce the risks, and asks to assess again as the system and its context change.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The three assessments side by side. The DPIA comes from the GDPR and looks at personal data; the controller, the organization that decides why and how the data are processed, does it before the processing. The FRIA comes from the AI Act and looks at fundamental rights; public bodies, public services and deployers of systems for credit and insurance do it before first use. The IAMA comes from the Dutch government and looks at human rights and algorithms; government organizations use it before they build or use a system. All three look ahead, write it down, end in a decision, and come back when the system or its use changes.

        **The data in code.** `C.CRITERIA` is the list of the nine criteria for a DPIA, as short texts such as `"scoring"` and `"large scale"`. `C.PROJECTS` is a dict with six plans of a made-up town: for each plan, the list of criteria it meets, such as `"parking cameras": ["monitoring", "large scale"]`. `C.IAMA` is a small IAMA, made up by the course: a dict of eight questions, each with the answer so far, `"yes"`, `"no"`, or `""` for a question nobody has answered yet; each question is put so that `"yes"` lets the plan go on, such as `"legal basis": "yes"`. `C.PARTS` groups the questions into four parts: why, what, how and rights. `C.DEPLOYERS` is a list of six deployers of a high-risk AI system of Annex III, none for critical infrastructure, each a dict with the name, the kind and the use, such as `{"name": "bank", "kind": "private", "use": "credit score"}`; the kind is `"public body"`, `"public service"` for a private company that provides a public service, or `"private"`. `C.SCORING` is the list of uses for credit and insurance: `["credit score", "life insurance price", "health insurance price"]`. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **impact assessment** | IM-pakt uh-SES-ment | a structured look, before a system is used, at the people it affects, the risks of harm for them and the measures that limit that harm | `C.PROJECTS` |
        | **DPIA** | D-P-I-A | data protection impact assessment: the assessment that Article 35 of the GDPR asks before processing personal data that is likely to be high risk | `C.CRITERIA` |
        | **FRIA** | F-R-I-A | fundamental rights impact assessment: the assessment that Article 27 of the AI Act asks of some deployers of high-risk AI systems before first use | `C.SCORING` |
        | **IAMA** | I-A-M-A | *Impact Assessment Mensenrechten en Algoritmes*: the Dutch method with which government organizations discuss an algorithm and human rights before they use it | `C.IAMA` |
        | `len(x)` | | the number of items in the list `x` | `len(["a", "b"])` gives `2` |
        | `a != b` | | `True` when `a` and `b` differ | `"no" != "yes"` gives `True` |
        | `a in b` | | `True` when the list `b` holds `a` | `"bank" in ["bank", "shop"]` gives `True` |
        """),
        L.watch_out("This lesson is not legal advice. Article 35 of the GDPR, Article 27 of the AI Act and the IAMA are summarized here as the course read the sources on 3 December 2026; the rules of Article 27 apply from 2 December 2027, and the template of the Commission is still a draft. The criteria, the questions and the kinds of deployer in the exercises are simplified."),
        L.watch_out("An assessment is not a stamp of approval. A DPIA, FRIA or IAMA with every answer yes does not make a system safe or lawful; it shows what the organization thought of. When the system or its use changes, Article 27 asks the deployer to update the assessment, and HUDERIA asks for a new one at regular moments."),
        L.watch_out("The small IAMA of the exercises is made up by the course. The real IAMA asks for argued answers in a conversation with the people involved, not for one word per question."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To assess the impact of an AI system before use:

    1. Describe the system and the decision it supports: what it is for, how often it runs, and who uses it.
    2. Find which assessments apply: a DPIA for personal data that is likely to be high risk, a FRIA for a high-risk AI system of Annex III used by a public body, a public service, or for credit and insurance, and the IAMA for a Dutch government organization.
    3. Name the people and groups the system affects, and the risks of harm for each of them.
    4. Write down the measures: human oversight, what happens when a risk occurs, and how people can complain.
    5. Decide together with everyone involved, record the decision, and assess again when the system or its use changes.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows each plan with the number of criteria and the criteria, the answer to one question of the small IAMA and whether another one is empty, and the second deployer with whether its use is in `C.SCORING`. Run the cell.
    """)
    return


@app.cell
def example_plans():
    for name, criteria in C.PROJECTS.items():
        print(name, len(criteria), criteria)
    print(C.IAMA["data good"], C.IAMA["bias tested"] == "")
    print(C.DEPLOYERS[1], C.DEPLOYERS[1]["use"] in C.SCORING)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.PROJECTS.items()` gives each plan with its list of criteria, and `len(criteria)` counts them. The parking cameras, the benefit check and the school transport each meet two criteria; the chatbot and the staff rota meet one, and the road sensors none, since they only count traffic. `C.IAMA["data good"]` is `no`: the team found the data not good enough. `C.IAMA["bias tested"] == ""` gives `True`: nobody has answered that question yet. `C.DEPLOYERS[1]` is the bank, a private company that uses its system for credit scores, and `"credit score" in C.SCORING` gives `True`. In Exercise 1, `dpia` finds the plans that need a DPIA; in Exercise 2, `to_discuss` finds the questions that are not answered yes; in Exercise 3, `fria` finds the deployers that must do a FRIA.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_dpia():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A DPIA or not

        `dpia(projects)` gives the names of the plans in `projects` that meet two or more criteria. `projects` is a dict like `C.PROJECTS`. `found` starts as an empty list, and the loop goes through `projects.items()`, with the name of each plan in `name` and its list of criteria in `criteria`; when the condition after `if` holds, `found.append(name)` adds the name. Replace the `...` with a condition: `len(criteria)` is 2 or more.

        The check calls `dpia(C.PROJECTS)`, which should give `["parking cameras", "benefit check", "school transport"]`. Then `dpia({"library app": ["new technology", "large scale"], "waste route": []})`, which should give `["library app"]`. Then more cases, with a plan that meets three criteria, an empty dict, and a plan that meets four among them.
        """),
        L.task("Make the condition hold for a plan with two or more criteria."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dpia():
    box_dpia = L.code_box("dpia", lines=7)
    box_dpia
    return (box_dpia,)


@app.cell(hide_code=True)
def check_dpia(box_dpia):
    result_dpia = L.check("dpia", box_dpia.value)
    result_dpia
    return (result_dpia,)


@app.cell(hide_code=True)
def hints_dpia():
    L.hints(
        "dpia",
        [
            "`len(criteria)` is the number of criteria of this plan. Which comparison asks whether a number is 2 or more?",
            "Check by hand with `dpia(C.PROJECTS)`: the parking cameras, the benefit check and the school transport meet two criteria each; the chatbot and the staff rota meet one, and the road sensors none. So the check expects `[\"parking cameras\", \"benefit check\", \"school transport\"]`.",
            "`        if len(criteria) ___ 2:`",
        ],
        why="`len(criteria) >= 2` keeps a plan with two criteria or more. The check first shows cases in which no plan meets more than two criteria, so a function with `len(criteria) == 2` only goes wrong in the other cases, such as `dpia({\"fraud score\": [\"scoring\", \"automated decision\", \"matching\"], \"bin sensors\": [\"new technology\"]})`, where the fraud score meets three.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_discuss():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What is left to discuss

        The team behind the small IAMA wants to know which questions it still has to talk through: every question whose answer is not `"yes"`, so a `"no"`, an empty answer, and any other answer, such as `"partly"`. `to_discuss(iama)` gives those questions. `iama` is a dict like `C.IAMA`. `found` starts as an empty list, and the loop goes through `iama.items()`, with each question in `question` and its answer in `answer`; when the condition holds, `found.append(question)` adds the question. Replace the `...` with a condition: `answer` is not `"yes"`.

        The check calls `to_discuss(C.IAMA)`, which should give `["data good", "bias tested", "explainable", "proportionate"]`. Then `to_discuss({"goal clear": "yes", "legal basis": ""})`, which should give `["legal basis"]`. Then more cases, with the answer `"partly"`, an empty dict, and only answers `"no"` among them.
        """),
        L.task("Make the condition hold for every question whose answer is not `\"yes\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_discuss():
    box_to_discuss = L.code_box("to_discuss", lines=7)
    box_to_discuss
    return (box_to_discuss,)


@app.cell(hide_code=True)
def check_to_discuss(box_to_discuss):
    result_to_discuss = L.check("to_discuss", box_to_discuss.value)
    result_to_discuss
    return (result_to_discuss,)


@app.cell(hide_code=True)
def hints_to_discuss():
    L.hints(
        "to_discuss",
        [
            "`answer == \"yes\"` asks whether the answer is yes. Which symbol asks the opposite, whether two values differ?",
            "Check by hand with `to_discuss(C.IAMA)`: data good and proportionate are answered `\"no\"`, bias tested and explainable are empty, and the other four are `\"yes\"`. So the check expects `[\"data good\", \"bias tested\", \"explainable\", \"proportionate\"]`.",
            "`        if answer ___ \"yes\":`",
        ],
        why="`answer != \"yes\"` keeps every question whose answer is not yes. The check first shows cases in which every answer is `\"yes\"`, `\"no\"` or empty, so a function that keeps only `\"no\"` and `\"\"` goes wrong in the other cases, such as `to_discuss({\"goal clear\": \"partly\", \"necessary\": \"yes\"})`, where the goal is only partly clear.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fria():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who must do a FRIA

        `fria(deployers, scoring)` gives the names of the deployers in `deployers` that must do a FRIA: the ones whose kind is not `"private"`, so public bodies and private companies that provide a public service, such as a bus company that runs the buses of a town, and the ones whose use is in `scoring`. `deployers` is a list like `C.DEPLOYERS`, and `scoring` a list like `C.SCORING`. `found` starts as an empty list, and the loop goes through `deployers`, with each dict in `deployer`; when the condition holds, `found.append(deployer["name"])` adds the name. Replace the `...` with a condition: `deployer["kind"]` is not `"private"`, or `deployer["use"]` is in `scoring`.

        The check calls `fria(C.DEPLOYERS, C.SCORING)`, which should give `["town hall", "bank", "insurer", "college"]`. Then `fria([{"name": "museum", "kind": "public body", "use": "hiring"}, {"name": "gym", "kind": "private", "use": "hiring"}], C.SCORING)`, which should give `["museum"]`. Then more cases, with a bus company that provides a public service, an empty list, and a shorter list for `scoring` among them.
        """),
        L.task("Make the condition hold for a deployer that is not private, or whose use is in `scoring`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fria():
    box_fria = L.code_box("fria", lines=7)
    box_fria
    return (box_fria,)


@app.cell(hide_code=True)
def check_fria(box_fria):
    result_fria = L.check("fria", box_fria.value)
    result_fria
    return (result_fria,)


@app.cell(hide_code=True)
def hints_fria():
    L.hints(
        "fria",
        [
            "`deployer[\"kind\"] != \"private\"` asks whether the deployer is public or provides a public service, and `deployer[\"use\"] in scoring` whether it scores people for credit or insurance. Which word joins the two, so that one of them is enough?",
            "Check by hand with `fria(C.DEPLOYERS, C.SCORING)`: the town hall and the college are public bodies, and the bank and the insurer have a use in `C.SCORING`. The shop chain and the temp agency are private and use their systems for hiring. So the check expects `[\"town hall\", \"bank\", \"insurer\", \"college\"]`.",
            "`        if deployer[\"kind\"] != \"private\" ___ deployer[\"use\"] in scoring:`",
        ],
        why="`deployer[\"kind\"] != \"private\" or deployer[\"use\"] in scoring` keeps a deployer that is public or provides a public service, and a deployer that scores people for credit or insurance. The check first shows cases in which every deployer that is not private is a public body, so a function with `deployer[\"kind\"] == \"public body\"` only goes wrong in the other cases, such as the bus company of `fria([{\"name\": \"bus company\", \"kind\": \"public service\", \"use\": \"hiring\"}, {\"name\": \"lender\", \"kind\": \"private\", \"use\": \"credit score\"}], C.SCORING)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.md(r"""
    ### Exercise 4. A case from practice

    On 16 February 2026, the Dutch government published a new version of the IAMA. According to the government, it is based on feedback from users and on experience in practice, it is shorter, and a separate explanatory document comes with it.
    """)
    return


@app.cell(hide_code=True)
def choice_update_cell():
    choice_update = L.choice(
        "update",
        question="With what did the government bring the new IAMA in line?",
        options={
            "dpia": "Article 35 of the GDPR: the IAMA now replaces the DPIA",
            "right": "Article 27 of the AI Act, on the FRIA",
            "canada": "The Algorithmic Impact Assessment tool of Canada, whose four impact levels it took over",
            "register": "The Algorithm Register: every IAMA must now be published there, with all its answers, before a government organization may use an algorithm",
        },
        correct="right",
        why={
            "right": "Right: the new IAMA is \"in lijn gebracht met artikel 27 van de AI-verordening\", in line with Article 27 of the AI Act, and the questions that the AI Act asks are marked. A government organization can then do the IAMA and the FRIA in one conversation. Which of your three functions finds who must do a FRIA?",
            "dpia": "A DPIA remains a duty of its own under Article 35 of the GDPR. With what was the new IAMA brought in line?",
            "canada": "The new IAMA is based on feedback from Dutch users and on practice. With what was it brought in line?",
            "register": "The update says nothing about the Algorithm Register. With what was the new IAMA brought in line?",
        },
    )
    choice_update
    return (choice_update,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), a register held the risks of an organization; here, an impact assessment looked at one system before use, from the side of the people it affects. By your `dpia`, three of the six plans of the made-up town need a DPIA by the rule of thumb: the parking cameras, the benefit check and the school transport. By your `to_discuss`, four of the eight questions of the small IAMA are still to discuss: two answered no and two open. By your `fria`, four of the six deployers must assess the impact on fundamental rights: the town hall and the college as public bodies, and the bank and the insurer for credit and insurance. In [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en), you found which systems are high-risk; Article 27 says which of their deployers look at fundamental rights before first use. Next on the route of this domain comes *For whom does it work? Model and system cards*: from weighing the effects before use to a card on which others read for whom a model works.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_update, result_dpia, result_fria, result_to_discuss):
    L.wrap_up(result_dpia, result_to_discuss, result_fria, choice_update)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
