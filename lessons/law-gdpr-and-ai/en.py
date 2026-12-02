# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-gdpr-and-ai. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-gdpr-and-ai", "en")
    C = L.checks   # anonymous, three_steps and standing, the models, the plans, the fines, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en) and [The GDPR for AI](/course/open/rai-gdpr?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="A start-up with a turnover of 2 million euros puts a system on the market that Article 5 of the AI Act forbids. What is the highest fine it risks?",
        options={
            "fixed": "35 million euros, as for every company",
            "right": "140,000 euros: 7% of its turnover, the lower of the two",
            "none": "Nothing: the AI Act exempts start-ups",
            "warning": "Only a warning the first time, since the AI Act gives a start-up a year to take a forbidden system off the market",
        },
        correct="right",
        why={
            "right": "Right: by Article 99(6), a start-up, as an SME, gets the lower of 35 million euros and 7% of its turnover, and 7% of 2 million is 140,000. Which law could fine the same start-up when it misuses personal data?",
            "fixed": "35 million euros is the cap for a large company with a small turnover; for an SME, Article 99(6) takes the lower of the two. What is 7% of 2 million? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "none": "The AI Act holds for start-ups too; Article 99(6) only lowers their cap. What is the lower of 35 million euros and 7% of 2 million? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
            "warning": "The AI Act gives a forbidden system no year of grace; a start-up gets a lower cap, not a pass. What does Article 99(6) say? See [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def quick_check_public():
    quick_public = L.choice(
        "quick-public",
        question="A company trains a chatbot on posts that people wrote on a public forum, under their own names. What does the GDPR ask of it?",
        options={
            "right": "A lawful basis: being public is not one",
            "free": "Nothing: public posts are free to use",
            "consent": "The consent of every person who posted",
            "old": "Nothing for posts older than a year, since the GDPR stops protecting what someone published long ago",
        },
        correct="right",
        why={
            "right": "Right: posts under a name are personal data, and processing them needs one of the six lawful bases; that the posts were public counts in the balance of legitimate interests, not as a basis. How does that balance work?",
            "free": "Public is not a lawful basis: posts under a name are personal data, public or not. What does Article 6(1) ask? See [The GDPR for AI](/course/open/rai-gdpr?lang=en).",
            "consent": "Consent is one of six lawful bases, and the EDPB writes that the bases have no order of rank. Which other basis could fit? See [The GDPR for AI](/course/open/rai-gdpr?lang=en).",
            "old": "The GDPR has no such limit: personal data stay personal data, however old. What does Article 6(1) ask? See [The GDPR for AI](/course/open/rai-gdpr?lang=en).",
        },
    )
    quick_public
    return (quick_public,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The GDPR for AI](/course/open/rai-gdpr?lang=en), you met personal data, the six lawful bases and Opinion 28/2024 of the EDPB. In [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), you saw who checks the AI Act. The GDPR has applied since 25 May 2018, so regulators have used it on AI for years, and they had to answer questions that the law does not answer in so many words. Does a trained model hold personal data? On which basis may a company train a model on posts from the internet? And what can you do when a chatbot gets a fact about you wrong? In this lesson, you write functions for the EDPB's test of anonymity, for the test of a legitimate interest, and for the fines that still stand.

    **An everyday example.** A blurred photo of a street may still show who walked there, or it may not: it depends on how much is left to recognize. A model trained on texts about people raises the same question. What counts is not whether the texts went in, but how easily the people come back out.
    """)
    return


@app.cell(hide_code=True)
def predict_hamburg():
    guess_hamburg = L.guess(
        "hamburg",
        question="A language model was trained on texts from the internet, with the names and addresses of people in them. Does the trained model itself hold personal data, under the GDPR? Answer before you read on.",
        options={
            "always": "Yes, always: the data went in, so they are in it",
            "never": "No, never: a model stores only numbers",
            "right": "Regulators disagree; for the EDPB, it depends on the model",
            "act": "Only when the AI Act calls the model high-risk, since the GDPR leaves all AI models to the AI Act",
        },
        reveal="**Regulators disagree.** In July 2024, the Hamburg data protection authority wrote that a language model stores no personal data, so that keeping one is not processing them. In December 2024, the EDPB wrote that a model trained on personal data counts as anonymous only when the chance of getting those data out of it, by extraction or by questions, is insignificant, and that the authorities judge that case by case. In Exercise 1, you write the EDPB's test.",
    )
    guess_hamburg
    return (guess_hamburg,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Does a model hold personal data?** Training a model on texts with personal data in them is processing, as you read in [The GDPR for AI](/course/open/rai-gdpr?lang=en). Whether the trained model itself holds personal data, regulators answered differently. In July 2024, the Hamburg data protection authority published a discussion paper that says: "The mere storage of an LLM does not constitute processing within the meaning of article 4 (2) GDPR." The reason it gives is "no personal data is stored in LLMs": a model holds tokens and numbers, not texts about people. By that view, rights such as access and erasure apply to what goes into an AI system and what comes out, but not to the model, and the training itself must still follow the GDPR. The paper calls itself a start: "This paper aims to stimulate further debate."

        On 17 December 2024, the EDPB took another view in Opinion 28/2024. For an AI model to count as anonymous, both "the likelihood of direct (including probabilistic) extraction of personal data" and "the likelihood of obtaining, intentionally or not, such personal data from queries" must be insignificant, taking into account all the means reasonably likely to be used. So a model trained on personal data can be anonymous, but only when neither extraction nor questions bring the data back, and the authorities judge that "on a case-by-case basis". A model that is not anonymous holds personal data, and the GDPR applies to it. In the course, a model is a dictionary with the keys `"name"`, `"personal"`, `"extractable"` and `"leaks"`, and `C.MODELS` holds eight of them, made up by the course. In Exercise 1, `anonymous(model)` follows the EDPB.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A lawful basis for training.** Training on personal data needs one of the six lawful bases. Consent from everyone whose name appears on the internet is hard to get, so AI companies often rely on legitimate interests. The EDPB describes the test in three steps: "(1) identifying the legitimate interest pursued by the controller or a third party", then the necessity of the processing for that interest, and then "assessing that the legitimate interest(s) is (are) not overridden by the interests" or the fundamental rights and freedoms of the people in the data. Its examples of an interest that may be legitimate are "developing the service of a conversational agent to assist users" and "improving threat detection in an information system". In the third step, the balance, the EDPB weighs among other things what people can reasonably expect, "whether or not the personal data was publicly available", and measures that limit the impact on them: "the controller may consider introducing mitigating measures", such as an opt-out from the start. In the course, a plan is a dictionary with the keys `"name"`, `"interest"`, `"necessary"`, `"expected"` and `"measures"`, and `C.PLANS` holds eight of them. The course simplifies the balance: it fails only when people cannot expect the use and no measures are taken. In Exercise 2, `three_steps(plan)` runs the test.
        """),
        mo.md(r"""
        **Regulators acted.** Each EU country has a data protection authority that enforces the GDPR, and the authorities work together in the EDPB. For the heaviest breaches, a fine goes up to 20 million euros or 4% of the total worldwide annual turnover, whichever is higher. Some decisions about AI, as the EDPB reported them: in February 2022, the Italian authority, the Garante, fined Clearview AI, a company that collects photos of faces from the internet for face recognition, 20 million euros, and banned it from collecting images of people in Italy. In May 2024, the Dutch authority, the Autoriteit Persoonsgegevens, fined Clearview AI 30.5 million euros, with four orders subject to a penalty. In April 2025, the Garante fined Luka Inc., the company behind the chatbot Replika, 5 million euros, among other things for processing without a legal basis and without checking ages. The Garante's fine of 15 million euros for OpenAI, of December 2024, you met in [The GDPR for AI](/course/open/rai-gdpr?lang=en): in 2026, the Court of Rome upheld the appeal against it. A fine is a decision of an authority, and a court can overturn it. In the course, `C.FINES` holds these four fines, in millions of euros, and in Exercise 3, `standing(fines, company)` adds up the fines of a company that still stand.
        """),
        mo.md(r"""
        **Wrong answers.** The GDPR asks that personal data be accurate, in Article 5(1)(d), and gives people the right to have inaccurate personal data about them corrected, in Article 16. On 29 April 2024, the privacy organization noyb filed a complaint against OpenAI with the Austrian data protection authority, for a public figure whose date of birth ChatGPT got wrong. In noyb's words: "ChatGPT repeatedly provided incorrect information instead of telling users that it doesn't have the necessary data." OpenAI refused to correct the date, saying that this was not possible, and wrote that "factual accuracy in large language models remains an area of active research". In Exercise 4, you take the side of the person in the data.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **legitimate interest** | li-JIT-i-mit IN-trist | a lawful basis in the GDPR; processing is allowed when it is needed for a real interest of the organization and the rights of the people concerned do not outweigh that interest. AI companies often rely on it to train on data from the web | `plan["interest"]` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 2 December 2026. An opinion of the EDPB is not a court ruling, and the Hamburg paper is a discussion paper: courts have the last word, and the views may still change. The test of three steps is simplified in the course: the EDPB weighs more factors in the balance, case by case."),
        L.watch_out("A fine in the news is not always the end: a company can appeal, and a court can overturn the fine. The Court of Rome upheld the appeal against the fine for OpenAI, in a judgment that the course has not read, so it cannot say whether the judgment is final. The course read no court ruling on the other three fines, which does not mean that none exists."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To judge a model and a plan under the GDPR, as the course simplifies it:

    1. Was the model trained on personal data? If not, it holds none.
    2. Can personal data be extracted from the model, or do its answers give personal data? If either holds, the model is not anonymous for the EDPB, and the GDPR applies to it.
    3. Is there a legitimate interest, and is the processing necessary for it? If not, the plan fails at step 1 or step 2.
    4. Can people expect the use, or are measures taken, such as an opt-out? If neither, the plan fails at the balance.
    5. Before you count a fine, check whether a court overturned it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.MODELS` holds eight language models, made up by the course: `"name"` holds the name, `"personal"` is `True` when personal data were in the training, `"extractable"` when personal data can be extracted from the model, and `"leaks"` when its answers give personal data. `C.FINES` holds the four fines: `"authority"`, `"company"`, `"year"`, `"amount"` in millions of euros, and `"overturned"`, which is `True` when a court overturned the fine. Run the cell.
    """)
    return


