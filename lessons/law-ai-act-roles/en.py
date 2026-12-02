# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-roles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-roles", "en")
    C = L.checks   # roles, becomes_provider and provider_of, the parties, changes and chains, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question="A firm in Japan sells an AI system to a hospital in Belgium, which uses it there. Does the AI Act reach the system?",
        options={
            "japan": "No: the firm is in Japan",
            "right": "Yes: it is placed on the market and used in the EU",
            "office": "Only once the firm opens an office in the EU",
            "law": "No, since a law of the EU can only reach firms that are established in one of its member states, and the firm in Japan has no office there",
        },
        correct="right",
        why={
            "right": "Right: the Act follows a system to where it is placed on the market, used or read in the EU, whatever the country of its maker. Once it applies, it gives duties to each party by what that party does with the system: which parties take part in this sale?",
            "japan": "The country of the maker is not one of the three places of Article 2(1). Where is the system sold and used? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
            "office": "Point (a) of Article 2(1) reaches providers wherever they are established. Where is the system sold and used? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
            "law": "Point (a) says the opposite: providers fall under the Act whether they are established in the EU or in a third country. Where is the system sold and used? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def quick_check_personal():
    quick_personal = L.choice(
        "quick-personal",
        question="A person uses a chatbot at home to plan a holiday. Which duties of a deployer does that person have under the AI Act?",
        options={
            "all": "All of them, since the person uses an AI system",
            "right": "None: purely personal use falls outside them",
            "logs": "Only the duty to keep logs",
            "maker": "The same duties as the firm that made the chatbot, since the Act holds everyone who touches a system responsible for all of it",
        },
        correct="right",
        why={
            "right": "Right: Article 2 leaves out the duties of deployers who use AI in the course of a purely personal non-professional activity. A deployer is one role of the AI Act; which other things can a party do with a system?",
            "all": "Using an AI system is not enough for those duties: which kind of use does Article 2 leave out? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
            "logs": "Keeping logs is a duty of a deployer of a high-risk system at work, and the person plans a holiday at home. Which kind of use does Article 2 leave out? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
            "maker": "The firm that made the chatbot keeps its own duties, and a person who uses it for a purely personal activity has none of a deployer's. Which part of Article 2 says so? See [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).",
        },
    )
    quick_personal
    return (quick_personal,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A system that screens job applications passes through many hands before it scores a single one: a firm develops it, another firm brings it into the EU, a shop sells it on, and an employer uses it. When something goes wrong, the question is who had to do what. The AI Act answers with roles: it gives most duties to the provider, other duties to the importer, the distributor and the deployer, and it says when a party that changes a system takes over the role of provider. In this lesson, you read the definitions of the roles in Article 3 and the rule of Article 25, and you write functions that give a party its roles, say whether a change makes a new provider, and follow a chain of changes to the provider at its end.

    **An everyday example.** Think of an electric bicycle. A factory outside the EU builds it and puts its brand on it, a firm in Rotterdam brings it in, a shop sells it, and a delivery firm rides it every day. Each answers for its own part: the factory for how the bike is built, the firm in Rotterdam for bringing in a bike that meets the rules, the shop for selling it with its papers, and the delivery firm for riding it as the papers say. If the shop fits a stronger motor, it is the shop that answers for the bike as it now is.
    """)
    return


@app.cell(hide_code=True)
def predict_brand():
    guess_brand = L.guess(
        "brand",
        question="A firm in the United States sells a CV screener, a high-risk system, on the EU market. A firm in Rotterdam buys it and sells it on to employers under its own brand name. Who is the provider of the screener that those employers use? Answer before you read on.",
        options={
            "us": "The firm in the United States: it developed the screener",
            "right": "The firm in Rotterdam: its name is on it",
            "both": "Both, each for half of the duties",
            "none": "Nobody, since the firm that developed the screener is outside the EU, and the firm in Rotterdam only resells a system that it did not build itself",
        },
        reveal="**The firm in Rotterdam.** Article 25(1) says that \"Any distributor, importer, deployer or other third-party shall be considered to be a provider of a high-risk AI system\" when \"they put their name or trademark on a high-risk AI system already placed on the market or put into service\". The firm in Rotterdam then has the duties of a provider. It is not an importer either: an importer brings in a system with the name of a firm outside the EU on it. In Exercise 2, you write the function that says whether a change makes a new provider.",
    )
    guess_brand
    return (guess_brand,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who has a role.** The AI Act gives its duties to operators, which Article 3(8) lists as "a provider, product manufacturer, deployer, authorised representative, importer or distributor". The one with the most duties is the provider: by Article 3(3), "a natural or legal person, public authority, agency or other body that develops an AI system", or has one developed, and places it on the market or puts it into service under its own name or trademark, whether for payment or free of charge. Placing on the market means making a system available on the EU market for the first time. At the other end of the chain stands the deployer, a party "using an AI system under its authority", unless it uses the system for a purely personal activity, as you saw in [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Bringing a system to the deployer.** Between the two stand the parties that bring a system into the EU and sell it on. An importer is located or established in the Union and places on the market an AI system "that bears the name or trademark of a natural or legal person established in a third country". A distributor is a party "in the supply chain, other than the provider or the importer, that makes an AI system available on the Union market": it sells a system on, and is neither of the other two. A provider outside the EU can give a written mandate to an authorized representative, a party "located or established in the Union who has received and accepted a written mandate from a provider", to carry out its duties on its behalf. One party can have more than one role: a hospital that builds its own system and uses it on its wards is both its provider and its deployer. A person whose job application the system scores has no role at all: the Act protects such affected persons, and gives them none of the duties of an operator. In the course, a party is a dictionary with the keys `"makes"`, `"imports"`, `"sells"` and `"uses"`, each `True` or `False`, and in Exercise 1, `roles(party)` gives the list of its roles.
        """),
        mo.md(r"""
        **When a party becomes the provider.** A system can change after it was placed on the market, and Article 25 says when that moves the role of provider. Its first paragraph: "Any distributor, importer, deployer or other third-party shall be considered to be a provider of a high-risk AI system" in three cases: (a) "they put their name or trademark on a high-risk AI system already placed on the market or put into service"; (b) "they make a substantial modification to a high-risk AI system" in such a way that it stays high-risk; and (c) "they modify the intended purpose of an AI system, including a general-purpose AI system" that was not high-risk, in such a way that it becomes high-risk. A substantial modification is "a change to an AI system after its placing on the market or putting into service" that the provider did not foresee or plan, and that affects whether the system meets the requirements for high-risk systems or changes the purpose for which it was checked. The intended purpose is "the use for which an AI system is intended by the provider, including the specific context and conditions of use". When the role moves, the provider before "shall no longer be considered to be a provider of that specific AI system", but it has to work closely with the new provider and give it the technical documentation, the known limits of the system and the technical access it needs, unless it said clearly that its system was not to be changed into a high-risk system. A later lesson looks at which systems are high-risk. In the course, a change is a dictionary with the keys `"party"`, `"name"`, `"substantial"`, `"purpose"`, `"high_before"` and `"high_after"`; in Exercise 2, `becomes_provider(change)` says whether Article 25(1) makes the party the provider, and in Exercise 3, `provider_of(chain)` follows a chain of changes to the provider at its end.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **provider** | pruh-VY-der | under the AI Act, the organization or person that develops an AI system or general-purpose AI model, or has it developed, and puts it on the market or into service under its own name; most duties fall on the provider | `"provider"` |
        | **deployer** | dih-PLOY-er | under the AI Act, an organization or person that uses an AI system under its own authority in a professional setting, such as a bank that uses a system for credit scoring; personal, non-professional use does not count | `"deployer"` |
        | **substantial modification** | sub-STAN-shul mod-ih-fih-KAY-shun | a change to an AI system after it was placed on the market that its provider did not plan and that affects whether it meets the rules or changes its intended purpose; whoever makes it to a high-risk system becomes the provider of the changed system | `change["substantial"]` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The keys of a party and of a change are a simplification: whether a firm places a system on the market, or whether a change is substantial, can take a lawyer to answer, and a contract can share the duties of a provider in another way."),
        L.watch_out("The duties that come with a role differ, and most fall on the provider of a high-risk system. A deployer of such a system has duties of its own: by Article 26, it uses the system \"in accordance with the instructions for use accompanying the systems\", gives the task of watching over it to people with the right competence, training and authority, and keeps the logs that the system makes for at least six months. Later lessons look at those duties."),
        L.watch_out("The word provider has a narrower meaning in the AI Act than in everyday talk about AI services, where a provider is often the firm whose model you call through an API. In the Act, the provider of a system is whoever develops it, or has it developed, and places it on the market under its own name: a firm that builds an app on such a model and sells the app as its own is the provider of the app, and the firm behind the model stays the provider of the model."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the roles around an AI system:

    1. List what each party does with the system: develops it and places it on the market under its own name, brings it in from outside the EU, sells it on, or uses it at work.
    2. Give each party its roles: provider, importer, distributor (a seller that is neither of the other two) and deployer. One party can have more than one role, or none.
    3. For a high-risk system, check every change after it was placed on the market: an own name on it, a substantial modification that keeps it high-risk, or a new purpose that makes it high-risk. Each makes the party that makes the change the provider.
    4. Follow the changes in order: the last party that became the provider has the duties of a provider, and the one before it has to help with documents and access.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.PARTIES` holds seven parties around a CV screener and two other systems, made up by the course. Each is a dictionary: `"name"` holds its name, and `"makes"`, `"imports"`, `"sells"` and `"uses"` hold `True` or `False` for what it does with a system. `C.CHANGES` holds eight changes, and `C.CHAINS` six chains of changes. Run the cell.
    """)
    return


@app.cell
def example_parties():
    _party = C.PARTIES[0]
    print(_party)
    print(_party["makes"] and _party["sells"])
    print(not _party["imports"], not _party["makes"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Rank Labs makes the CV screener and sells it, so `_party["makes"] and _party["sells"]` gives `True`. `not` turns `True` into `False` and `False` into `True`: Rank Labs imports nothing, so `not _party["imports"]` gives `True`, and it makes the screener, so `not _party["makes"]` gives `False`. In Exercise 1, you write `roles`, in Exercise 2, `becomes_provider`, and in Exercise 3, `provider_of`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_roles():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The roles of a party

        `roles(party)` gives the list of the roles that the party `party` has, in the order `"provider"`, `"importer"`, `"distributor"`, `"deployer"`. `party` is a dictionary like the ones in `C.PARTIES`. The list `found` starts empty, and each `if` adds a role with `found.append`: `party["makes"]` gives `"provider"`, `party["imports"]` gives `"importer"`, and `party["uses"]` gives `"deployer"`. A distributor is a party that sells the system and is neither its provider nor its importer. Replace the `...` with that condition.

        The check calls `roles({"makes": False, "imports": False, "sells": True, "uses": False})`, which should give `["distributor"]`. Then `roles({"makes": False, "imports": False, "sells": False, "uses": True})`, which should give `["deployer"]`, and `roles({"makes": True, "imports": False, "sells": False, "uses": True})`, which should give `["provider", "deployer"]`. Then more cases, with the seven parties of `C.PARTIES` among them.
        """),
        L.task("Make a party a distributor when it sells the system and is neither its provider nor its importer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_roles():
    box_roles = L.code_box("roles", lines=12)
    box_roles
    return (box_roles,)


@app.cell(hide_code=True)
def check_roles(box_roles):
    result_roles = L.check("roles", box_roles.value)
    result_roles
    return (result_roles,)


@app.cell(hide_code=True)
def hints_roles():
    L.hints(
        "roles",
        [
            "`party[\"sells\"]` is `True` for a party that makes the system available on the EU market, and `not` turns `True` into `False`. Article 3(7) calls a distributor such a party \"other than the provider or the importer\": which two keys say that a party is one of those, and which word joins the three parts?",
            "Check by hand with `roles(C.PARTIES[1])`, Polder Import: it brings the CV screener of Rank Labs into the EU and sells it, so it is an importer, and Article 3(7) leaves importers out of the distributors. So the check expects `[\"importer\"]`.",
            "`    if party[___] and not party[___] and not party[___]:`",
        ],
        why="`party[\"sells\"] and not party[\"makes\"] and not party[\"imports\"]` follows Article 3(7): a party that sells the system, other than the provider or the importer. In the cases that the check shows first, a party that sells makes nothing and imports nothing, so leaving out a `not` only shows up as wrong in the other cases, such as Rank Labs, which makes the CV screener and sells it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_becomes():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. When a change makes a new provider

        `becomes_provider(change)` gives `True` when Article 25(1) makes the party of the change `change` the provider, and `False` otherwise. `change` is a dictionary like the ones in `C.CHANGES`: `change["name"]` is `True` when the party puts its own name on the system, `change["substantial"]` for a substantial modification, `change["purpose"]` for a new intended purpose, and `change["high_before"]` and `change["high_after"]` say whether the system is high-risk before and after the change. The first `if` is point (a) and the second is point (b); each ends the function with `return True`. A new purpose for a system that was already high-risk is itself a substantial modification, so the second `if` covers it. Replace the `...` with the condition of point (c).

        The check calls `becomes_provider({"name": False, "substantial": False, "purpose": True, "high_before": False, "high_after": True})`, which should give `True`. Then `becomes_provider({"name": True, "substantial": False, "purpose": False, "high_before": True, "high_after": True})`, which should give `True`, and `becomes_provider({"name": False, "substantial": False, "purpose": False, "high_before": True, "high_after": True})`, which should give `False`. Then more cases, with the eight changes of `C.CHANGES` among them.
        """),
        L.task("Make the party the provider when its new purpose makes the system high-risk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_becomes():
    box_becomes = L.code_box("becomes_provider", lines=9)
    box_becomes
    return (box_becomes,)


@app.cell(hide_code=True)
def check_becomes(box_becomes):
    result_becomes = L.check("becomes_provider", box_becomes.value)
    result_becomes
    return (result_becomes,)


@app.cell(hide_code=True)
def hints_becomes():
    L.hints(
        "becomes_provider",
        [
            "`change` is a dictionary with the keys `\"name\"`, `\"substantial\"`, `\"purpose\"`, `\"high_before\"` and `\"high_after\"`, each `True` or `False`. Point (c) of Article 25(1) is about a new intended purpose that makes a system high-risk: which key says that the purpose changed, which one says what the system is after the change, and which word joins them?",
            "Check by hand with `becomes_provider(C.CHANGES[6])`, Lens Shop: it uses the photo tagger for product photos, a new purpose, and the tagger is not high-risk before or after. So the check expects `False`.",
            "`    if change[___] and change[___]:`",
        ],
        why="`change[\"purpose\"] and change[\"high_after\"]` asks both parts of point (c): a new purpose, and high-risk after it. In the cases that the check shows first, every new purpose makes the system high-risk, so leaving out `change[\"high_after\"]` only shows up as wrong in the other cases, such as Lens Shop and its product photos.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The provider at the end of a chain

        `provider_of(chain)` gives the name of the provider of a system at the end of a chain of changes. `chain` is a dictionary like the ones in `C.CHAINS`: `chain["maker"]` is the party that made the system, and `chain["changes"]` the list of changes after it was placed on the market, in order. In the box, `becomes_provider` is the course's own version of Exercise 2, so a slip there does not carry over. `provider` starts with the maker, and the loop goes through the changes with `for change in chain["changes"]:`; when a change makes its party the provider, `provider = change["party"]` moves the role on. Replace the `...` with the question whether this change does that.

        The check calls `provider_of(C.CHAINS[0])`, which should give `"Rank Labs"`. Then `provider_of(C.CHAINS[1])`, which should give `"Dijk Logistics"`, and `provider_of(C.CHAINS[2])`, which should give `"Rivier Bank"`. Then more cases, with all six chains among them.
        """),
        L.task("Move the role of provider to the party of each change that Article 25(1) says makes it the provider."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chain():
    box_chain = L.code_box("provider_of", lines=7)
    box_chain
    return (box_chain,)


@app.cell(hide_code=True)
def check_chain(box_chain):
    result_chain = L.check("provider_of", box_chain.value)
    result_chain
    return (result_chain,)


@app.cell(hide_code=True)
def hints_chain():
    L.hints(
        "provider_of",
        [
            "In the box, `becomes_provider` takes one change and gives `True` when its party becomes the provider. `change` is the change that the loop is at, and `change[\"party\"]` the party that makes it. What goes after `if`, so that `provider` only moves on when Article 25 says so?",
            "Check by hand with `provider_of(C.CHAINS[4])`, the chatbot of Wolk AI: Meer Hospital uses it for emergency triage, a new purpose that makes it high-risk. So the check expects `\"Meer Hospital\"`.",
            "`        if ___(___):`",
        ],
        why="`becomes_provider(change)` asks Article 25(1) about each change in turn, and the last party for which it says yes is the provider at the end. In the cases that the check shows first, every change that passes the role is a substantial modification, so asking `change[\"substantial\"]` alone only shows up as wrong in the other cases, such as the chatbot of Wolk AI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A bank that retrains its scorer

    Use the pictures of your `roles`, `becomes_provider` and `provider_of`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A bank buys a credit scorer, a high-risk system, from a firm in the United States through an importer in Amsterdam. The bank then retrains the scorer on its own customers, in a way the firm did not plan, and the scorer stays high-risk. Who is the provider of the retrained scorer, and what is left for the firm?",
        options={
            "right": "The bank; the firm stops being its provider, but has to help the bank with documents and access",
            "firm": "The firm in the United States, since it developed the scorer",
            "importer": "The importer in Amsterdam, since it brought the scorer into the EU",
            "nobody": "Nobody, since a system that was changed after it was placed on the market falls outside the Act until someone places the changed version on the market again as a new system",
        },
        correct="right",
        why={
            "right": "Right: the bank made a substantial modification to a high-risk system, so by Article 25(1)(b) it is now the provider, and by Article 25(2) the firm stops being the provider of that specific system, and has to work closely with the bank. Which duties does the bank have now, as provider and as deployer?",
            "firm": "The firm developed the scorer, and Article 25 moves the role of provider after a substantial modification. Who made the change?",
            "importer": "An importer brings a system into the EU and keeps its own duties; the change was made by another party. Who made it?",
            "nobody": "The Act keeps covering the changed system, and Article 25 says who has the duties of its provider. Who made the change?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What the AI Act covers: definition, scope and exceptions](/course/open/law-ai-act-scope?lang=en), you saw whom the AI Act reaches; here you saw which role each party has once it applies. By your `roles`, Meer Hospital and Office Hub have two roles each, and the job seeker has none. By your `becomes_provider`, four of the eight changes make a new provider, all of them changes to a system that is high-risk afterwards. By your `provider_of`, the role of provider passes on in four of the six chains. In *When is a system high-risk?*, you look at which systems count as high-risk, and so at when Article 25 applies.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_becomes, result_chain, result_roles):
    L.wrap_up(result_roles, result_becomes, result_chain, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
