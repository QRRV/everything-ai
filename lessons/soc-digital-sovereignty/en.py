# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-sovereignty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-sovereignty", "en")
    C = L.checks   # per_person, per_person_eur and outside, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en) and [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_race():
    quick_race = L.choice(
        "quick-race",
        question="In the course's race game, both careful is worth 3 to each side and both fast 1; going fast against a careful rival is worth 5, and staying careful against a fast rival 0. Which pair of choices is stable?",
        options={
            "careful": "Both careful, as it gives each side the most",
            "right": "Both fast, though each side gets only 1",
            "mixed": "One fast and one careful",
            "none": "No pair: a side always gains by switching",
        },
        correct="right",
        why={
            "right": "Right: fast is the best answer to both choices of the rival, so neither side gains by switching away from both fast, though both careful would give 3 each. What can a region do that is far behind in such a race?",
            "careful": "Both careful gives 3 each, but against a careful rival, going fast gives 5, so each side gains by switching. Where does no side gain by switching? See [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en).",
            "mixed": "The careful side gets 0 and would get 1 by going fast too, so it gains by switching. Which pair holds? See [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en).",
            "none": "From both fast, a side that switches to careful gets 0 instead of 1, so it does not gain. Which pair is that? See [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en).",
        },
    )
    quick_race
    return (quick_race,)