@app.cell
def example_gdpr():
    _model = C.MODELS[3]
    print(_model)
    print(_model["extractable"], not _model["extractable"])
    print(True and False, not True and not False)
    _total = 0
    for _fine in C.FINES:
        _total = _total + _fine["amount"]
    print(_total)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.MODELS[3]` is the letter writer: trained on personal data, from which personal data can be extracted, while its answers give none. `not` turns `True` into `False` and back, so the second line prints `True False`. `and` gives `True` only when both sides are `True`, and Python applies `not` before `and`: `not True and not False` is `False and True`, which is `False`. The loop adds up the amounts of all four fines: `70.5`, or 70.5 million euros, the overturned fine of OpenAI included. The letter writer is not anonymous for the EDPB, since personal data can be extracted from it. In Exercise 1, you write `anonymous`, in Exercise 2, `three_steps`, and in Exercise 3, `standing`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_anonymous():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Anonymous or not?

        `anonymous(model)` gives `True` when the model `model` counts as anonymous by the two conditions of the EDPB, and `False` when it does not. `model` is a dictionary like the ones in `C.MODELS`: `model["personal"]` is `True` when personal data were in its training, `model["extractable"]` when personal data can be extracted from the model, and `model["leaks"]` when its answers give personal data. The first `if` already gives `True` for a model trained without personal data. Replace the `...` with an expression that gives `True` only when personal data come out neither of the model nor of its answers.

        The check calls `anonymous(C.MODELS[1])`, which should give `False`. Then `anonymous(C.MODELS[2])`, which should give `True`, and `anonymous(C.MODELS[0])`, which should give `True`. Then more cases, with all eight models of `C.MODELS` among them.
        """),
        L.task("Make `anonymous` give `True` only when personal data come out neither of the model nor of its answers."),
    ])
    return


@app.cell(hide_code=True)
def exercise_anonymous():
    box_anonymous = L.code_box("anonymous", lines=5)
    box_anonymous
    return (box_anonymous,)


@app.cell(hide_code=True)
def check_anonymous(box_anonymous):
    result_anonymous = L.check("anonymous", box_anonymous.value)
    result_anonymous
    return (result_anonymous,)


@app.cell(hide_code=True)
def hints_anonymous():
    L.hints(
        "anonymous",
        [
            "`model[\"extractable\"]` and `model[\"leaks\"]` are `True` or `False`, and `not` turns one into the other. Both conditions of the EDPB must hold: which word joins two parts that must both be true?",
            "Check by hand with `anonymous(C.MODELS[4])`, the help desk bot: personal data cannot be extracted from it, but its answers give personal data. The second condition fails. So the check expects `False`.",
            "`    return not model[___] ___ not model[___]`",
        ],
        why="`not model[\"extractable\"] and not model[\"leaks\"]` asks both conditions of the EDPB: nothing to extract, and nothing in the answers. In the cases that the check shows first, personal data come out of a model in both ways or in neither, so asking only one of the two only shows up as wrong in the other cases, such as the help desk bot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_three_steps():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Three steps

        `three_steps(plan)` gives where the plan `plan` fails the test of a legitimate interest: `"interest"` at step 1, `"necessity"` at step 2, `"balance"` at step 3, or `"passes"` when it passes all three. `plan` is a dictionary like the ones in `C.PLANS`: `plan["interest"]` is `True` when there is a legitimate interest, `plan["necessary"]` when the processing is necessary for it, `plan["expected"]` when people can reasonably expect the use, and `plan["measures"]` when measures are taken that limit the impact, such as an opt-out. The first two `if`s already handle steps 1 and 2. Replace the `...` with the course's rule for the balance: it fails when people cannot expect the use and no measures are taken.

        The check calls `three_steps(C.PLANS[0])`, which should give `"passes"`. Then `three_steps(C.PLANS[5])`, which should give `"balance"`, and `three_steps(C.PLANS[3])`, which should give `"interest"`. Then more cases, with all eight plans of `C.PLANS` among them.
        """),
        L.task("Give the condition for a failed balance: people cannot expect the use, and no measures are taken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_three_steps():
    box_three_steps = L.code_box("three_steps", lines=9)
    box_three_steps
    return (box_three_steps,)


@app.cell(hide_code=True)
def check_three_steps(box_three_steps):
    result_three_steps = L.check("three_steps", box_three_steps.value)
    result_three_steps
    return (result_three_steps,)


@app.cell(hide_code=True)
def hints_three_steps():
    L.hints(
        "three_steps",
        [
            "`plan[\"expected\"]` and `plan[\"measures\"]` are `True` or `False`, and `not` turns one into the other. The balance fails only when both are missing: which word joins the two parts?",
            "Check by hand with `three_steps(C.PLANS[4])`, the chatbot on public posts: there is an interest, the processing is necessary, and people do not expect the use, but measures are taken. The balance holds. So the check expects `\"passes\"`.",
            "`    if not plan[___] ___ not plan[___]:`",
        ],
        why="`not plan[\"expected\"] and not plan[\"measures\"]` lets the balance fail only when both are missing, as the course's simplification has it. In the cases that the check shows first, no plan has measures without people expecting the use, so leaving out the measures only shows up as wrong in the other cases, such as the chatbot on public posts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_standing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Fines that stand

        `standing(fines, company)` adds up the fines of the company `company` that no court overturned, in millions of euros. `fines` is a list like `C.FINES`, with a dictionary for each fine: `fine["company"]` holds the company, `fine["amount"]` the amount, and `fine["overturned"]` is `True` when a court overturned the fine. `total` starts at `0`. Replace the `...` with the condition for a fine that counts: a fine of `company` that no court overturned.

        The check calls `standing(C.FINES, "Clearview AI")`, which should give `50.5`. Then `standing(C.FINES, "Luka")`, which should give `5`, and `standing(C.FINES, "Tiny Models")`, which should give `0`. Then more cases, with OpenAI and the three made-up fines of `C.MORE_FINES` among them.
        """),
        L.task("Give the condition for a fine that counts: a fine of `company` that no court overturned."),
    ])
    return


