# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-liability. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-liability", "en")
    C = L.checks   # covered, in_time and presumed, the claims, the timelines, the evidence, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_anonymous():
    quick_anonymous = L.choice(
        "quick-anonymous",
        question="A language model was trained on personal data. Nothing can be extracted from the model itself, but its answers sometimes give personal data. Does it count as anonymous for the EDPB?",
        options={
            "right": "No: both chances must be insignificant",
            "yes": "Yes: nothing can be extracted",
            "numbers": "Yes: a model holds only numbers",
            "policy": "Only when the company says so in its privacy policy, since the EDPB leaves that call to the company itself",
        },
        correct="right",
        why={
            "right": "Right: by Opinion 28/2024, both the likelihood of extracting personal data from the model and the likelihood of getting them from queries must be insignificant. Who pays when such answers harm someone?",
            "yes": "Extraction is only the first condition of the EDPB; what comes out of the answers counts too. What does the second condition ask? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "numbers": "That is the view of the Hamburg discussion paper, not of the EDPB, for which a model trained on personal data can still hold them. What does the EDPB ask? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "policy": "The EDPB writes that the authorities judge anonymity case by case, not the company. What are the two conditions? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
        },
    )
    quick_anonymous
    return (quick_anonymous,)


@app.cell(hide_code=True)
def quick_check_overturned():
    quick_overturned = L.choice(
        "quick-overturned",
        question="In December 2024, the Italian Garante fined OpenAI 15 million euros. What had happened to that fine by 2026?",
        options={
            "paid": "OpenAI paid it in full",
            "right": "A court upheld OpenAI's appeal against it",
            "warning": "The Garante turned it into a warning",
            "office": "It went to the AI Office, which now handles every fine for a maker of general-purpose AI models",
        },
        correct="right",
        why={
            "right": "Right: in 2026, the Court of Rome upheld the appeal against the Garante's decision. A fine is a decision of an authority, and a court can overturn it. Can a court also make a company pay a person for what its chatbot said?",
            "paid": "In 2026, the Court of Rome upheld OpenAI's appeal against the fine. What can a court do with the decision of an authority? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "warning": "The fine stood as a decision of the Garante until OpenAI appealed, and in 2026, the Court of Rome upheld that appeal. What did the court decide? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
            "office": "The AI Office enforces the AI Act, not the GDPR, and the fine stayed a decision of the Garante until a court overturned it. Which court? See [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en).",
        },
    )
    quick_overturned
    return (quick_overturned,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en), you saw how regulators fine companies for what they do with personal data. A fine is paid to the state, though, not to the people who were harmed. When a chatbot gives a customer a wrong answer, or a lawyer files court decisions that a chatbot made up, the question is a different one: who pays for the harm? Courts have started to answer it, case by case, and in the EU, a new law on defective products applies to products placed on the market after 9 December 2026, a week after the date of this lesson. In this lesson, you write functions that check a claim under that law: whether its damage counts, whether it comes in time, and whether a court presumes the defect.

    **An everyday example.** When a shop assistant tells you a wrong price, you take it up with the shop, not with the assistant. When a new toaster catches fire, you can turn to the maker without proving that anyone was careless. The same two questions come back with AI: who answers for what a system says, and who pays when a product is defective?
    """)
    return


@app.cell(hide_code=True)
def predict_moffatt():
    guess_moffatt = L.guess(
        "moffatt",
        question="An airline's chatbot told a customer that a bereavement fare could be asked for after the flight, within 90 days. The airline's own page said that it could not. Before a tribunal, the airline argued that the chatbot was a separate legal entity, responsible for its own actions. What did the tribunal decide? Answer before you read on.",
        options={
            "nobody": "Nobody pays: a chatbot cannot be sued",
            "right": "The airline pays: the chatbot is part of its website",
            "maker": "The company that built the chatbot pays",
            "page": "The customer gets nothing, since the airline's own page gave the right rule and a customer must read it",
        },
        reveal="**The airline pays.** In Moffatt v. Air Canada, of 14 February 2024, the Civil Resolution Tribunal of British Columbia called the airline's argument \"a remarkable submission\", and wrote: \"While a chatbot has an interactive component, it is still just a part of Air Canada's website.\" Air Canada had to pay 650.88 dollars in damages, and with interest and fees 812.02 dollars in all. In Exercise 1, you see why the new EU directive would not have covered this loss.",
    )
    guess_moffatt
    return (guess_moffatt,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Liability.** Liability is the legal duty to pay for damage that you caused or are responsible for. Often it needs fault: someone was careless, and the injured person has to prove it. Some rules need no fault: a maker pays for a defective product even when nobody was careless. For AI, the question is who pays when a system harms someone: the firm that uses it, the person who relies on it, or the maker. Three court cases give three answers.

        **The firm answers for its chatbot.** A customer asked the chatbot on Air Canada's website about bereavement fares. The chatbot answered that the fare could be asked for afterward: "kindly do so within 90 days of the date your ticket was issued". The airline's own page said the opposite: "the bereavement policy does not apply to requests for bereavement consideration after travel has been completed". When the customer asked for the money, the airline refused, and argued before the Civil Resolution Tribunal of British Columbia that the chatbot was responsible for its own actions. The tribunal disagreed: "It should be obvious to Air Canada that it is responsible for all the information on its website." The airline owed its customer reasonable care that the chatbot was accurate, and had not taken it, which the law calls negligent misrepresentation. On 14 February 2024, it was ordered to pay 812.02 dollars, damages, interest and fees included.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The user answers for checking.** In 2023, two lawyers in New York filed a document in a lawsuit against the airline Avianca that cited six court decisions. The decisions were "generated by ChatGPT and do not exist". When the court asked about them, the lawyers kept standing by them, and on 22 June 2023, Judge P. Kevin Castel of the federal court for the Southern District of New York found that they had acted in bad faith. The two lawyers and their firm had to pay a penalty of 5,000 dollars together, and write to their client and to each judge whose name was on a fake decision. The court did not blame the tool: "there is nothing inherently improper about using a reliable artificial intelligence tool for assistance". But "existing rules impose a gatekeeping role on attorneys to ensure the accuracy of their filings": whoever signs a filing answers for what is in it.
        """),
        mo.md(r"""
        **The maker, and a claim of defamation.** A journalist pasted parts of a lawsuit into ChatGPT and asked for a summary. ChatGPT answered that a man named Mark Walters was accused of embezzling money from the Second Amendment Foundation, a case to which Walters "is not, and never was, a party". The journalist found out within about an hour and a half that the answer was wrong, and published nothing. Walters sued OpenAI for defamation, and in May 2025, a court in Gwinnett County, Georgia, gave judgment for OpenAI, for three independent reasons. A reasonable reader in the journalist's place could not take the answer as fact, and the warnings of ChatGPT weighed in. Walters showed no negligence of OpenAI, nor the actual malice that a public figure must show, since "The mere knowledge that a mistake was possible falls far short of the requisite" proof. And Walters suffered no damages. The legal scholar Eugene Volokh wrote that the decision "is tied closely to its facts": another case could end otherwise.
        """),
        mo.md(r"""
        **A new law for defective products.** In the EU, the new Product Liability Directive, Directive (EU) 2024/2853, came into force on 8 December 2024 and replaces a directive of 1985. It applies to products placed on the market after 9 December 2026. A maker pays for damage caused by a defective product without proof of fault, and the new directive counts software as a product, so a chatbot or another AI system sold as software falls under it. A product is defective "if it does not provide the safety that a person is entitled to expect or that is required under Union or national law". As the European Parliament summarizes it, the damage that counts is death or personal injury, damage to psychological health that is medically recognized included, damage to property, and "destruction or corruption of data that are not used for professional purposes". A loss of money alone is not on that list, and free and open-source software developed or supplied outside a commercial activity is left out. In the course, `C.COVERED` holds the four kinds of damage, `C.CLAIMS` holds eight claims with the keys `"name"`, `"damage"` and `"free_open"`, and in Exercise 1, `covered(claim, kinds)` checks a claim.

        A claim must come within "10 years from the placing of a product on the market", or "25 years in cases where the symptoms of a personal injury are, according to medical evidence, slow to emerge". `C.TIMELINES` holds eight claims with the keys `"name"`, `"placed"`, `"claimed"` and `"slow"`, in whole years, and in Exercise 2, `in_time(claim)` checks the deadline.

        The injured person has to prove the defect, the damage and the link between them, and with a complex AI system, the defect can be hard to prove. So the court presumes the defect in some cases: when the product breaks mandatory safety requirements, and when it shows an obvious malfunction during reasonably foreseeable use. When proving the defect is excessively difficult, a court may settle for proof that a defect is likely, and the course counts that as a presumed defect too. A court can also order the maker to disclose evidence. `C.EVIDENCE` holds eight claims with the keys `"name"`, `"unsafe"`, `"obvious"`, `"hard"` and `"likely"`, and in Exercise 3, `presumed(claim)` gives whether the court presumes the defect.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **liability** | ly-uh-BIL-i-tee | the legal duty to pay for damage you caused or are responsible for; for AI the question is who pays when an AI system harms someone, such as the maker, the deployer or the user | `covered(claim, kinds)` |
        | **Product Liability Directive** | PROD-ukt ly-uh-BIL-i-tee di-REK-tiv | the EU directive (2024/2853) under which producers must pay for damage caused by defective products, without proof of fault; the new version counts software as a product too | `C.COVERED` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026. The three cases come from Canada and the United States, and each was decided on its own facts: a court in the EU could decide otherwise. For the directive, the course read the summaries of the European Parliament, not the text of the directive itself, and simplifies it: the directive has more rules than the three exercises show."),
        L.watch_out("The directive is about defective products and damage to people, their property and their private data. A wrong answer that costs someone money alone, as in Moffatt, falls outside it, and other rules decide then, such as the rules on contracts and on careless statements, which differ from country to country."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see who pays when AI is wrong, as the course simplifies it:

    1. Whose mistake is it: the firm's own system, a person who relied on a tool, or the maker of the tool?
    2. A firm answers for what its chatbot tells customers, as for the rest of its website.
    3. A person who signs or publishes something answers for checking it, whatever tool wrote it.
    4. Under the new directive: does the damage count, and is the software not free and open source outside a commercial activity?
    5. Does the claim come within 10 years after the product was placed on the market, or within 25 for a slow injury?
    6. Does the court presume the defect, or must the injured person prove it?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CLAIMS` holds eight claims for damage by a product placed on the market after 9 December 2026, made up by the course: `"name"` holds the product, `"damage"` the kind of damage, and `"free_open"` is `True` for free and open-source software supplied outside a commercial activity. `C.COVERED` holds the four kinds of damage that the directive covers. Run the cell.
    """)
    return