@app.cell(hide_code=True)
def quick_check_cloud():
    quick_cloud = L.choice(
        "quick-cloud",
        question="A firm in the Netherlands rents GPUs in a data center in Frankfurt, from a provider whose company is in the US. Its rule says that the data center and the company must both be in the EU. Does the offer fit the rule?",
        options={
            "yes": "Yes: the data center is in Germany, inside the EU",
            "right": "No: the company is in the US, and US law reaches it",
            "firm": "Yes, as long as the firm itself is in the EU",
            "never": "No: data may never leave the Netherlands under any rule of the EU",
        },
        correct="right",
        why={
            "right": "Right: under the CLOUD Act, a US court can order a US company to hand over data held abroad, so the place of the data center alone does not settle it. How many such offers would Europe have without US companies?",
            "yes": "The data center fits, but the rule asks for both, and the company is in the US. What can a US court ask of a US company? See [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en).",
            "firm": "The rule is about the data center and the company of the provider, not about the firm that rents. Where is the company? See [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en).",
            "never": "Data may be held in another country of the EU; the rule asks only that the data center and the company are in the EU. Which of the two is not? See [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en).",
        },
    )
    quick_cloud
    return (quick_cloud,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en), you saw the US and China race for the lead in AI, with Europe, at three notable models in 2024, far behind. In [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en), you saw that whose law applies depends on the country of the company too, and that sovereign compute is compute that a country or region controls itself. Put together, that raises a question for Europe: what if the clouds, chips and models it runs on are mostly in the hands of others? In September 2024, a report by Mario Draghi for the European Commission found that Europe invests far too little to keep up. In this lesson, you look at how dependent Europe is, at what digital sovereignty means, and at industrial policy: the chips acts of the US and the EU, and the AI factories of the EU. Then you work out in code what such plans come to per person, and how much of a market comes from elsewhere.

    **An everyday example.** You rent a home. It is cheap and easy, and the landlord fixes the roof. But the landlord sets the rent, and may sell the home. Buying gives you control, but costs a lot at once, and then the roof is yours to fix. Renting can be a fine choice, as long as you know what you would do if the landlord changed the rules. Countries face the same choice for clouds, chips and models.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cloud = L.guess(
        "cloud-share",
        question="In 2017, European cloud providers held 29% of the cloud market in Europe. What was their share in 2024? Answer before you read on.",
        options={
            "small": "About 2%",
            "right": "About 15%",
            "same": "About 29%, as in 2017",
            "more": "About 45%",
        },
        reveal="**About 15%.** By Synergy Research Group, the share of European providers fell from 29% in 2017 to 15% in 2022 and has stayed around 15% since, while the market itself grew to 61 billion euros in 2024. Amazon, Microsoft and Google together hold 70% of it. What else Europe depends on, you read below.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **How dependent Europe is.** What follows is the state in December 2026. Synergy Research Group counts who sells the cloud in Europe: "These three leading global cloud providers now account for 70% of the regional market." The three are Amazon, Microsoft and Google, all from the US; European providers had 15% of the market in 2024, down from 29% in 2017. For models, the AI Index counted 40 notable AI models from the US in 2024, 15 from China and three from Europe. For chips, the Draghi report notes: "For chips production, 75-90% of global wafer fabrication capacity is in Asia." By the Council of the EU in 2026, "the EU produces less than 10% of global semiconductors", and for the most advanced chips, it is "almost entirely dependent on the United States and Asia". In a speech to the European Parliament, Draghi said that Europeans "import over 80% of our digital technology." Draghi also counted firms: "Only four of the world's top 50 tech companies are European."

        **Making your own choices.** **Digital sovereignty** is the ability of a country or region, such as the EU, to make its own choices about digital technology and data, without depending too much on foreign companies or governments. Sovereign compute is one part of it: compute on its own ground and under its own laws. The EU uses the words itself: when its chips act came into force, the news of the European Commission was headed "Digital sovereignty: European Chips Act enters into force". Digital sovereignty does not mean making everything at home: no country makes every chip, cloud and model alone. The question is which dependence is a risk, such as a provider under foreign law, as with the CLOUD Act, or chips from a few factories far away.

        **The Draghi report.** In September 2023, Ursula von der Leyen, President of the European Commission, asked Mario Draghi for a report on the future of European competitiveness. It came out on 9 September 2024, and its main finding was that Europe invests too little. In a speech to the European Parliament on 17 September 2024, Draghi said: "EUR 750-800 billion in additional investment will be required each year." The report says that the investment share in Europe would have to rise by about 5 percentage points of GDP, "to levels last seen in the 1960s and 70s." The Marshall Plan, with which the US helped to rebuild Europe after the Second World War, added about 1 to 2% of GDP a year from 1948 to 1951. In Draghi's words: "The effort would be more than double that of Marshall Plan." On technology, the report notes that the share of the EU in global tech revenues fell from 22% in 2013 to 18% in 2023, while the share of the US rose from 30% to 38%. For AI, Draghi proposed that the EU help its firms by "making available its unique network of high-performance computers."

        **Steering an industry.** **Industrial policy** is what a government does to steer the economy toward industries it chooses: with subsidies, tax credits, public projects and conditions on firms. Chips are its clearest example in AI. On 9 August 2022, President Biden signed the US CHIPS and Science Act. By the White House, the US "today produces about 10 percent of the world's supply" of chips, and "we rely on East Asia for 75 percent of global production." The act gives 52.7 billion dollars for chips: 39 billion for factories, 13.2 billion for research and for training workers, and the rest for security, plus a tax credit of 25 percent on investment in chip factories. It comes with a condition: "ensuring that recipients do not build certain facilities in China and other countries of concern".

        The EU Chips Act came into force on 21 September 2023. In the words of the Commission: "The Chips Act should result in public investments of more than €43 billion." Its goal is "doubling our global market share to 20% in 2030", up from roughly 10%. In 2025, the European Court of Auditors judged: "It is very unlikely that the EU will meet its target of a 20 % share of the global market for microchips by 2030". A forecast of the Commission itself puts the share of the EU at 11.7% in 2030, up from 9.8% in 2022, and the Court concluded: "The EU urgently needs a reality check in its strategy for the microchips sector". By the Council, the act had helped to bring in more than 52 billion euros of public and private investment by 2026, and in June 2026, the Commission proposed a chips act 2.0.

        For AI itself, the EU builds AI factories around its public supercomputers, through the EuroHPC Joint Undertaking. In the words of the Commission: "AI Factories are dynamic ecosystems that foster innovation, collaboration, and development". In October 2026, there were 19 AI factories in 16 countries, with up to 10 billion euros through EuroHPC from 2021 to 2027. One of them is in Groningen: the Dutch cabinet and the region put in 130 million euros and asked the EU for 70 million more, 200 million in all, for a factory that should run at full power early in 2027, if all goes as planned. In February 2025, the Commission launched InvestAI, "an initiative to mobilise €200 billion for investment in AI", with a fund of 20 billion euros for AI gigafactories with "over 100,000 advanced AI processors". A call for interest brought 77 proposals at 60 sites in 16 member states, and the official call came out in July 2026.

        **What it means.** A sum of billions says little on its own. Two steps make sums comparable: put them in one currency, and divide each by the number of people it is for. Then the 43 billion euros of the EU Chips Act come to about 95 euros per European, and the 52.7 billion dollars of the US CHIPS Act, at the rate of the day it was signed, to about 155 euros per American. The 800 billion euros a year of the Draghi report come to about 1,776 euros per European, every year. Dependence, in turn, is a share: of a market, the part held by providers from outside your own region. In the cloud market of Europe, that part is 85%.

        **From research to code.** `per_person(amount, people)` gives the euros per person for an `amount` in billions of euros and a number of `people` in millions. `per_person_eur(dollars, rate, people)` first turns an amount in dollars into euros, at a `rate` in dollars for one euro. `outside(market, home)` adds up the parts of a market, such as `C.CLOUD`, held by providers whose region is not `home`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Two bars at the top: the cloud market in Europe in 2024, and the notable AI models of 2024. In each, the European part is framed and the parts from outside Europe are filled: 85% of the market, and 55 of the 58 models. Below, four plans per person in their own region: the US CHIPS Act about 155 euros per American, the EU Chips Act about 95 euros per European, the AI factories about 22 and InvestAI about 444. At the bottom, the yearly sum of the Draghi report: up to 1,776 euros per European, every year.

        **The data in code.** `C.EU` is `450.4`, the people of the EU in millions on 1 January 2025, and `C.US` is `333.3`, the people of the US in millions in 2022. `C.RATE` is `1.0234`, the dollars one euro cost on 9 August 2022. `C.CLOUD` is `[("Amazon, Microsoft and Google", "US", 70), ("European providers", "EU", 15), ("others", "other", 15)]`: each row a provider or a group of providers, the region of its companies, and its part of the market in percent. `C.MODELS` holds the notable models of 2024 in the same form, with a number of models as the part. `C.per_person`, `C.per_person_eur` and `C.outside` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **digital sovereignty** | DIJ-i-tul SOV-rin-tee | the ability of a country or region, such as the EU, to make its own choices about digital technology and data, without depending too much on foreign companies or governments | `C.outside(C.CLOUD, "EU")` |
        | **industrial policy** | in-DUS-tree-ul POL-i-see | what a government does to steer the economy toward industries it chooses, with subsidies, tax credits, public projects and conditions, such as the chips acts of the US and the EU | `C.per_person(43, C.EU)` |
        """),
        L.watch_out("Market shares, counts of models and the state of each plan are snapshots: this lesson gives the state in December 2026, and plans such as a chips act 2.0 are still changing."),
        L.watch_out("Amounts per person compare the size of plans, not what they buy: the plans cover different years, the 43 billion euros of the EU Chips Act include money of member states, and InvestAI counts private investment too."),
        L.watch_out("The exchange rate of one day turns dollars into euros for a comparison; at the rate of another day, the sum in euros differs."),
        L.watch_out("Digital sovereignty is not the same as making everything at home: no country makes every chip, cloud and model alone, and the question is which dependence is a risk."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh a plan for digital sovereignty:

        1. Ask which dependence the plan is about: clouds, chips, models or people.
        2. Measure the dependence: which part of the market is in the hands of providers from elsewhere?
        3. Put every amount in one currency, at the rate of a day you name.
        4. Divide by the people it is for, and say which years it covers.
        5. Ask what counts: public money only, or private investment too.
        6. Compare the goal with the result so far, and give every number its date.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How large are these plans, and how dependent is Europe? The cell shows what the EU Chips Act and InvestAI come to per European. Then what the US CHIPS Act comes to per American, in euros. Then how much of the cloud market in Europe, and of the notable models of 2024, comes from outside Europe. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(round(C.per_person(43, C.EU), 2), round(C.per_person(200, C.EU), 2))
    print(round(C.per_person_eur(52.7, C.RATE, C.US), 2))
    print(C.outside(C.CLOUD, "EU"), C.outside(C.MODELS, "EU"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `95.47 444.05`: the public money of the EU Chips Act comes to about 95 euros per European, and the 200 billion euros that InvestAI should bring in, public and private, to about 444. `154.5`: the US CHIPS Act comes to about 155 euros per American, more per person than the EU Chips Act. `85 55`: 85% of the cloud market in Europe is in the hands of providers from outside Europe, and 55 of the 58 notable models of 2024 from the three regions came from outside Europe. In Exercise 1, you write `per_person`; in Exercise 2, `per_person_eur`; and in Exercise 3, `outside`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_per_person():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Per person

        `per_person(amount, people)` gives what an amount comes to per person. `amount` is in billions of euros, and `people` is in millions, as in `C.EU`. A billion is a thousand millions: turn the amount into millions first, then divide by the people, and the result is in euros per person. `return ...` gives it back. Replace the `...` with the amount in millions of euros, divided by `people`.

        The check calls `per_person(43, C.EU)`, which should give `95.4707`. Then `per_person(800, C.EU)`, which should give `1776.1989`. Then more cases, with `C.US` and small numbers such as `per_person(1, 1)` among them.
        """),
        L.task("Make `per_person` give the euros per person."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_person():
    box_per_person = L.code_box("per_person", lines=3)
    box_per_person
    return (box_per_person,)


@app.cell(hide_code=True)
def check_per_person(box_per_person):
    result_per_person = L.check("per_person", box_per_person.value)
    result_per_person
    return (result_per_person,)


@app.cell(hide_code=True)
def hints_per_person():
    L.hints(
        "per_person",
        [
            "`amount` is in billions and `people` in millions, and a billion is a thousand millions. `*` multiplies and `/` divides. How do you write `amount` in millions, and what do you divide that by?",
            "Check by hand: `per_person(43, C.EU)` is 43 billion euros for 450.4 million people: 43,000 million divided by 450.4 is about 95.47 euros each. A hidden case is `per_person(1, 1)`: one billion euros for one million people, so it should give `1000`.",
            "`    return amount * ___ / people`",
        ],
        why="`amount * 1000 / people` turns the billions into millions, a thousand times as many, and divides them by the people, who are counted in millions too, so the result is in euros per person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_eur():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. From dollars to euros

        `per_person_eur(dollars, rate, people)` does the same for an amount in dollars, such as the US CHIPS Act. `dollars` is in billions of dollars, `rate` is what one euro costs in dollars, such as `C.RATE`, and `people` is in millions. `euros = ...` should turn the dollars into billions of euros, and `return per_person(euros, people)` hands them to the course's `per_person`, which the box has. When one euro costs 1.0234 dollars, every 1.0234 dollars make one euro. Replace the `...` with the amount in euros.

        The check calls `per_person_eur(52.7, C.RATE, C.US)`, which should give `154.5005`. Then `per_person_eur(13.2, C.RATE, C.US)`, which should give `38.6984`. Then more cases, with other rates among them.
        """),
        L.task("Make `per_person_eur` turn the dollars into euros."),
    ])
    return


@app.cell(hide_code=True)
def exercise_eur():
    box_eur = L.code_box("per_person_eur", lines=4)
    box_eur
    return (box_eur,)


@app.cell(hide_code=True)
def check_eur(box_eur):
    result_eur = L.check("per_person_eur", box_eur.value)
    result_eur
    return (result_eur,)


@app.cell(hide_code=True)
def hints_eur():
    L.hints(
        "per_person_eur",
        [
            "`dollars` is the amount in dollars, and `rate` what one euro costs in dollars: one euro for every `rate` dollars. `euros` should hold the amount in euros, and `/` divides. How many times does `rate` fit into `dollars`?",
            "Check by hand: 52.7 billion dollars at 1.0234 dollars for one euro make about 51.5 billion euros, and that for 333.3 million people is about 154.50 euros each. A hidden case is `per_person_eur(10, 2, 1)`: at 2 dollars for one euro, 10 billion dollars make 5 billion euros, so it should give `5000`.",
            "`    euros = dollars / ___`",
        ],
        why="`dollars / rate` counts how many times one euro, at `rate` dollars, fits into the amount, so `euros` holds the amount in euros, and `per_person` turns it into euros per person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_outside():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How much comes from elsewhere?

        `outside(market, home)` adds up the parts of a market held by providers from outside the region `home`. `market` is a list of rows such as `C.CLOUD`, and `for name, region, part in market:` goes through the rows, with the `name` of a provider, its `region` and its `part`. `total` starts at `0`, and `total = total + part` adds a part when the condition holds. `return total` gives the sum back. Replace the `...` with a condition that is true when `region` is not `home`.

        The check calls `outside(C.CLOUD, "EU")`, which should give `85`. Then `outside(C.MODELS, "EU")`, which should give `55`. Then more cases, with the US and China as home, and an empty market, among them.
        """),
        L.task("Make `outside` add up the parts from outside `home`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_outside():
    box_outside = L.code_box("outside", lines=7)
    box_outside
    return (box_outside,)


@app.cell(hide_code=True)
def check_outside(box_outside):
    result_outside = L.check("outside", box_outside.value)
    result_outside
    return (result_outside,)


@app.cell(hide_code=True)
def hints_outside():
    L.hints(
        "outside",
        [
            "`region` is the region of the row, and `home` the region you count from. `!=` is true when two values differ, and `==` when they are the same. Which rows should add their part to `total`?",
            "Check by hand: in `outside(C.CLOUD, \"EU\")`, the rows of the US and of the others count, 70 + 15 = 85, and the European row does not. A hidden case is `outside(C.CLOUD, \"US\")`: now the European providers and the others count, 15 + 15, so it should give `30`.",
            "`        if region ___ home:`",
        ],
        why="`region != home` is true for every row whose region is not the home region, so `total` adds up the parts of the providers from elsewhere.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Which idea is it?

    A government pays a quarter of the cost of every new chip factory that a firm builds in its own country. There is one condition: the firm builds no new factories of a certain kind in a rival country.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What is this an example of?",
        options={
            "sovereign": "Sovereign compute, as the factories stand on the country's own ground",
            "right": "Industrial policy: the state steers investment into an industry it chooses",
            "market": "A free market, in which the state leaves the choice of place to the firms themselves, as before",
            "cloud": "A cloud provider that rents out chips",
        },
        correct="right",
        why={
            "right": "Right: with money and a condition, the state steers where firms build chip factories, as the US CHIPS Act does with its tax credit of 25 percent and its condition on China. Does such a plan also make a country more sovereign?",
            "sovereign": "Sovereign compute is compute that a country controls itself; here, the state pays firms to build factories. What do you call steering an industry with money and conditions?",
            "market": "In a free market, the state would neither pay nor set conditions, and here it does both. What do you call steering an industry with money and conditions?",
            "cloud": "Nobody rents out chips here: the state pays part of the cost of factories. What do you call steering an industry with money and conditions?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The AI race and the race metaphor](/course/open/soc-ai-race?lang=en), you saw the US and China race for the lead, with Europe far behind; here, you saw what Europe and the US spend to catch up or to stay ahead, and your `per_person` and `per_person_eur` put those sums side by side: about 95 euros per European for the EU Chips Act, and about 155 euros per American for the US CHIPS Act. In [Someone else's computer: the cloud](/course/open/sys-cloud?lang=en), you kept only the offers whose data center and company are both in the EU; here, your `outside` showed that 85% of the cloud market in Europe is in other hands. Next on the route of this domain comes *Power and cooling: the data center*: what a training run asks of the grid and of the water supply.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_eur, result_outside, result_per_person):
    L.wrap_up(result_per_person, result_eur, result_outside, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
