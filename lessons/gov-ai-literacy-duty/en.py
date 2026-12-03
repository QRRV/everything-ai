# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-literacy-duty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-literacy-duty", "en")
    C = L.checks   # missing, in_scope and duty_on, the steps, plans and people, the key days, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en) and [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="`used` is `{\"ChatPal\", \"CVSorter\", \"PixelDraw\"}`, the AI tools in use, and `inventory` is `{\"ChatPal\", \"CodeMate\"}`. What does `used - inventory` give?",
        options={
            "both": "`{\"ChatPal\"}`",
            "right": "`{\"CVSorter\", \"PixelDraw\"}`",
            "other": "`{\"CodeMate\"}`",
            "all": "`{\"ChatPal\", \"CVSorter\", \"CodeMate\", \"PixelDraw\"}`",
        },
        correct="right",
        why={
            "right": "Right: `a - b` keeps the items of `a` that are not in `b`, so CVSorter and PixelDraw are shadow AI, in use without being in the inventory. Who has learned what those two tools can get wrong?",
            "both": "`{\"ChatPal\"}` is `used & inventory`, the tools in both sets. Which tools are in use but not in the inventory? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "other": "CodeMate is in the inventory, but nobody uses it. Which tools does `used - inventory` keep? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "all": "That is <code>used &#124; inventory</code>, the tools in at least one of the two sets. Which tools does `-` keep? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def quick_check_apply():
    quick_apply = L.choice(
        "quick-apply",
        question="The AI Act entered into force on 1 August 2024. From which day did its first two chapters, with the general provisions and the prohibited practices, apply?",
        options={
            "published": "12 July 2024",
            "late": "2 August 2026",
            "right": "2 February 2025",
            "never": "2 December 2027, since the Digital Omnibus moved every part of the AI Act to one later day",
        },
        correct="right",
        why={
            "right": "Right: Chapters I and II apply from 2 February 2025. Article 4, on AI literacy, is in Chapter I. What did that article ask of providers and deployers from that day on?",
            "published": "On 12 July 2024, the AI Act was published in the Official Journal; it entered into force on 1 August 2024, and its rules apply later, part by part. When did the first two chapters apply? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
            "late": "2 August 2026 is the day from which most of the AI Act applies. Did the first two chapters wait that long? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
            "never": "The Digital Omnibus moved some days, such as those for high-risk systems, not every part. When did the first two chapters apply? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
        },
    )
    quick_apply
    return (quick_apply,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization drew up roles, a policy and an inventory of its AI tools. Those tools are used by people: a seller who answers customers with a chatbot, a manager who reads a summary, a bookkeeper from outside who lets software sort the invoices. In [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en), you saw that the first rules of the AI Act apply from 2 February 2025. One of them is Article 4, on AI literacy: what an organization owes the people who work with AI on its behalf. In 2026, the Digital Omnibus changed the wording of that article. With the Python you know, you check which steps a training plan leaves out, find the people the duty counts, and say which wording holds on a given day.

    **An everyday example.** A café buys a coffee machine with a steam wand that can burn. The owner shows everyone who works behind the bar how it works and what can go wrong: the staff, and the temp who helps out on Saturdays. The cleaner who never uses the machine needs no lesson, and nobody needs a diploma; what matters is that whoever uses it knows enough to use it safely.
    """)
    return


@app.cell(hide_code=True)
def predict_days():
    guess_days = L.guess(
        "days",
        question="On 2 February 2025, Article 4 started to apply with the word \"ensure\": providers and deployers had to ensure a sufficient level of AI literacy. How long did that first wording hold before the Digital Omnibus softened it? Answer before you read on.",
        options={
            "month": "One month",
            "right": "About a year and a half",
            "years": "Five years",
            "still": "It still holds, since only a new treaty between all Member States can change an article of the AI Act",
        },
        reveal="**About a year and a half.** 540 days, from 2 February 2025 to 26 July 2026. On 27 July 2026, the Digital Omnibus entered into force, and since that day Article 4 says that providers and deployers \"shall take measures to support the development of AI literacy of their staff\". In Exercise 3, you find the key word of the article for any day.",
    )
    guess_days
    return (guess_days,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **AI literacy.** Article 3(56) of the AI Act defines AI literacy as the "skills, knowledge and understanding that allow providers, deployers and affected persons" to make an informed deployment of AI systems, and "to gain awareness about the opportunities and risks of AI and possible harm it can cause". So it is more than knowing which button to press: it is knowing what a system can do, where it goes wrong, and what that means for the people it affects. A provider develops an AI system, or has one developed, and puts it on the market under its own name; a deployer uses an AI system under its own authority in its work, such as a bakery that writes its emails with a chatbot.

        **The first duty.** Article 4 applies from 2 February 2025, as part of Chapter I. In its first wording, in the words of the Commission on 4 February 2025, it "requires providers and deployers of AI systems to ensure a sufficient level of AI literacy to their staff", and of the other persons who operate or use AI systems on their behalf. In its questions and answers, the Commission writes that providers and deployers "should consider at least the following steps and questions": (a) a general understanding of AI in the organization, of what AI is, how it works and what its chances and risks are; (b) the role of the organization, as a provider or a deployer of AI systems; (c) the risk of the AI systems it provides or uses; and (d) building its AI literacy on that analysis, with the differences in what the staff know and the context in which the systems are used. The course calls these four steps general, role, risk and context.

        **Who counts.** The duty concerns everyone in the organization who deals directly with an AI system, not only the experts, and the other persons who work under its remit without being employees: "It could be, for example, a contractor, a service provider, a client." Staff who use a chatbot such as ChatGPT for their work count as well: "Yes, they should be informed about the specific risks, for example hallucination." Someone who never touches an AI system for the organization is outside the duty.

        **What the law does not ask.** The Commission is clear: a certificate is not needed. An organization can keep an internal record of its trainings, and Article 4 "does not entail an obligation to measure the knowledge of AI of employees". The article names no hours, no course and no test. And: "The supervision and enforcement rules apply from 2 August 2026 onwards." The national market surveillance authorities supervise, with penalties set by national law.

        **The Omnibus.** On 19 November 2025, the Commission proposed the Digital Omnibus on AI. Among much else, it replaced "the mandatory obligation for providers and deployers of AI systems to ensure AI literacy among their staff" with a task for the Commission and the Member States; the Commission estimated the savings at 222.75 million euros. The European Parliament approved the Omnibus on 16 June 2026, with 423 votes for, 57 against and 174 abstentions. It was published as Regulation (EU) 2026/1744 and entered into force on 27 July 2026. Since then, providers and deployers "shall take measures to support the development of AI literacy of their staff", and "This obligation does not require providers or deployers to guarantee any specific level of AI literacy". In turn, "The Commission and the Member States shall support and facilitate the efforts of providers and deployers". A law firm summed it up: "The AI Omnibus softens the AI literacy obligation under Article 4 of the AI Act."

        **What stays.** Article 4 is still a duty of providers and deployers, and the supervision still starts on 2 August 2026. For those who deploy a high-risk AI system, the Commission adds that "the obligation to ensure that their staff is trained to ensure human oversight remains in place." (Article 26); under the Omnibus, the rules for the high-risk systems of Annex III apply from 2 December 2027. To help, the Commission collects examples: its living repository holds "more than 40 AI literacy initiatives".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, a timeline from August 2024 to the end of 2026, with the key word of Article 4 in three bands: none until 2 February 2025, ensure from that day, and support from 27 July 2026, when the Omnibus entered into force; the Omnibus was proposed on 19 November 2025. Below it, the four steps of the Commission's minimum, with the short names the course gives them. Supervision starts on 2 August 2026, six days after the softer wording.

        **The data in code.** `C.STEPS` is the list of the four steps: `["general", "role", "risk", "context"]`. `C.PLANS` holds the training plans of four made-up organizations, `"bakery"`, `"clinic"`, `"garage"` and `"school"`, each a dict with the hours of training per year for each step, such as `C.PLANS["bakery"]`, which is `{"general": 2, "role": 1, "risk": 0, "context": 1}`. `C.STAFF` holds the five people of a made-up bakery, each a dict with a role, a kind and a list of AI systems, such as `C.STAFF[0]`, which is `{"role": "owner", "kind": "staff", "systems": ["ChatPal", "PixelDraw"]}`. `C.SHOP` holds the two people of a second shop, `C.OUTSIDE` the three people from outside who work for the bakery, and `C.PEOPLE` is `C.STAFF + C.OUTSIDE`. A day is one number, as in [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en): `20260727` is 27 July 2026. The steps and the days come from the sources; the organizations, plans, people and AI systems are made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI literacy** | AY-eye LIT-er-uh-see | the skills, knowledge and understanding to use AI systems with care, and to know their chances, risks and possible harm (AI Act, Article 3(56)) | |
        | **AI literacy duty** | AY-eye LIT-er-uh-see DYOO-tee | the duty of Article 4 of the AI Act: providers and deployers take measures for the AI literacy of their staff and of the others who use AI systems on their behalf | `C.STEPS` |
        | **provider** | pruh-VY-der | under the AI Act, whoever develops an AI system, or has one developed, and puts it on the market under its own name | `"role"` |
        | **deployer** | di-PLOY-er | under the AI Act, whoever uses an AI system under its own authority in its work; personal use does not count | `"role"` |
        | `len(a_list) > 0` | | holds when the list has at least one item | `len(C.STAFF[0]["systems"]) > 0` gives `True` |
        | `a_list[k]["key"]` | | the value of a key in the dict at place `k` of a list | `C.STAFF[0]["role"]` gives `"owner"` |
        | `20260727` | | a day written as one number: the year, then the month and the day with two digits each, so a later day is a larger number | `20250202 < 20260727` gives `True` |
        """),
        L.watch_out("This lesson is not legal advice. The AI Act is summarized here as the course read Article 4 after the Digital Omnibus, and the questions and answers of the Commission, on 3 December 2026. The organizations, the training plans with their hours, the people and the AI systems of the exercises are made up by the course: the law names no hours."),
        L.watch_out("A softer duty is still a duty. Since 27 July 2026, no specific level of AI literacy is required, but providers and deployers must still take measures, and from 2 August 2026 national authorities supervise them."),
        L.watch_out("One general course with a certificate for everyone is not the same as AI literacy. What a person needs depends on the role, the risks of the systems used and the context: a single training can miss the one system that matters most for a team."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To meet the duty of AI literacy in an organization:

        1. List the AI systems the organization provides or uses, and who works with each one, its own staff and the people from outside alike.
        2. Give everyone in scope a general understanding of AI: what it is, how it works, what it can do and where it goes wrong.
        3. Add what the role of the organization asks: a provider that builds a system needs different knowledge from a deployer that uses one.
        4. Add the risks of each system, and fit the training to what people already know and to the context in which they use it.
        5. Keep a record of what was done, and look at it again when a system, a role or the law changes.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell counts the steps, shows the first and the last, looks up the hours two plans give to the risks, goes through the staff of the bakery, and compares two days with the day of the Omnibus. Run the cell.
    """)
    return


@app.cell
def example_steps():
    print(len(C.STEPS), C.STEPS[0], C.STEPS[-1])
    print(C.PLANS["bakery"]["risk"], C.PLANS["clinic"]["risk"])
    for person in C.STAFF:
        print(person["role"], len(person["systems"]))
    print(20250202 < 20260727, 20261201 < 20260727)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The minimum approach has 4 steps, from `general` to `context`. `C.PLANS["bakery"]["risk"]` gives `0`: the bakery gives no hours to the risks, and the clinic gives `4`. The loop `for person in C.STAFF:` takes the people one by one: the owner uses 2 AI systems, the baker 0, the seller 1, the driver 1 and the cleaner 0. A later day is a larger number, so `20250202 < 20260727` gives `True`: 2 February 2025 comes before the Omnibus, and 1 December 2026 does not. In Exercise 1, `missing` finds the steps a plan gives no hours to; in Exercise 2, `in_scope` finds the people who use an AI system; in Exercise 3, `duty_on` gives the key word of Article 4 on a given day.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What does a plan leave out?

        `missing(plan, steps)` gives the steps that a training plan gives no hours to, in the order of `steps`. `plan` is a dict with the hours for each step, like `C.PLANS["bakery"]`, and `steps` a list of steps like `C.STEPS`. The loop goes through the steps, one `step` at a time, and each time the condition holds, `gaps.append(step)` adds the step to `gaps`. Replace the `...` with a condition: the plan gives `step` 0 hours.

        The check calls `missing(C.PLANS["bakery"], C.STEPS)`, which should give `["risk"]`. Then `missing(C.PLANS["garage"], C.STEPS)`, which should give `["role", "risk", "context"]`. Then more cases, with a plan of half an hour and a shorter list of steps among them.
        """),
        L.task("Make the condition hold for a step without hours."),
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
            "`plan[step]` gives the hours that the plan gives `step`. A step without hours has the number 0 there. Which sign says that two numbers are equal?",
            "Check by hand with `missing(C.PLANS[\"bakery\"], C.STEPS)`: the bakery gives 2 hours to general, 1 to role, 0 to risk and 1 to context. Only risk has 0 hours, so the check expects `[\"risk\"]`.",
            "`        if plan[step] ___ 0:`",
        ],
        why="`plan[step] == 0` holds for a step without hours, whatever the plan. The check first shows plans with whole hours, so `plan[step] < 1` gives the same there; but half an hour is training as well: `missing({\"general\": 0.5, \"role\": 2, \"risk\": 0, \"context\": 1}, C.STEPS)` should give `[\"risk\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_scope():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who counts?

        `in_scope(people)` gives the roles of the people who use at least one AI system for the organization, its own staff and the people from outside alike. `people` is a list of dicts like `C.STAFF`, each with a `"role"`, a `"kind"` and a list of `"systems"`. The loop goes through the people, one `person` at a time, and each time the condition holds, `roles.append(person["role"])` adds the role to `roles`. Replace the `...` with a condition: the list of systems of `person` is not empty.

        The check calls `in_scope(C.STAFF)`, which should give `["owner", "seller", "driver"]`. Then `in_scope(C.SHOP)`, which should give `["manager"]`. Then more cases, with the people from outside and an empty list among them.
        """),
        L.task("Make the condition hold for a person who uses at least one AI system."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_scope():
    box_in_scope = L.code_box("in_scope", lines=7)
    box_in_scope
    return (box_in_scope,)


@app.cell(hide_code=True)
def check_in_scope(box_in_scope):
    result_in_scope = L.check("in_scope", box_in_scope.value)
    result_in_scope
    return (result_in_scope,)


@app.cell(hide_code=True)
def hints_in_scope():
    L.hints(
        "in_scope",
        [
            "`person[\"systems\"]` is the list of AI systems of one person, and `len(person[\"systems\"])` the number of systems in it. Which sign says that one number is larger than another?",
            "Check by hand with `in_scope(C.SHOP)`: the manager uses ChatPal, so 1 system, and the trainee uses none. So the check expects `[\"manager\"]`.",
            "`        if len(person[\"systems\"]) ___ 0:`",
        ],
        why="`len(person[\"systems\"]) > 0` holds for everyone who uses an AI system, staff or not. The check first shows the people of the bakery and the shop, who are all staff, so a condition that asks for `person[\"kind\"] == \"staff\"` as well gives the same there; but the duty counts the people from outside who work for the organization too: `in_scope(C.PEOPLE)` should give the bookkeeper and IT support as well.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duty_on():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which wording holds on a day?

        `duty_on(day)` gives the key word of Article 4 on a given day: `"none"` before 2 February 2025, `"ensure"` while the first wording held, and `"support"` once the Digital Omnibus had entered into force. `day` is a day written as one number, such as `20260727`. The first `if` already gives `"none"` for a day before 2 February 2025. Replace the `...` with a condition: `day` comes before 27 July 2026, the day the Omnibus entered into force.

        The check calls `duty_on(20250601)`, which should give `"ensure"`. Then `duty_on(20261201)`, which should give `"support"`. Then more cases, with the day of the Omnibus itself and the days around it among them.
        """),
        L.task("Make the condition hold for a day before the Omnibus entered into force."),
    ])
    return