@app.cell
def example_liability():
    _claim = C.CLAIMS[1]
    print(_claim)
    print(_claim["damage"] in C.COVERED, not _claim["free_open"])
    print(2042 - 2028, 2042 - 2028 <= 10)
    print(True or False and False, (True or False) and False)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.CLAIMS[1]` is the support chatbot, whose wrong answer cost money alone, as in Moffatt. `in` asks whether a value is in a list: `"money"` is not in `C.COVERED`, so the second line starts with `False`, and `not` turns the `False` of `"free_open"` into `True`. The third line takes 2028 from 2042, which gives `14` years, and `<=` asks whether that is at most 10: `False`. On the last line, Python applies `and` before `or`: `True or False and False` is `True or False`, which is `True`, while the brackets in `(True or False) and False` make `or` go first, which gives `False`. In Exercise 1, you write `covered`, in Exercise 2, `in_time`, and in Exercise 3, `presumed`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Does the directive cover it?

        `covered(claim, kinds)` gives `True` when the claim `claim` falls under the new Product Liability Directive, and `False` when it does not. `claim` is a dictionary like the ones in `C.CLAIMS`: `claim["damage"]` holds the kind of damage, and `claim["free_open"]` is `True` for free and open-source software supplied outside a commercial activity. `kinds` is a list of the kinds of damage that count, such as `C.COVERED`. Replace the `...` with an expression that gives `True` only when the damage is in `kinds` and the software is not such free and open-source software.

        The check calls `covered(C.CLAIMS[0], C.COVERED)`, which should give `True`. Then `covered(C.CLAIMS[1], C.COVERED)`, which should give `False`, and `covered(C.CLAIMS[3], C.COVERED)`, which should give `True`. Then more cases, with all eight claims of `C.CLAIMS` among them, and three with `C.NOT_COVERED` as the list.
        """),
        L.task("Make `covered` give `True` only when the damage is in `kinds` and the software is not free and open source outside a commercial activity."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=3)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`claim[\"damage\"]` holds the kind of damage, and `in` asks whether it is in the list `kinds`. `claim[\"free_open\"]` is `True` or `False`, and `not` turns one into the other: which word joins two parts that must both be true?",
            "Check by hand with `covered(C.CLAIMS[5], C.COVERED)`, the hobby drone code: the damage is to property, which counts, but the code is free and open source, supplied outside a commercial activity. The directive leaves it out. So the check expects `False`.",
            "`    return claim[___] in ___ and not claim[___]`",
        ],
        why="`claim[\"damage\"] in kinds and not claim[\"free_open\"]` asks both: the damage counts, and the software is not left out. In the cases that the check shows first, no software is free and open source, so leaving out `not claim[\"free_open\"]` only shows up as wrong in the other cases, such as the hobby drone code.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_time():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. In time?

        `in_time(claim)` gives `True` when the claim `claim` comes in time under the directive, and `False` when it comes too late. `claim` is a dictionary like the ones in `C.TIMELINES`: `claim["placed"]` holds the year the product was placed on the market, `claim["claimed"]` the year of the claim, and `claim["slow"]` is `True` when the symptoms of the injury emerge slowly, according to medical evidence. The start code sets `limit` to `10` years, or to `25` for a slow injury. Replace the `...` with a comparison that gives `True` when the years between the two are at most `limit`.

        The check calls `in_time(C.TIMELINES[0])`, which should give `True`. Then `in_time(C.TIMELINES[1])`, which should give `False`, and `in_time(C.TIMELINES[4])`, which should give `False`. Then more cases, with all eight claims of `C.TIMELINES` among them.
        """),
        L.task("Give the comparison: the years between `claim[\"placed\"]` and `claim[\"claimed\"]` are at most `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_time():
    box_in_time = L.code_box("in_time", lines=6)
    box_in_time
    return (box_in_time,)


@app.cell(hide_code=True)
def check_in_time(box_in_time):
    result_in_time = L.check("in_time", box_in_time.value)
    result_in_time
    return (result_in_time,)


@app.cell(hide_code=True)
def hints_in_time():
    L.hints(
        "in_time",
        [
            "`claim[\"claimed\"]` and `claim[\"placed\"]` are years, and `-` gives the years between them. `<=` asks whether a number is at most another, such as `limit`: which year do you take from which?",
            "Check by hand with `in_time(C.TIMELINES[2])`, the insulin pump app: placed on the market in 2027, a claim in 2048, and a slow injury. That is 21 years, and the limit is 25. So the check expects `True`.",
            "`    return claim[___] - claim[___] <= ___`",
        ],
        why="`claim[\"claimed\"] - claim[\"placed\"] <= limit` compares the years between the two with the limit that the start code chose. In the cases that the check shows first, no slow injury comes after more than 10 years and at most 25, so a limit of 10 for every claim only shows up as wrong in the other cases, such as the insulin pump app.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_presumed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Presumed or not?

        `presumed(claim)` gives `True` when a court presumes the defect, in the three cases of the course, and `False` when the injured person must prove it. `claim` is a dictionary like the ones in `C.EVIDENCE`: `claim["unsafe"]` is `True` when the product breaks mandatory safety requirements, `claim["obvious"]` when it shows an obvious malfunction in normal use, `claim["hard"]` when proving the defect is excessively difficult, and `claim["likely"]` when the injured person shows that a defect is likely. Replace the `...` with an expression that gives `True` in each of the three cases: the product breaks safety rules, or it shows an obvious malfunction, or the defect is both hard to prove and likely.

        The check calls `presumed(C.EVIDENCE[0])`, which should give `True`. Then `presumed(C.EVIDENCE[4])`, which should give `False`, and `presumed(C.EVIDENCE[1])`, which should give `True`. Then more cases, with all eight claims of `C.EVIDENCE` among them.
        """),
        L.task("Give the three cases: broken safety rules, an obvious malfunction, or a defect that is both hard to prove and likely."),
    ])
    return


