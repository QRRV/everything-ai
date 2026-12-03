# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-project-ai-act. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-project-ai-act", "en")
    C = L.checks   # level and duties, TownBot's facts, eleven made-up applications, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en) and [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fines():
    quick_fines = L.choice(
        "quick-fines",
        question="Since 2 August 2026, who fines the provider of a general-purpose AI model that breaks the AI Act?",
        options={
            "authority": "The market surveillance authority of each country where the model is used",
            "right": "The European Commission itself",
            "court": "A national court",
            "board": "The European Data Protection Board, since every model learned from data, and data protection is its task",
        },
        correct="right",
        why={
            "right": "Right: by Article 101, the Commission fines providers of general-purpose AI models, up to 3% of their turnover or 15 million euros, whichever is higher. Which questions does the AI Act ask about your own application?",
            "authority": "A market surveillance authority checks AI systems in its own country, but the providers of general-purpose AI models answer to someone else. Who? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "court": "A court can judge a case, but the AI Act names who fines the provider of a general-purpose AI model. Who? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "board": "The EDPB brings the data protection authorities together under the GDPR; it fines nobody under the AI Act. Who does? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_fines
    return (quick_fines,)


@app.cell(hide_code=True)
def quick_check_anonymous():
    quick_anonymous = L.choice(
        "quick-anonymous",
        question="By the EDPB's opinion of December 2024, when does an AI model trained on personal data count as anonymous?",
        options={
            "never": "Never",
            "names": "When the names were taken out of the training data",
            "right": "When neither extraction nor questions are likely to bring the data back",
            "always": "Always, since a model holds numbers, not data about people, and numbers are not personal data",
        },
        correct="right",
        why={
            "right": "Right: both chances must be insignificant, and the authorities judge that case by case. Which questions of the GDPR does your own application raise?",
            "never": "A model trained on personal data can be anonymous, when the data cannot come back out. When is that? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "names": "Without names, a person can still be found from the rest, and a model can repeat what it learned. What must be unlikely? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "always": "A model can give back personal data it learned, by extraction or in answers to questions. When does it count as anonymous, then? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
        },
    )
    quick_anonymous
    return (quick_anonymous,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In the module on law, you met the AI Act one part at a time: what counts as an AI system, whom the Act covers, which roles it knows, what it forbids, when a system is high-risk, and when people must be told. In [Project: describe your AI application and test it with people](/course/open/hai-project-user-test?lang=en), you described an AI application of your own. In this second step of your project, the two come together. You take your application through the questions of the AI Act, in order, and find the level of the risk pyramid where it stops, the duties that level brings for your role, and the questions that the GDPR adds. Each answer comes with a reason, so that someone else can check how you got there.

    **An everyday example.** A form at the border asks a few questions in a fixed order: are you carrying food, plants, a lot of cash? A no lets you walk on; one yes sends you to another line, whatever you would answer to the questions after it.
    """)
    return


@app.cell(hide_code=True)
def predict_unclear():
    guess_unclear = L.guess(
        "unclear",
        question="In 2023, the appliedAI Initiative took 106 AI systems from companies through a draft of the AI Act. For about how many of every 100 systems was it unclear whether they were high-risk? Answer before you read on.",
        options={
            "right": "About 40",
            "few": "About 5",
            "high": "About 18",
            "most": "About 90: almost no system could be placed with any certainty",
        },
        reveal="**About 40.** Of the 106 systems, 18% came out high-risk, 42% low-risk and 1% prohibited; for 40%, it was unclear. The study: \"Thus, the percentage of high-risk systems in this sample ranges from 18% to 58%.\" Most unclear cases were in critical infrastructure, employment, law enforcement and product safety, often because a word of the Act could be read in more than one way, such as what counts as a task in hiring. The study used the Commission's draft of April 2021, and the final Act changed since, but a classification still rests on facts and words that people have to judge. So in this lesson, every answer comes with its reason.",
    )
    guess_unclear
    return (guess_unclear,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The questions in order.** The lessons of this module each asked one question of the AI Act. Taken in a fixed order, five of them give one level of the risk pyramid that you met in *Regulating by risk: before or after the harm*. First: is it an AI system? By Article 3, point 1, an AI system infers from the input it receives how to make its output, such as predictions, content, recommendations or decisions; a program that only follows rules that people wrote is not one, and the AI Act stops there. Second: is it in scope? By Article 2, the Act covers a system that is offered or used in the EU, or whose output is used there, and not a system only for military purposes or only for scientific research. The answer to both is often yes, and then the AI Act applies.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Forbidden, high or limited.** Third: does it do one of the practices that Article 5 forbids, such as social scoring or inferring emotions at work? Then the level is unacceptable, and the application may not be offered or used in the EU. Fourth: is it high-risk? By Article 6(2), a system whose use is in one of the eight areas of Annex III is high-risk, unless, by Article 6(3), it only does one of four small tasks, such as a narrow procedural task, and builds no profile of people, as in *When is a system high-risk?*. The rules for these systems apply from 2 December 2027. Fifth: does it have duties of transparency? By Article 50, a system that talks with people, or that makes text, images, sound or video, has duties from 2 August 2026, as in *Telling people: transparency duties for chatbots and deepfakes*. The first question that stops the application decides its level; an application past all five is minimal, with no new duties.
        """),
        mo.md(r"""
        **Your role decides your duties.** The level belongs to the application, and the duties to the people around it, as in *Provider, deployer, importer: roles in the value chain*. The **provider** makes the application and offers it under its own name; the **deployer** uses it under its own authority, at work. For a high-risk application, the provider has a conformity assessment done, draws up an EU declaration of conformity and affixes the CE marking, as in *CE marking: how EU product law works*; the deployer uses the application as its instructions say, lets people with the right competence, training and authority watch over it, and keeps its logs for at least six months (Article 26). The duties of Article 50 to tell people and to mark what the application makes are the provider's. So a deployer of a chatbot does not tell people itself: it checks that the provider built the chatbot to do so.
        """),
        mo.md(r"""
        **The GDPR alongside.** The GDPR does not wait for the AI Act: an application that uses personal data in the EU needs one of the six lawful bases, uses the data only for the purpose it named, and lets people have their data erased, as in *The GDPR for AI*. If a model of the application learned from personal data, the EDPB's question comes back: is the model anonymous? This holds for a program that is not an AI system as well.

        **What it means for the design.** A duty becomes a choice in the design: a first line that says "you are talking with an AI", a mark in every image, a person who looks at each decision of a high-risk application before it counts, a form that asks only for the data its purpose needs. The facts of an application also change with its design: a chatbot that stops scoring job applicants leaves the area of employment, and its level changes with it.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | `facts` | | in your project: the dictionary with the answers of your application to the questions of the AI Act | `facts["role"]` |
        | `level` | | in your project: the level of the risk pyramid where the facts of an application stop | `level(facts)` |
        | `duties` | | in your project: the list of duties that a level and a role bring | `duties(facts, rank)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act and the GDPR as they stood on 2 December 2026, and it simplifies: it leaves out the route of Annex I for products such as toys and medical devices, the exception for open-source systems, importers and distributors, the duties of deployers for emotion recognition and deepfakes, and general-purpose AI models; a high-risk application can have duties of transparency as well. For a real application, ask a lawyer."),
        L.watch_out("If you use an application only for yourself, outside your work, Article 2 leaves out the duties of a deployer, and you are not its provider either: the AI Act asks nothing of you. For this project, pick the role you would have if you made the application, or if your work used it."),
        L.watch_out("TownBot and the ten other applications are made up by the course; the study of appliedAI is real."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To take an AI application through the AI Act:

    1. Answer each question about the application as a fact: yes or no, or a word from a fixed list.
    2. Take the facts through the five questions in order: is it an AI system, is it in scope, a prohibited practice, high-risk, duties of transparency. The first answer that stops the application gives its level; past all five, it is minimal.
    3. From the level and your role, list your duties under the AI Act, and add a lawful basis under the GDPR when the application uses personal data in the EU.
    4. Write down why for each answer, and what each duty changes in the design.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    TownBot, the made-up chatbot of the first step, answers questions about waste and permits on the website of a town. The town uses it, and a company made it, so the town is a deployer. The course keeps TownBot's facts in `C.FACTS`, a dictionary with ten keys. The cell prints the facts that the five questions look at, and the two that decide the duties. Run the cell.
    """)
    return


@app.cell
def example_townbot():
    facts = C.FACTS
    print(facts["infers"], facts["eu"], facts["purpose"])
    print(facts["practice"], facts["area"], facts["narrow"])
    print(facts["talks"] or facts["makes"])
    print(facts["role"] == "provider", facts["eu"] and facts["personal"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    TownBot is an AI system, used in the EU, for neither military purposes nor research: the first two questions let it through. It does none of the prohibited practices, and its use is in no area of Annex III. It talks with people and makes text, so it stops at the fifth question: limited. The town is not the provider, so the duties to tell people and to mark the text belong to the company that made TownBot; if the town had built TownBot itself, it would have those duties as well. TownBot gets postcodes from some people, so the town needs a lawful basis under the GDPR. In Exercise 1, you write the facts of your own application; in Exercises 2 and 3, the functions that turn facts into a level and duties.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_facts():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The facts of your application

        `facts` is a dictionary with the answers of your own application to the questions of the AI Act: the application you described in the first step of the project, or one you use, such as a chatbot or the search in the photo app of your phone. Replace each `...` with a value from the table:

        | Key | The question | Value |
        |---|---|---|
        | `"infers"` | does it infer from its input how to make its output? | `True` or `False` |
        | `"eu"` | is it offered or used in the EU, or is its output used there? | `True` or `False` |
        | `"purpose"` | is it only for military purposes, only for research, or for something else? | `"military"`, `"research"` or `"other"` |
        | `"role"` | do you make it and offer it, or use it at work? | `"provider"` or `"deployer"` |
        | `"practice"` | which practice of Article 5 does it do? | a word of `C.PRACTICES`, or `"none"` |
        | `"area"` | in which area of Annex III is it used? | a word of `C.ANNEX_III`, or `"none"` |
        | `"narrow"` | in that area, does it only do a narrow task, with no profile of people? | `True` or `False` |
        | `"talks"` | does it talk with people, who might not see that it is an AI? | `True` or `False` |
        | `"makes"` | does it make text, images, sound or video, more than small edits? | `True` or `False` |
        | `"personal"` | does it use personal data? | `True` or `False` |

        The words of `C.PRACTICES` are `"manipulation"`, `"exploitation"`, `"social scoring"`, `"crime prediction"`, `"face scraping"`, `"emotions at work"`, `"sensitive sorting"`, `"remote identification"`, `"sexual deepfakes"` and `"abuse material"`, in the order of Article 5. The words of `C.ANNEX_III` are `"biometrics"`, `"critical infrastructure"`, `"education"`, `"employment"`, `"essential services"`, `"law enforcement"`, `"migration"` and `"justice"`.

        The check reads whether each key has a value that the table allows. What you answer is yours. Once it is right, your facts go into your project.
        """),
        L.task("Answer the ten questions for your own application."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facts():
    box_facts = L.code_box("facts", lines=14)
    box_facts
    return (box_facts,)


@app.cell(hide_code=True)
def check_facts(box_facts):
    result_facts = L.check("facts", box_facts.value)
    result_facts
    return (result_facts,)


@app.cell(hide_code=True)
def hints_facts():
    L.hints(
        "facts",
        [
            "A dictionary pairs each key with a value, with a comma after each pair. `True` and `False` go without quotes, and a word such as `\"deployer\"` goes between quotes. Under `\"role\"` comes `\"provider\"` when you make the application and offer it, and `\"deployer\"` when you use it at work.",
            "Check by hand with `facts[\"area\"] in C.ANNEX_III`: it gives `True` for an area that the lesson knows. So the check expects `True` there, unless your area is `\"none\"`, and a value from the table for each of the other keys.",
            "`    \"role\": \"___\",`",
        ],
        why="The solution gives TownBot's facts, from the worked example: the town uses TownBot, which a company made, so its role is `\"deployer\"`. The check reads only whether each value is one that the table allows, so the facts of any application of your own are right too.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The level of an application

        `level(facts)` takes `facts` through the five questions and gives the level where they stop: `"outside"`, `"unacceptable"`, `"high"`, `"limited"` or `"minimal"`. The start code asks the first questions. When `facts["infers"]` or `facts["eu"]` is `False`, the application is `"outside"`; when `facts["purpose"]` is not `"other"`, it is `"outside"` as well; and when `facts["practice"]` is not `"none"`, it is `"unacceptable"`. Replace the `...` with the condition for `"high"`: the area in `facts` is not `"none"`, and the task is not narrow. After it, the start code gives `"limited"` when `facts["talks"]` or `facts["makes"]` holds, and `"minimal"` for the rest. `C.SYSTEMS` holds the facts of eleven applications, made up by the course.

        The check calls `level(C.SYSTEMS["TownBot"])`, which should give `"limited"`. Then `level(C.SYSTEMS["cv ranker"])`, which should give `"high"`. Then more cases, with the form sorter and three applications outside the AI Act among them.
        """),
        L.task("Give the level `\"high\"` when the area is not `\"none\"` and the task is not narrow."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=13)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "`facts` is a dictionary, so `facts[\"area\"]` gives the area, `\"none\"` when the application is in no area of Annex III, and `facts[\"narrow\"]` whether the task is narrow. `!=` asks whether two values differ, `not` turns `True` into `False`, and `and` asks for both.",
            "Check by hand with `level(C.SYSTEMS[\"form sorter\"])`: its area is `\"essential services\"`, but its task is narrow, so it is not high-risk, and it neither talks with people nor makes content. So the check expects `\"minimal\"`.",
            "`    if facts[\"area\"] != ___ and not facts[___]:`",
        ],
        why="`facts[\"area\"] != \"none\" and not facts[\"narrow\"]` asks for an area of Annex III and more than a narrow task. In the cases that the check shows first, no application has a narrow task, so a condition without `facts[\"narrow\"]` only shows up as wrong in the other cases, such as the form sorter, which works in an area of Annex III but only sorts forms, a narrow task that Article 6(3) takes out of the high level.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duties():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The duties of an application

        `duties(facts, rank)` gives the list of duties for `facts`, with `rank` the level that `level` gives. The start code gives back `["stop"]` when `rank` is `"unacceptable"`. Otherwise, it starts an empty list `found`, and `provider` is `True` when `facts["role"]` is `"provider"`. When `rank` is `"high"`, `found.append` adds `"conformity"` for a provider, and `"oversight"` for a deployer. Replace the `...` with the condition for `"tell"`: `rank` is not `"outside"`, the role is provider, and the application talks with people. After it, the start code adds `"mark"` in the same way when `facts["makes"]` holds, and `"lawful basis"` when `facts["eu"]` and `facts["personal"]` hold. Then it gives back `found`.

        The check calls `duties(C.SYSTEMS["shop chatbot"], "limited")`, which should give `["tell", "mark", "lawful basis"]`. Then `duties(C.SYSTEMS["TownBot"], "limited")`, which should give `["lawful basis"]`. Then more cases, with the help desk bot, outside the AI Act, among them.
        """),
        L.task("Add `\"tell\"` when `rank` is not `\"outside\"`, the role is provider, and the application talks with people."),
    ])
    return


@app.cell(hide_code=True)
def exercise_duties():
    box_duties = L.code_box("duties", lines=17)
    box_duties
    return (box_duties,)


@app.cell(hide_code=True)
def check_duties(box_duties):
    result_duties = L.check("duties", box_duties.value)
    result_duties
    return (result_duties,)


@app.cell(hide_code=True)
def hints_duties():
    L.hints(
        "duties",
        [
            "`rank` is the level, so `rank != \"outside\"` asks whether the application is inside the AI Act. `provider` is `True` for a provider, and `facts[\"talks\"]` says whether the application talks with people. `and` asks for all three.",
            "Check by hand with `duties(C.SYSTEMS[\"help desk bot\"], \"outside\")`: it talks with people, but it is not used in the EU, so the AI Act asks nothing of it, and without the EU, the GDPR asks nothing here either. So the check expects `[]`.",
            "`    if rank != ___ and ___ and facts[\"talks\"]:`",
        ],
        why="`rank != \"outside\" and provider and facts[\"talks\"]` asks for an application inside the AI Act, a provider, and a system that talks with people. In the cases that the check shows first, both applications are inside the AI Act, so a condition without `rank` only shows up as wrong in the other cases, such as the help desk bot: outside the EU, the AI Act asks nothing, not even to tell people.",
    )
    return


@app.cell(hide_code=True)
def text_own_report():
    mo.md(r"""
    ### What your project can do now

    Your project now holds four parts: the description of your application from the first step, and your `facts`, `level` and `duties`. The report below reads all four from your project; a part you have not made yet comes from the course, with TownBot. Each question gets your answer and the course's reason; then come the level and the duties, each duty with what it means for the design. Read the reasons: does each one fit your application? If one does not, change your facts in Exercise 1 and check them again, and the report follows.
    """)
    return


@app.cell(hide_code=True)
def demo_report(result_duties, result_facts, result_level):
    _r = (result_facts, result_level, result_duties)   # so that this cell runs after every check
    mo.Html(C.report(L.lang))
    return


@app.cell(hide_code=True)
def text_exercise_tell():
    mo.md(r"""
    ### Exercise 4. Who tells TownBot's users?

    The town uses TownBot on its website, and a company made TownBot and offers it to towns. By your functions, TownBot is `"limited"`, and the town gets only `"lawful basis"`.
    """)
    return


@app.cell(hide_code=True)
def choice_tell_cell():
    choice_tell = L.choice(
        "tell",
        question="Who must make sure that people know they are talking with an AI when they use TownBot?",
        options={
            "town": "The town, since it puts TownBot on its website",
            "right": "The company that made TownBot, its provider",
            "nobody": "Nobody, since a limited risk brings no duties",
            "people": "The people of the town themselves, since each of them can see on the website whether an answer came from an official or a computer",
        },
        correct="right",
        why={
            "right": "Right: by Article 50(1), the provider designs a system that talks with people so that they are told; the town, a deployer, can check that TownBot does so before it uses TownBot. What would change if the town had built TownBot itself?",
            "town": "The town is a deployer, and Article 50(1) gives this duty to the provider. Who designs TownBot?",
            "nobody": "Limited is the level of the duties of transparency, so someone does have a duty here. Who?",
            "people": "Telling people is a duty under the AI Act, not a task for the people themselves. Whose duty is it?",
        },
    )
    choice_tell
    return (choice_tell,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en) and [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en), you met the two laws one part at a time; here you put the parts together for one application, your own from [Project: describe your AI application and test it with people](/course/open/hai-project-user-test?lang=en). By your `level`, three of the eleven applications are outside the AI Act, one is unacceptable, two are high-risk, three are limited and two are minimal. By your `duties`, six need a lawful basis under the GDPR, the tax calculator among them, which is not an AI system; only the shop chatbot must tell people that they talk with an AI, since TownBot's town is a deployer. Placing a system is not always clear: in the study of appliedAI, 40% of 106 systems could not be placed with certainty, so the reason for each answer matters as much as the answer. Your facts, `level` and `duties` are in your project now. In *Managing AI risk: frameworks, appetite and residual risk*, you look at how an organization manages the risks that remain.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_tell, result_duties, result_facts, result_level):
    L.wrap_up(result_facts, result_level, result_duties, choice_tell)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