@app.cell(hide_code=True)
def exercise_duty_on():
    box_duty_on = L.code_box("duty_on", lines=7)
    box_duty_on
    return (box_duty_on,)


@app.cell(hide_code=True)
def check_duty_on(box_duty_on):
    result_duty_on = L.check("duty_on", box_duty_on.value)
    result_duty_on
    return (result_duty_on,)


@app.cell(hide_code=True)
def hints_duty_on():
    L.hints(
        "duty_on",
        [
            "`day` is the day asked for, as one number, and `20260727` is 27 July 2026, the day the Omnibus entered into force. Which sign says that one number is smaller than another?",
            "Check by hand with `duty_on(20250601)`: 1 June 2025 is not before 2 February 2025, so the first `if` lets it pass. 20250601 is smaller than 20260727, so the check expects `\"ensure\"`.",
            "`    if day ___ 20260727:`",
        ],
        why="`day < 20260727` holds for every day before the Omnibus, and not on the day itself. The check first shows days far from 27 July 2026, so `<=` gives the same there; but on the day the Omnibus entered into force, the new wording holds: `duty_on(20260727)` should give `\"support\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In its questions and answers on Article 4, the Commission takes up a question that many organizations asked: does every member of staff who uses an AI system need a certificate to show AI literacy, for example after a course?
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does the Commission answer?",
        options={
            "test": "Yes, after a yearly test that each person must pass",
            "right": "No certificate is needed; an organization can keep its own record of the trainings",
            "approved": "Yes, a certificate from a course that the Commission approved, with at least 16 hours for each member of staff",
            "gone": "No, since the Omnibus took Article 4 out of the AI Act",
        },
        correct="right",
        why={
            "right": "Right: the Commission writes that a certificate is not needed. An organization can keep an internal record of its trainings, and the article asks for no hours and no test. Which of your three functions could such a record help with?",
            "test": "Article 4 \"does not entail an obligation to measure the knowledge of AI of employees\". What can an organization keep instead?",
            "approved": "The AI Act names no course, no hours and no certificate. What can an organization keep instead?",
            "gone": "The Omnibus softened the wording of Article 4; the duty is still there. What does the Commission say about certificates?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization took stock of its AI tools; here, the people who use those tools need to know enough about them. In [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en), Article 4 was among the first rules to apply. By your `missing`, the four made-up plans leave out 5 steps in all: only the clinic covers every step, and the garage misses three. By your `in_scope`, 5 of the 8 people of the bakery count, the bookkeeper and IT support among them, though they are not its staff. By your `duty_on`, the key word was "ensure" for 540 days, from 2 February 2025 to 26 July 2026, and "support" from 27 July 2026, six days before supervision started. Next on the route of this domain comes *Setting up an AI literacy program*: how to give each role what it needs.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_duty_on, result_in_scope, result_missing):
    L.wrap_up(result_missing, result_in_scope, result_duty_on, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
