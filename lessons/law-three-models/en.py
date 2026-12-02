# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-three-models. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-three-models", "en")
    C = L.checks   # agree, must_file and months, the course's table of three regions, the course-made services, the rules and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_office():
    quick_office = L.choice(
        "quick-office",
        question="Under the AI Act, who supervises the providers of general-purpose AI models?",
        options={
            "national": "Each country's market surveillance authority",
            "right": "The European Commission, through its AI Office",
            "court": "The Court of Justice",
            "dpa": "The data protection authority of the country where the provider has its seat, since models are trained on personal data",
        },
        correct="right",
        why={
            "right": "Right: the Commission supervises these providers itself, through its AI Office, for the whole EU. Do the US and China organize their rules for AI in the same way?",
            "national": "The market surveillance authorities of the countries check the AI systems on their markets, but not the providers of general-purpose AI models. Who supervises those providers? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "court": "The Court of Justice rules on how EU law is to be read, but it does not supervise anyone. Who supervises the providers of general-purpose AI models? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "dpa": "A data protection authority supervises the GDPR, not the duties that the AI Act sets for general-purpose AI models. Who supervises those providers? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_office
    return (quick_office,)


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="A company with a total worldwide annual turnover of 1 billion euros breaks a ban of Article 5. Up to how much can the fine be?",
        options={
            "fixed": "35 million euros",
            "right": "70 million euros",
            "one": "7 million euros",
            "free": "No cap applies, since each country sets its own penalties for the bans",
        },
        correct="right",
        why={
            "right": "Right: 7% of 1 billion is 70 million euros, more than 35 million, and the higher of the two holds. Does every region regulate AI with one law like this?",
            "fixed": "35 million euros is the fixed amount, but for a large company the higher of the two holds. What is 7% of 1 billion? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "one": "7 million euros is 7% of 100 million, not of 1 billion. What is 7% of 1 billion, and which of the two amounts holds? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "free": "Each country sets its own penalties, but below the caps of Article 99. Which cap holds for breaking a ban? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An AI system built in one country is often used in many others. The EU, the US and China, three of the largest markets for AI, each regulate it in their own way. In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), you saw how the EU enforces its one broad law. This lesson puts the EU next to the US and China: who makes the rules, how broad they are, and what they ask. In this lesson, you write a function that finds the features on which two regions agree, a function that decides whether a service in China needs an algorithm filing, and a function that counts the months from when a rule is issued to when it applies.

    **An everyday example.** Think of the rules for new kinds of vehicles. One country writes one rulebook for every vehicle, from bikes to trucks, with stricter rules for the more dangerous ones. Another writes no rulebook for new vehicles: the old traffic rules apply, the government issues orders, and each state adds rules of its own. A third writes a short new rulebook each time a new vehicle shows up, such as the e-scooter. All three want safe roads; they differ in how they get there.
    """)
    return


@app.cell(hide_code=True)
def predict_filings():
    guess_filings = L.guess(
        "filings",
        question="China asks the providers of some generative AI services to record them with its internet regulator. By 31 October 2026, about how many generative AI services were on that list? Answer before you read on.",
        options={
            "right": "About 1,250",
            "few": "About 12",
            "hundred": "About 125",
            "none": "None yet, since China only regulates AI from 2027",
        },
        reveal="**About 1,250**: by a count that China's internet regulator, the Cyberspace Administration of China (CAC), published on 20 November 2026, 1,245 generative AI services had completed the filing by 31 October 2026, 133 of them in September and October alone, and 955 apps and functions that use a filed service had been registered. China has had rules for generative AI services since August 2023. In Exercise 2, you decide which services must file.",
    )
    guess_filings
    return (guess_filings,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The EU: one broad law.** The EU regulates AI with one broad law, the AI Act, Regulation (EU) 2024/1689, published on 12 July 2024. It covers AI systems in every sector, sorted by risk: some practices are banned, high-risk systems must meet requirements and be registered in an EU database, some systems must tell people that they deal with AI or that content is generated, and providers of general-purpose AI models have duties of their own. It rests on fundamental rights and on the way the EU makes products safe, and the European Parliament and the Council adopted it as a law. Its rules apply in steps: the bans from 2 February 2025, the rules for general-purpose AI models from 2 August 2025, most other rules from 2 August 2026, and, since the Digital Omnibus on AI, the high-risk rules of Annex III from 2 December 2027 and those of Annex I from 2 August 2028. Laws the EU already had, such as the GDPR, keep applying. The picture shows the three ways side by side.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The US: existing laws, orders and the states.** The US has no broad federal AI law. Laws it already had apply to AI as well: a lender that decides with AI must still follow the Equal Credit Opportunity Act, and a landlord the Fair Housing Act. Federal AI policy comes mostly from the president, through executive orders: orders that tell federal agencies what to do, and that a next president can revoke. Executive Order 14110 of 30 October 2023, on safe and trustworthy AI, was revoked in January 2025, and Executive Order 14179 of 23 January 2025 set the policy "to sustain and enhance America's global AI dominance". Meanwhile, the states make laws of their own: California's SB 53, on the developers of the largest models, applies from 1 January 2026, and Colorado replaced its AI Act of 2024, which never took effect, with a new act, signed on 14 May 2026, that applies from 1 January 2027. In July 2025, the Senate voted 99 to 1 to drop a ten-year freeze on state AI laws from a bill. An order of 11 December 2025 set up a task force to challenge state AI laws in court, but no federal law overrides them yet.
        """),
        mo.md(r"""
        **China: a rule for each technology.** China regulates AI with "a series of targeted and binding regulations", each for one technology, made by its internet regulator, the Cyberspace Administration of China (CAC), together with other ministries. The rules on recommendation algorithms apply from 1 March 2022: users can turn recommendations off, and a service may not charge users different prices without good reason. The rules on deep synthesis, China's name for technology that generates or edits text, images, sound and video, apply from 10 January 2023: generated content carries a watermark, and a clear label where it could mislead. The interim measures for generative AI services apply from 15 August 2023, to services offered to the public in China; research and use inside a company stay outside them. Rules on labels for all AI-generated content followed on 1 September 2025, and rules for AI that acts like a person, such as an AI companion, on 15 July 2026, with no virtual partners or relatives for minors. The rules ask content to follow the line of the state as well: the rules on deep synthesis ask it to "adhere to the correct political direction". In 2026, China put a broad AI law on its legislative agenda, but no draft has been published.
        """),
        mo.md(r"""
        **Algorithm filing.** Several of China's rules ask for an algorithm filing: a provider whose service can sway public opinion or mobilize people records its algorithm with the CAC, with basic facts about it and a self-assessment of its security. For generative AI, a security assessment comes with it. The public list shows the company, a short description and a filing number; the self-assessment stays private. The EU has a register as well, the EU database for high-risk systems; the US has none at the federal level.
        """),
        mo.md(r"""
        **Where they agree.** Under the differences, the three share some ground: in all three, laws from before AI, such as laws against discrimination, keep applying to AI. They differ in who makes the rules. In the EU, a parliament adopted the AI Act; in the US and China, the national rules come mostly from the executive: a president, or ministries. Rules from the executive can come and go quickly; a law of a parliament takes longer to make, and to change.
        """),
        mo.md(r"""
        **The data.** `C.MODELS` holds, for `"EU"`, `"US"` and `"China"`, a dict with six features and `True` or `False` for each: `"existing laws apply"`, `"one broad AI law"`, `"rules for generative AI"`, `"labels on AI content"`, `"register of AI systems"` and `"rules from the executive"`. It describes the rules of the union or the country as a whole on 2 December 2026, not those of US states or Chinese provinces, as the course simplifies them. `C.SERVICES` holds seven generative AI services that the course made up, each a dict with the keys `"public"`, offered to the public in China, `"opinion"`, able to sway public opinion, and `"mobilizing"`, able to mobilize people. `C.RULES` holds twelve rules of the three regions, each a dict with its `"region"`, the date it was `"issued"`, signed or published, and the date from which it `"applies"`; a date is a dict with a `"year"` and a `"month"`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **algorithm filing** | AL-guh-rith-um FY-ling | in China: recording an algorithm with the Cyberspace Administration of China (CAC), with basic facts and a self-assessment of its security, for a service that can sway public opinion or mobilize people | `must_file(service)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026, the Chinese rules in English translations and summaries. The table in `C.MODELS` is the course's simplification: real rules have exceptions, the rules of US states and of Chinese provinces are left out, and some EU rules in it, such as the register for high-risk systems, apply only from 2 December 2027."),
        L.watch_out("The services in `C.SERVICES` are made up, and `must_file` simplifies the rule: whether a real service must be filed is for the CAC to decide, and other duties, such as the security assessment and the labels, come on top."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare how two regions regulate AI:

    1. Is there one broad law, a rule for each technology, or mostly laws that already existed?
    2. Who makes the rules: a parliament, or the executive, such as a president or a ministry?
    3. What do the rules ask: a register, labels, checks before launch, rules for content?
    4. Whom do they cover: every system, only services offered to the public, or only systems of a certain risk?
    5. When does each rule apply, at once or in steps?
    6. Put the answers side by side: where do the two regions agree, and where not?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell takes the EU from `C.MODELS`, compares one feature of the EU and the US, and tests whether the EU and China have the same value for another. Then it shows the three keys of the video feed in `C.SERVICES`, works out two conditions that differ only in their brackets, and shows the two dates of the bans of the AI Act in `C.RULES`. Run the cell.
    """)
    return


@app.cell
def example_models():
    eu = C.MODELS["EU"]
    print(eu["one broad AI law"], C.MODELS["US"]["one broad AI law"])
    print(eu["existing laws apply"] == C.MODELS["China"]["existing laws apply"])
    feed = C.SERVICES["video feed"]
    print(feed["public"], feed["opinion"], feed["mobilizing"])
    print(False and True or True, False and (True or True))
    bans = C.RULES["AI Act bans"]
    print(bans["issued"], bans["applies"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `eu["one broad AI law"]` gives `True`, and the same feature of the US `False`: on this feature, the two differ. The `==` gives `True`: the EU and China agree that the laws they already had apply. The video feed is offered to the public and can sway opinion, but it cannot mobilize people. `False and True or True` gives `True`: Python joins with `and` first, so it works out `False and True`, and then `or True`. With brackets around the `or`, Python works out `True or True` first, and the outcome is `False`. The bans of the AI Act were published in July 2024 and apply from February 2025. In Exercise 1, `agree` gives the features on which two regions agree; in Exercise 2, `must_file` decides whether a service needs an algorithm filing; in Exercise 3, `months` counts the months from when a rule is issued to when it applies.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Where do two regions agree?

        `agree(models, a, b)` gives a list of the features on which two regions have the same value. `models` is a dict like `C.MODELS`, with for each region a dict of features, and `a` and `b` are two regions, such as `"EU"` and `"US"`. The start code goes through each `feature` of `models[a]` with a for-loop, and adds it to the list `same` with `append` when the condition holds; after the for-loop, it gives back `same`. Replace the `...` with a condition that is `True` when regions `a` and `b` have the same value for `feature`.

        The check calls `agree(C.MODELS, "EU", "China")`, which should give `["existing laws apply", "rules for generative AI", "labels on AI content", "register of AI systems"]`. Then `agree(C.MODELS, "EU", "US")`, which should give `["existing laws apply"]`. Then more cases, with the US and China and two made-up regions among them.
        """),
        L.task("Make the condition of `agree` hold when regions `a` and `b` have the same value for `feature`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=7)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`models[a]` gives the dict of features of region `a`, and `models[a][feature]` whether region `a` has the feature `feature`: `True` or `False`. Two regions agree on a feature when both have it, and when neither has it. Which comparison is `True` when region `a` and region `b` give the same value?",
            "Check by hand with `agree(C.MODELS, \"EU\", \"US\")`: both have `True` for `\"existing laws apply\"`, and for each of the other five features, one has `True` and the other `False`. So the check expects `[\"existing laws apply\"]`.",
            "`        if models[___][___] == models[___][___]:`",
        ],
        why="`models[a][feature] == models[b][feature]` is `True` when the two regions have the same value for the feature, `True` or `False`. In the cases that the check shows first, no feature is `False` for both regions, so a condition with `and`, which asks whether both have the feature, only shows up as wrong in the other cases, such as the US and China, which agree that neither has one broad AI law.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_must_file():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Must the service be filed?

        `must_file(service)` gives `True` when a generative AI service needs an algorithm filing in China, by a rule that the course simplifies from the interim measures of 2023: the service is offered to the public in China, and it can sway public opinion or mobilize people, or both. `service` is a dict like the ones in `C.SERVICES`, with the keys `"public"`, `"opinion"` and `"mobilizing"`, each `True` or `False`. Replace the `...` with a condition that is `True` when `service` is public and can sway opinion or mobilize people.

        The check calls `must_file(C.SERVICES["chat assistant"])`, which should give `True`. Then `must_file(C.SERVICES["news app abroad"])`, which should give `False`. Then more cases, with the video feed and a chat app abroad among them.
        """),
        L.task("Make `must_file` give `True` for a public service that can sway opinion or mobilize people."),
    ])
    return


@app.cell(hide_code=True)
def exercise_must_file():
    box_must_file = L.code_box("must_file", lines=3)
    box_must_file
    return (box_must_file,)


@app.cell(hide_code=True)
def check_must_file(box_must_file):
    result_must_file = L.check("must_file", box_must_file.value)
    result_must_file
    return (result_must_file,)


@app.cell(hide_code=True)
def hints_must_file():
    L.hints(
        "must_file",
        [
            "`service[\"public\"]` is `True` when the service is offered to the public in China, `service[\"opinion\"]` when it can sway public opinion, and `service[\"mobilizing\"]` when it can mobilize people. The first must hold, and at least one of the other two. Python joins with `and` before `or`: how do you make Python work out the `or` first?",
            "Check by hand with `must_file(C.SERVICES[\"news app abroad\"])`: it can sway opinion, but it is not offered to the public in China, so the rules do not cover it. So the check expects `False`.",
            "`    return service[___] and (service[___] or service[___])`",
        ],
        why="`service[\"public\"] and (service[\"opinion\"] or service[\"mobilizing\"])` asks for a public service, and then for one of the two capacities. In the cases that the check shows first, the service is public with both capacities, or abroad and unable to mobilize, so the same condition without brackets only shows up as wrong in the other cases, such as the chat app abroad: Python works out `service[\"public\"] and service[\"opinion\"]` first, and then `or service[\"mobilizing\"]` makes the outcome `True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long until a rule applies?

        `months(start, end)` gives the number of months from one date to a later one, such as from when a rule is issued to when it applies. `start` and `end` are dates like the ones in `C.RULES`, each a dict with a `"year"` and a `"month"`, from 1 to 12. The start code works out `years`, the difference of the two years. Replace the `...` with the number of months from `start` to `end`, using `years`.

        The check calls `months({"year": 2023, "month": 7}, {"year": 2023, "month": 8})`, which should give `1`. Then `months({"year": 2025, "month": 3}, {"year": 2025, "month": 9})`, which should give `6`. Then more cases, with the bans of the AI Act and dates years apart among them.
        """),
        L.task("Make `months` give the number of months from `start` to `end`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_months():
    box_months = L.code_box("months", lines=4)
    box_months
    return (box_months,)


@app.cell(hide_code=True)
def check_months(box_months):
    result_months = L.check("months", box_months.value)
    result_months
    return (result_months,)


@app.cell(hide_code=True)
def hints_months():
    L.hints(
        "months",
        [
            "`years` is the number of years between the two dates, and a year has 12 months. `end[\"month\"]` and `start[\"month\"]` are the months within their years, from 1 to 12, and their difference can be below zero. How many months come from `years`, and how many from the two months?",
            "Check by hand with `months({\"year\": 2025, \"month\": 3}, {\"year\": 2025, \"month\": 9})`: both dates fall in 2025, so `years` is `0`, and from March to September is 6 months. So the check expects `6`.",
            "`    return 12 * ___ + end[___] - start[___]`",
        ],
        why="`12 * years + end[\"month\"] - start[\"month\"]` counts 12 months for each year, and adds the difference of the months, which can be below zero. In the cases that the check shows first, both dates fall in the same year, so `end[\"month\"] - start[\"month\"]` alone only shows up as wrong in the other cases, such as the bans of the AI Act: from July 2024 to February 2025 is 12 + 2 - 7, which is 7 months, not 2 - 7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. One law, or a rule for each technology?

    The EU and China both have binding rules for generative AI, and both ask for labels on AI content. Yet they build their rules in different ways.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="What is the main difference in how they build them?",
        options={
            "cover": "China's rules cover only companies from China",
            "right": "The EU has one broad law that sorts all AI by risk; China makes a targeted rule for each technology",
            "labels": "Only the EU's rules ask for labels on AI content",
            "speed": "The EU's rules apply at once on publication, while China's rules wait four years before they apply, so that companies can adapt",
        },
        correct="right",
        why={
            "right": "Right: the AI Act covers AI systems in every sector in one law, sorted by risk, while China adds a rule each time a technology raises new questions: recommendation, deep synthesis, generative AI, AI that acts like a person. What does a targeted rule make easier, and what harder?",
            "cover": "China's rules for generative AI cover services offered to the public in China, wherever the provider comes from. How are the rules of the two built?",
            "labels": "Both ask for labels: China from 1 September 2025, the EU from 2 August 2026. How are the rules of the two built?",
            "speed": "It is the other way round: China's rules applied within months, and the AI Act applies in steps over four years. How are the rules of the two built?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), you saw how the EU enforces its one broad law; here, you saw two other ways to regulate AI: the US, with laws it already had, orders of the president and laws of the states, and China, with a targeted rule for each technology. Your `agree` found that the EU and China agree on four of the six features of the table, the US and China on three, and the EU and the US on only one. Your `must_file` filed three of the seven services. By your `months`, each of China's rules applied within half a year of being issued, where the last step of the AI Act comes 49 months after it was published. In *AI law in the United States*, you look closer at how US policy changes with each president, and at the laws of the states.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_agree, result_months, result_must_file):
    L.wrap_up(result_agree, result_must_file, result_months, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