@app.cell(hide_code=True)
def exercise_presumed():
    box_presumed = L.code_box("presumed", lines=3)
    box_presumed
    return (box_presumed,)


@app.cell(hide_code=True)
def check_presumed(box_presumed):
    result_presumed = L.check("presumed", box_presumed.value)
    result_presumed
    return (result_presumed,)


@app.cell(hide_code=True)
def hints_presumed():
    L.hints(
        "presumed",
        [
            "`claim[\"unsafe\"]`, `claim[\"obvious\"]`, `claim[\"hard\"]` and `claim[\"likely\"]` are `True` or `False`. One case is enough, so `or` joins the cases, and the third case needs two things at once: which word joins those two? Python applies it before `or`.",
            "Check by hand with `presumed(C.EVIDENCE[2])`, the diagnosis app: no broken safety rules and no obvious malfunction, but the defect is hard to prove, and the injured person shows that it is likely. The third case holds. So the check expects `True`.",
            "`    return claim[___] or claim[___] or claim[___] ___ claim[___]`",
        ],
        why="`claim[\"unsafe\"] or claim[\"obvious\"] or claim[\"hard\"] and claim[\"likely\"]` gives `True` in each of the three cases, since Python applies `and` before `or`. In the cases that the check shows first, no defect is both hard to prove and likely, so leaving out the third case only shows up as wrong in the other cases, such as the diagnosis app.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A filing from a chatbot

    The court in Mata did not blame the tool, but the people who used it.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A lawyer files a document that cites court decisions a chatbot made up, and signs it without checking. Who answers to the court for the fake decisions?",
        options={
            "maker": "The maker of the chatbot, under the Product Liability Directive",
            "right": "The lawyer who signed it, and the firm",
            "nobody": "Nobody: a machine made the mistake",
            "client": "The client, since a court always holds the party in a lawsuit responsible for what its lawyers file, whoever wrote it",
        },
        correct="right",
        why={
            "right": "Right: in Mata v. Avianca, the court fined the two lawyers and their firm 5,000 dollars, and wrote that existing rules give lawyers a gatekeeping role over the accuracy of their filings. What would you check before you sign something that a chatbot wrote?",
            "maker": "The directive is about damage to people, property and private data from a defective product, and a penalty from a court is none of those; in Mata, the court looked at who signed. Who checks a filing?",
            "nobody": "The court in Mata did not blame the tool: someone signed the filing, and whoever signs answers for it. Who signed?",
            "client": "In Mata, the court fined the lawyers and their firm, and had them write to their client. Who signed the filing?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The GDPR meets AI: models, lawful bases and enforcement](/course/open/law-gdpr-and-ai?lang=en), you saw how regulators fine companies; here you saw who pays the people who were harmed. A firm answers for what its chatbot says, as Air Canada did in Moffatt; a lawyer answers for checking a filing, as in Mata; and a maker is not liable for every wrong answer, as Walters showed. By your `covered`, four of the eight claims of `C.CLAIMS` fall under the new directive: the robot mower, the smart thermostat, the photo backup app and the companion chatbot. By your `in_time`, five of the eight claims of `C.TIMELINES` come in time, and the e-bike software, the fitness tracker and the baby monitor come too late. By your `presumed`, the court presumes the defect for four of the eight claims of `C.EVIDENCE`. In *AI on trial: the copyright lawsuits*, you see the court cases about the works that AI models are trained on.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_in_time, result_presumed):
    L.wrap_up(result_covered, result_in_time, result_presumed, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
