# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-consumer-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-consumer-law", "en")
    C = L.checks   # personalized, unfair and backed, the six shops, the seven practices, the five claims and their tests, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en) and [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pattern():
    quick_pattern = L.choice(
        "quick-pattern",
        question="Which of these designs is a dark pattern, and not a nudge?",
        options={
            "fruit": "A canteen that puts fruit at eye level and the cake further away, where anyone can still take it",
            "label": "A label that shows how much energy a fridge uses",
            "right": "Travel insurance that is ticked in advance at checkout, so you pay unless you notice it",
            "reminder": "A reminder the day before a bill is due",
        },
        correct="right",
        why={
            "right": "Right: a box ticked in advance works against the person, by hiding a choice. Which law of the EU bans practices that work against consumers?",
            "fruit": "Fruit at eye level steers openly, and the cake stays easy to take: a nudge. Which design works against the person? See [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en).",
            "label": "An energy label gives information and leaves the choice free. Which design hides a choice? See [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en).",
            "reminder": "A reminder helps with a choice that was already made. Which design works against the person? See [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en).",
        },
    )
    quick_pattern
    return (quick_pattern,)


@app.cell(hide_code=True)
def quick_check_average():
    quick_average = L.choice(
        "quick-average",
        question="What does this program show?\n\n```python\nmonths = [44, 47, 45]\ntotal = 0\nfor users in months:\n    total = total + users\nprint(total / len(months) >= 45)\n```",
        options={
            "first": "False, since the first month is below 45",
            "right": "True, since the average, about 45.3, is at least 45",
            "total": "136, the total of the months",
            "error": "An error, since `len` only counts the letters of a text and not the items of a list",
        },
        correct="right",
        why={
            "right": "Right: 136 / 3 is about 45.3, which is at least 45. In this lesson, a test of an AI product gives right and wrong answers: how do you turn the number of right answers into a percentage?",
            "first": "The program compares the average of the three months, not each month. What is 136 / 3? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "total": "`print` shows what the comparison gives, `True` or `False`, not the total. Is 136 / 3 at least 45? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "error": "`len` counts the items of a list too: here 3. What is 136 / 3? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
        },
    )
    quick_average
    return (quick_average,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en), a design steered a choice, sometimes against the person; in [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en), new EU laws gave duties to platforms and makers. Older rules protect everyone who buys from a business: consumer law. A shop that lets AI set its prices, steer a sale or sell an AI product stays under those rules. On 25 September 2024, the US Federal Trade Commission took action against five firms over claims about AI. In this lesson, you check whether a shop gives different people different prices, whether a practice is unfair under EU law, and whether a test backs a claim about an AI product.

    **An everyday example.** A market stall that sells its apples for less at the end of the day treats every buyer the same: the price follows the hour. A stall that asks more as soon as it sees an expensive coat does something else: the price follows the buyer. An online shop with a model can do the second without anyone noticing.
    """)
    return


@app.cell(hide_code=True)
def predict_workado():
    guess_workado = L.guess(
        "workado",
        question="Workado sold an AI Content Detector and said it was accurate 98 percent of the time. Its own developers had tested it as well. In their data, what share of the AI-written texts outside academic writing did it recognize? Answer before you read on.",
        options={
            "claim": "98 percent, as Workado said",
            "near": "About 90 percent, a bit less than the claim",
            "most": "About 75 percent: most texts, but not 98",
            "right": "About 53 percent, little more than half",
        },
        reveal="**About 53 percent, little more than half.** The data of Workado's own developers showed the detector \"correctly detecting AI-generated text merely 53.2% of the time\" on text outside academic writing, while it was trained on academic texts only. Chris Mufarrige of the FTC called it \"no better than a coin toss\". In August 2025, the FTC announced an order: Workado may make no claims about what the detector can do without \"competent and reliable evidence\", and has to tell its customers.",
    )
    guess_workado
    return (guess_workado,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Old rules for new tools.** Consumer law protects people who buy from a business. It does not ask whether a shop uses AI: it asks what the shop does to the buyer. Three questions matter for AI: is a practice unfair, is a price personalized, and is a claim about AI true? The picture shows the rules this lesson uses, as of 2 December 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Unfair commercial practices.** The EU's Unfair Commercial Practices Directive of 11 May 2005 starts with a ban: "Unfair commercial practices shall be prohibited." A practice is unfair when "it is contrary to the requirements of professional diligence" and it distorts, or is likely to distort, the economic choices of the average consumer in a material way: both conditions must hold. A practice aimed at a "clearly identifiable group of consumers who are particularly vulnerable", such as children, is judged from the average member of that group. Misleading practices are unfair too: "A commercial practice shall be regarded as misleading if it contains false information", and a practice misleads as well when "it omits material information that the average consumer needs, according to the context". On top of that, "Annex I contains the list of those commercial practices which shall in all circumstances be regarded as unfair." Its points include "Falsely stating that a product will only be available for a very limited time", "Presenting rights given to consumers in law as a distinctive feature of the trader's offer." and "Falsely claiming that a product is able to cure illnesses, dysfunction or malformations." So a false countdown is unfair without any further test: it is on the list.
        """),
        mo.md(r"""
        **Personalized prices.** A personalized price is a price that a shop sets for one person, from data about that person, such as the pages the person visited. It differs from a dynamic price: "Personalized prices should not be confused with dynamic prices.", as the law firm Garrigues wrote in 2020; a dynamic price moves with demand or the time of day, for everyone at once. Since 28 May 2022, the EU's Consumer Rights Directive, as Directive (EU) 2019/2161 changed it, requires a trader to tell consumers when the price offered was personalized on the basis of automated decision-making. The rule does not forbid such prices: it asks for openness. New York went the same way: since 10 November 2025, its Algorithmic Pricing Disclosure Act asks a seller to show "THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA." next to such a price, with a penalty of 1,000 dollars per violation.
        """),
        mo.md(r"""
        **False claims about AI.** A claim about what an AI product does is a claim like any other: it has to be true, and a firm needs evidence for it. On 25 September 2024, the US Federal Trade Commission (FTC) announced Operation AI Comply, five actions against firms that used AI to deceive, and its chair, Lina M. Khan, said there was "no AI exemption from the laws on the books". DoNotPay had called its service "the world's first robot lawyer", the FTC said that the service did not live up to that, and DoNotPay agreed to pay 193,000 dollars. Rytr sold a tool that wrote reviews for its users, which the FTC said would in many cases be false. Making a product seem to use more AI, or better AI, than it does is called AI washing. On 18 March 2024, the Securities and Exchange Commission (SEC) fined two investment advisers, Delphia and Global Predictions, 400,000 dollars together for false claims about their use of AI; its chair, Gary Gensler, said: "Such AI washing hurts investors."
        """),
        mo.md(r"""
        **What comes next in the EU.** The Commission's Digital Fairness Check of 3 October 2024 found that EU consumer law "remains relevant and necessary, but only partly effective in the digital environment", and put the harm to consumers at 7.9 billion euros per year. On 11 November 2026, the Commission proposed a Digital Fairness Act: a regulation that would replace the directive of 2005, with a "General prohibition of B2C dark patterns as unfair commercial practices", and a ban on personalized prices for minors, or based on the vulnerabilities of consumers, when they lead to worse results. In the words of the proposal: "It complements the AI Act by establishing certain rules with which AI tools should comply when used by consumers." On 2 December 2026, it is a proposal: the European Parliament and the Council still have to agree on it.
        """),
        mo.md(r"""
        **Consumer law in Python.** `C.SHOPS` holds six shops made up by the course, each a list of visits for the same product: a dictionary with `"hour"`, `"profile"`, which is `"student"`, `"parent"` or `"retiree"`, and `"price"`, in euros. `C.BLACKLIST` is `["false limited time", "false cure", "rights as a feature"]`: three points of Annex I, in the course's own words. `C.PRACTICES` holds seven practices of shops with AI made up by the course, each with `"name"`, `"kind"`, `"diligent"`, which is `True` when the practice meets the requirements of professional diligence, and `"distorts"`, which is `True` when it distorts the choices of the average consumer, as the course judges them. `C.CLAIMS` holds five claims about AI products made up by the course, each with `"name"` and `"accuracy"`, the share of right answers that the maker promises, in percent. `C.TESTS` holds the results of a test of each product: for each answer `True` when it was right, and `False` when it was wrong.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **unfair commercial practice** | UN-fair kuh-MUR-shul PRAK-tis | a practice of a business toward consumers that EU law bans: one on the list of Annex I, a misleading or aggressive one, or one that is not diligent and distorts the choices of the average consumer | `unfair(practice)` |
        | **personalized pricing** | PUR-suh-nuh-lyzd PRY-sing | setting the price for one person from data about that person; in the EU the trader must say so, and a price that moves with the time of day for everyone is not personalized | `personalized(visits)` |
        | **AI washing** | AY-EYE WOSH-ing | making misleading claims about how much a product uses AI or what its AI can do, to attract customers or investors | `backed(claim, results)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026: the Digital Fairness Act is a proposal, and authorities and courts judge each practice and each claim on its own facts. Look up the current text before you rely on it."),
        L.watch_out("The course's checks are simpler than the law. Annex I has more points than `C.BLACKLIST`, whether a practice is diligent or distorts choices takes a full assessment, and a claim needs competent and reliable evidence, which is more than one test."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check a shop with AI against consumer law, as the course simplifies it:

    1. Look for the practice on the list of Annex I: if it is there, it is unfair, whatever else holds.
    2. Otherwise, check whether it misleads, and whether it is not diligent and distorts the choices of the average consumer, or of the average member of a vulnerable group it aims at.
    3. Compare the prices that different people see at the same moment: a price that differs between them is personalized, and the shop must say so.
    4. Check each claim about the AI against tests on the kind of use that the claim is about.
    5. Note the date: the Digital Fairness Act may change the rules.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell shows the visits of atlas, the first shop, the kinds of Annex I next to pressure, the first practice, and the first claim with the number of answers in its test and the first three results. Run the cell.
    """)
    return