@app.cell(hide_code=True)
def exercise_standing():
    box_standing = L.code_box("standing", lines=7)
    box_standing
    return (box_standing,)


@app.cell(hide_code=True)
def check_standing(box_standing):
    result_standing = L.check("standing", box_standing.value)
    result_standing
    return (result_standing,)


@app.cell(hide_code=True)
def hints_standing():
    L.hints(
        "standing",
        [
            "`fine[\"company\"]` holds the company of a fine, and `==` asks whether it equals `company`. `fine[\"overturned\"]` is `True` or `False`, and `not` turns one into the other: which word joins the two parts?",
            "Check by hand with `standing(C.FINES, \"OpenAI\")`: the Garante fined OpenAI 15 million euros in 2024, and a court overturned the fine. Nothing stands. So the check expects `0`.",
            "`        if fine[___] == ___ and not fine[___]:`",
        ],
        why="`fine[\"company\"] == company and not fine[\"overturned\"]` counts a fine only when it belongs to the company and still stands. In the cases that the check shows first, no court overturned a fine, so leaving out `not fine[\"overturned\"]` only shows up as wrong in the other cases, such as OpenAI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A wrong date of birth

    The rights of the GDPR hold for what comes out of a chatbot too, as long as it is about a person who can be identified.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A chatbot gives a wrong date of birth for you every time someone asks, and the company says it cannot correct the model. Which right of the GDPR lets you ask for a correction?",
        options={
            "explain": "The right to explanation of Article 86 of the AI Act",
            "right": "The right to rectification, in Article 16 of the GDPR",
            "nothing": "None: a model holds no personal data",
            "erase": "Only the right to erasure, since the GDPR lets a person have wrong data deleted but never corrected",
        },
        correct="right",
        why={
            "right": "Right: by Article 16, a person can have inaccurate personal data about them corrected, and Article 5(1)(d) asks that personal data be accurate. On these grounds, noyb filed its complaint against OpenAI in April 2024. Which authority would you complain to in your own country?",
            "explain": "Article 86 of the AI Act is about decisions taken with a high-risk system, and it gives explanations, not corrections. Which right of the GDPR is about inaccurate data?",
            "nothing": "For the EDPB, a model trained on personal data is not anonymous when its answers give personal data, and a date of birth in an answer is personal data. Which right of the GDPR is about inaccurate data?",
            "erase": "Next to the right to erasure, the GDPR has a separate right to have inaccurate data corrected. Which article holds it?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The GDPR for AI](/course/open/rai-gdpr?lang=en), you met the six lawful bases, and in [Who enforces the AI Act: fines, complaints and explanations](/course/open/law-ai-act-enforcement?lang=en), who checks the AI Act; here you saw how the GDPR applies to AI models, and how regulators have used it. By your `anonymous`, four of the eight models of `C.MODELS` count as anonymous: the weather report model, the filtered translator, the code helper and the recipe model. By your `three_steps`, four of the eight plans pass, one fails at the interest, one at the necessity, and two at the balance. By your `standing`, 50.5 million euros of Clearview AI's fines stand, nothing of OpenAI's, and 5 million of Luka's: 55.5 million of the 70.5 million euros in `C.FINES`. In *Who pays when the chatbot is wrong? Liability in practice*, you see who pays when an AI system causes harm.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_anonymous, result_standing, result_three_steps):
    L.wrap_up(result_anonymous, result_three_steps, result_standing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