@app.cell
def example_shop():
    print(C.SHOPS["atlas"])
    print(C.BLACKLIST, C.PRACTICES[0])
    print(C.CLAIMS[0], len(C.TESTS["detector"]), C.TESTS["detector"][:3])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    At atlas, the student pays 40 euros at 9:00, `{'hour': 9, 'profile': 'student', 'price': 40}`, and so does the parent; at 20:00 both pay 46 euros. The price moves with the hour, the same for everyone, so it is not personalized. Pressure, `{'name': 'pressure', 'kind': 'pressure', 'diligent': False, 'distorts': True}`, is not in `['false limited time', 'false cure', 'rights as a feature']`, but it is not diligent and it distorts: unfair under Article 5(2). The detector claims 98 percent, and its test has 100 answers. In Exercise 1, `personalized` says whether a shop gives different profiles different prices at the same hour; in Exercise 2, `unfair` says whether a practice is unfair; in Exercise 3, `backed` says whether a test backs a claim.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_personalized():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Does the shop personalize its prices?

        `personalized(visits)` says whether a shop gives different profiles different prices at the same hour, as the course simplifies it; `visits` is a list of visits like the ones in `C.SHOPS`. The function first goes through each `visit` of `visits` and, with `append`, collects the prices of each hour in the dictionary `prices`: `prices[hour]` is the list of prices that the profiles saw at the hour `hour`. Then it goes through each `hour` of `prices`. Replace the `...` with a condition that is `True` when the list `prices[hour]` holds more than one different price.

        The check calls `personalized(C.SHOPS["atlas"])`, which should give `False`. Then `personalized(C.SHOPS["bolt"])`, which should give `True`. Then `personalized(C.SHOPS["cove"])`, which should give `False`. Then more cases, with dawn, ember, fern, an empty list, and the visits of a shop in a mixed-up order, among them.
        """),
        L.task("Make `personalized` give `True` only when two profiles see different prices at the same hour."),
    ])
    return


@app.cell(hide_code=True)
def exercise_personalized():
    box_personalized = L.code_box("personalized", lines=12)
    box_personalized
    return (box_personalized,)


@app.cell(hide_code=True)
def check_personalized(box_personalized):
    result_personalized = L.check("personalized", box_personalized.value)
    result_personalized
    return (result_personalized,)


@app.cell(hide_code=True)
def hints_personalized():
    L.hints(
        "personalized",
        [
            "`prices[hour]` holds the prices of the hour `hour`, one for each visit. `set` keeps each value of a list once, and `len` counts what is left. How many different prices does an hour need?",
            "Check by hand with `personalized(C.SHOPS[\"cove\"])`: at 14:00, the student, the parent and the retiree each pay 42 euros, one price for three visits. So the check expects `False`.",
            "`        if len(___(prices[___])) > ___:`",
        ],
        why="`len(set(prices[hour])) > 1` is `True` as soon as an hour holds two different prices. In the cases that the check shows first, the first and the last price of an hour differ whenever the hour holds different prices, so comparing only those two prices shows up as wrong in the other cases, such as `personalized(C.SHOPS[\"fern\"])`, where the retiree in the middle pays 48 euros.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_unfair():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Is the practice unfair?

        `unfair(practice)` says whether the practice `practice` is unfair under the Unfair Commercial Practices Directive, as the course simplifies it. In the box, `BLACKLIST` is given: it is the same as `C.BLACKLIST`. The function gives `True` when the kind of `practice` is in `BLACKLIST`. Replace the `...` with a condition that is `True` when `practice` is not diligent and distorts the choices of the average consumer.

        The check calls `unfair(C.PRACTICES[0])`, which should give `True`. Then `unfair(C.PRACTICES[1])`, which should give `False`. Then `unfair(C.PRACTICES[2])`, which should give `True`. Then more cases, with upsell, cure, reminder and countdown among them.
        """),
        L.task("Make `unfair` give `True` for a practice in Annex I, and otherwise only for one that is not diligent and distorts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_unfair():
    box_unfair = L.code_box("unfair", lines=5)
    box_unfair
    return (box_unfair,)


@app.cell(hide_code=True)
def check_unfair(box_unfair):
    result_unfair = L.check("unfair", box_unfair.value)
    result_unfair
    return (result_unfair,)


@app.cell(hide_code=True)
def hints_unfair():
    L.hints(
        "unfair",
        [
            "`practice` keeps whether it meets the requirements of professional diligence under `\"diligent\"`, and whether it distorts choices under `\"distorts\"`, both `True` or `False`. Which word turns `True` into `False`, and which word joins two conditions that must both hold?",
            "Check by hand with `unfair(C.PRACTICES[1])`: default is not in Annex I, and it distorts choices, but it is diligent. So the check expects `False`.",
            "`    return ___ practice[___] and practice[___]`",
        ],
        why="`not practice[\"diligent\"] and practice[\"distorts\"]` is `True` only when both conditions of Article 5(2) hold. In the cases that the check shows first, every practice that is not diligent distorts too, so leaving out the distortion shows up as wrong in the other cases, such as `unfair(C.PRACTICES[3])`, upsell.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_backed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Does the test back the claim?

        `backed(claim, results)` says whether the test results `results` back the claim `claim`, as the course simplifies it: the share of right answers, in percent, is at least the accuracy that the claim promises. The function goes through each `result` of `results`, and counts the right answers in `right`. Replace the `...` with a condition that is `True` when the share of right answers in `results`, in percent, is at least the accuracy of `claim`.

        The check calls `backed(C.CLAIMS[0], C.TESTS["detector"])`, which should give `False`. Then `backed(C.CLAIMS[1], C.TESTS["translator"])`, which should give `True`. Then `backed(C.CLAIMS[2], C.TESTS["tagger"])`, which should give `True`. Then more cases, with tests of 50, 200, 2 and 10 answers among them.
        """),
        L.task("Make `backed` give `True` when the share of right answers, in percent, reaches the claimed accuracy."),
    ])
    return


@app.cell(hide_code=True)
def exercise_backed():
    box_backed = L.code_box("backed", lines=7)
    box_backed
    return (box_backed,)


@app.cell(hide_code=True)
def check_backed(box_backed):
    result_backed = L.check("backed", box_backed.value)
    result_backed
    return (result_backed,)


@app.cell(hide_code=True)
def hints_backed():
    L.hints(
        "backed",
        [
            "`right` counts the right answers, `len(results)` gives the number of answers, and `claim[\"accuracy\"]` holds the promised share, in percent. How do you turn a count into a percentage, and which sign asks whether a number is at least another?",
            "Check by hand with `backed(C.CLAIMS[2], C.TESTS[\"tagger\"])`: 95 of the 100 answers are right, 95 percent, and the tagger claims 95. So the check expects `True`.",
            "`    return ___ * right / ___(results) >= claim[___]`",
        ],
        why="`100 * right / len(results) >= claim[\"accuracy\"]` compares the share of right answers, in percent, with the claim. In the cases that the check shows first, each test has 100 answers, so the number of right answers is the percentage, and comparing the number with the claim shows up as wrong in the other cases, such as `backed(C.CLAIMS[3], C.TESTS[\"reader\"])`, with 40 right answers of 50.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A price that depends on the buyer

    A customer finds out that a webshop asked a friend less for the same coat.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A webshop lets a model set each price from the pages a customer visited. At the same moment, a customer in the Netherlands sees 46 euros for a coat, and a friend sees 40 euros, and the shop says nothing about how it sets prices. What does EU consumer law say, as of 2 December 2026?",
        options={
            "right": "The shop must tell its customers that the price was personalized by automated decision-making",
            "free": "Nothing: a shop may ask any price it likes, and may keep quiet about how",
            "ban": "The price is banned, since the Digital Fairness Act forbids every personalized price",
            "ai": "Only the AI Act applies, since a model sets the price, and the AI Act puts every pricing model on its list of high-risk systems, so consumer law stays out",
        },
        correct="right",
        why={
            "right": "Right: since 28 May 2022, the Consumer Rights Directive asks for that notice, and New York asks for one too. Which proposal of 11 November 2026 would go further, for minors and vulnerable consumers?",
            "free": "A shop may set its prices, but since 28 May 2022 it must say when a price was personalized by automated decision-making. Which directive asks for that?",
            "ban": "The Digital Fairness Act is a proposal of 11 November 2026, and it aims at personalized prices for minors or based on vulnerabilities, not at every one. What does the law ask today?",
            "ai": "Consumer law applies whatever tool sets the price, and the AI Act does not make every pricing model a high-risk system. What does the Consumer Rights Directive ask?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Dark patterns, nudges and manipulation](/course/open/rai-dark-patterns?lang=en), a design steered a choice against the person; here, consumer law bans such practices, with a list of practices that are unfair in all circumstances. In [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en), new laws gave duties to platforms and makers; consumer law gives older duties to every business that sells to consumers. By your `personalized`, bolt, ember and fern personalize their prices, and atlas only moves its price with the hour. By your `unfair`, pressure, rights, cure and countdown are unfair, three of them by Annex I. By your `backed`, the detector's claim of 98 percent fails its test of 53 percent, and the four other claims hold. In *Deciding about people automatically*, you weigh when a decision about people may be automated.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_backed, result_personalized, result_unfair):
    L.wrap_up(result_personalized, result_unfair, result_backed, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
