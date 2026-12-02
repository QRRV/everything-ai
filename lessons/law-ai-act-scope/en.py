# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-scope. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-scope", "en")
    C = L.checks   # reaches, exception and covered, the twelve systems, the 27 member states, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en) and [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_force():
    quick_force = L.choice(
        "quick-force",
        question="The AI Act entered into force on 1 August 2024. Which of its parts applied on that day?",
        options={
            "all": "All of them",
            "right": "None: the first part applied from 2 February 2025",
            "bans": "Only the prohibited practices",
            "high": "The rules for high-risk systems, since those were the reason the Commission proposed the Act in the first place",
        },
        correct="right",
        why={
            "right": "Right: entering into force is not the same as applying, and the first part, the prohibited practices, applied half a year later. Before a firm asks from when a rule applies, it asks something else: does the Act apply to it at all?",
            "all": "Entering into force made the regulation part of EU law, but its parts start to apply later, in steps. Which part came first, and when? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
            "bans": "The prohibited practices came first, but not on that day: from which day did they apply? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
            "high": "The rules for high-risk systems came last, after the Digital Omnibus moved them. Which part applied first, and from when? See [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en).",
        },
    )
    quick_force
    return (quick_force,)


@app.cell(hide_code=True)
def quick_check_infers():
    quick_infers = L.choice(
        "quick-infers",
        question="Two thermostats switch on at 19 °C. One uses a number a person set, the other found the 19 in a log of past days. Which one is an AI system under the definition of the AI Act?",
        options={
            "both": "Both, since they do the same",
            "right": "The one that found the 19 in the log, since it infers",
            "neither": "Neither",
            "set": "The one with the number a person set, since a person chose the number with care and the system does exactly what the person wanted",
        },
        correct="right",
        why={
            "right": "Right: the definition looks at how a system gets its output, and a rule that a person wrote infers nothing. Being an AI system is the first question of this lesson; what else decides whether the Act applies?",
            "both": "They switch at the same 19 °C, but the definition looks at how each one got there. Which one infers? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
            "neither": "One of the two found its number in data. Which word of the definition does that match? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
            "set": "A rule that a person wrote is the one case the definition leaves out, however carefully it was chosen. Which one infers? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
        },
    )
    quick_infers
    return (quick_infers,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A law has edges. Before a firm asks which rules of the AI Act it must follow, it has to know whether the Act applies to it at all: is what it makes an AI system, does the system reach the EU, and does one of the exceptions put it outside? A firm in Canada can fall under the Act without an office in the EU, and an army in France falls outside it. In this lesson, you read the article on scope, Article 2, and you write functions that say whether the Act reaches a system, which exception puts a system outside, and which systems in a list the Act covers.

    **An everyday example.** Think of the rules of a swimming pool. They hold for everyone in the water, wherever they live, and for a club from another town that rents the pool for an evening. They do not hold for a pool in a garden next door, and the lifeguards train early in the morning under rules of their own. To know whether a rule holds for you, you look at where you swim and what you do there, not at where you come from.
    """)
    return


@app.cell(hide_code=True)
def predict_canada():
    guess_canada = L.guess(
        "canada",
        question="A firm in Canada runs an AI system on its own servers in Canada. It scores people who ask for a loan, for a bank in Spain, and the bank uses the scores. Does the AI Act apply to the firm? Answer before you read on.",
        options={
            "no": "No: the firm is in Canada",
            "office": "Only if the firm has an office in the EU",
            "right": "Yes: the output is used in the EU",
            "never": "No: the system never left Canada, and a law of the EU can only reach what happens on the soil of its member states",
        },
        reveal="**Yes.** Article 2(1)(c) brings in providers and deployers in a third country \"where the output produced by the AI system is used in the Union\". Recital 22 gives the reason: \"To prevent the circumvention of this Regulation and to ensure an effective protection of natural persons located in the Union\". Without that point, a firm could keep out of the Act by doing the work just across the border. In Exercise 1, you write the function that says whether the Act reaches a system.",
    )
    guess_canada
    return (guess_canada,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What counts.** The Act starts from a definition. In [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en), you read it part by part: Article 3(1) calls an AI system "a machine-based system that is designed to operate with varying levels of autonomy" that "infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions". It follows the definition of the OECD, whose member countries approved a revised version of it in November 2023. A system that only follows rules that people wrote infers nothing, and is not an AI system. In the course's data, the key `"infers"` holds whether a system infers.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Where the Act reaches.** Article 2 sets the scope. Its first paragraph lists to whom the Act applies, starting with "providers placing on the market or putting into service AI systems or placing on the market general-purpose AI models in the Union, irrespective of whether those providers are established or located within the Union or in a third country;" then "deployers of AI systems that have their place of establishment or are located within the Union;" and then "providers and deployers of AI systems that have their place of establishment or are located in a third country, where the output produced by the AI system is used in the Union;". A provider makes a system and puts it on the market, a deployer uses it at work; a later lesson looks at these roles. The list goes on with importers, distributors, product makers, representatives and "affected persons that are located in the Union." **Territorial scope** means the places and parties a law reaches; the AI Act reaches whoever places an AI system on the EU market, wherever they are established, whoever uses one at work in the EU, and firms outside the EU whose system's output is used in the EU. Where the maker of a system sits is not on that list. In the course, a system is a dictionary with the keys `"maker"`, `"market"`, `"user"` and `"output"`, each with a country, and in Exercise 1, `reaches(system, eu)` says whether the Act reaches it.
        """),
        mo.md(r"""
        **Where the Act does not reach.** The same article lists exceptions. The Act "does not apply to areas outside the scope of Union law", and not to AI systems that are placed on the market, put into service or used only for military, defense or national security purposes, whoever uses them. The word only matters: a drone camera sold to an army and to farmers is not only for the military, and the police is not national security. Nor does the Act apply to AI systems or models "specifically developed and put into service for the sole purpose of scientific research and development", nor to research, testing and development before a system is placed on the market, but "Testing in real world conditions shall not be covered by that exclusion." A person who uses AI "in the course of a purely personal non-professional activity" has none of the duties of a deployer, while the maker of the system keeps its own. Free and open-source systems fall outside "unless they are placed on the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50." Article 5 holds the prohibited practices, and Article 50 the transparency duties, such as a chatbot that has to say that it is an AI. In Exercise 2, `exception(system)` gives the exception that puts a system outside, and in Exercise 3, `covered(systems, eu)` puts the three questions together.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **territorial scope** | ter-ih-TOR-ee-ul SKOHP | the places and parties a law reaches; the AI Act reaches whoever places an AI system on the EU market, wherever they are established, whoever uses one at work in the EU, and firms outside the EU whose system's output is used in the EU | `reaches(system, eu)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The keys and the purposes in the course's data are a simplification: whether a system is placed on the market in the EU, or used only for the military, can take a lawyer to answer."),
        L.watch_out("Outside the AI Act is not outside every law. Article 2 says that the Act does not affect the EU's laws on personal data, such as the GDPR, and a system that the Act does not reach can still fall under them."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether the AI Act covers a system:

    1. Check the definition: does the system infer how to make its output, or does it only follow rules that people wrote?
    2. Check whether it reaches the EU: is it placed on the market in the EU, is its user in the EU, or is its output used in the EU? Where its maker sits does not count.
    3. Check the exceptions: only military, defense or national security; only scientific research; free and open source, as long as it is not high-risk, not a prohibited practice and has no transparency duty.
    4. Only with yes, yes and no does the Act cover the system; then its level of risk says which rules hold.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SYSTEMS` holds twelve systems, made up by the course. Each is a dictionary: `"maker"`, `"market"`, `"user"` and `"output"` hold a country, `"infers"` holds whether the system infers, `"purpose"` what it is for, `"open_source"` whether it is free and open source, and `"risk"` its level in the risk pyramid. `C.EU` is a list of the 27 member states of the EU. Run the cell.
    """)
    return


@app.cell
def example_systems():
    _system = C.SYSTEMS[1]
    print(_system)
    print(len(C.EU))
    print(_system["maker"] in C.EU, _system["output"] in C.EU)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The firm that makes the credit scores is in Canada, so `_system["maker"] in C.EU` gives `False`, but a bank in Spain uses the scores, so `_system["output"] in C.EU` gives `True`, and by point (c) of Article 2(1), the Act reaches the system. `in` works on a list as it does on a dictionary: it asks whether the value is one of the items. In Exercise 1, you write `reaches`, in Exercise 2, `exception`, and in Exercise 3, `covered`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_reaches():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Does the Act reach the system

        `reaches(system, eu)` gives `True` when the AI Act reaches the system `system`, and `False` otherwise. `system` is a dictionary like the ones in `C.SYSTEMS`, and `eu` is a list of countries, like `C.EU`. The loop goes through a list of keys with `for key in ...:`, `system[key]` is the country under the key `key`, and `system[key] in eu` asks whether that country is in the EU; as soon as one is, `return True` ends the function. Of the four keys `"maker"`, `"market"`, `"user"` and `"output"`, only three match a point of Article 2(1). Replace the `...` with the list of those three keys.

        The check calls `reaches({"maker": "Japan", "market": "Italy", "user": "Italy", "output": "Italy"}, ["Italy", "Spain"])`, which should give `True`. Then `reaches({"maker": "Canada", "market": "Canada", "user": "Canada", "output": "Spain"}, ["Italy", "Spain"])`, which should give `True`, and `reaches({"maker": "Italy", "market": "Canada", "user": "Canada", "output": "Canada"}, ["Italy", "Spain"])`, which should give `False`. Then more cases, with the twelve systems of `C.SYSTEMS` among them.
        """),
        L.task("Give the three keys whose country brings a system under the Act."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reaches():
    box_reaches = L.code_box("reaches", lines=6)
    box_reaches
    return (box_reaches,)


@app.cell(hide_code=True)
def check_reaches(box_reaches):
    result_reaches = L.check("reaches", box_reaches.value)
    result_reaches
    return (result_reaches,)


@app.cell(hide_code=True)
def hints_reaches():
    L.hints(
        "reaches",
        [
            "`system[key]` is the country under `key`, and `system[key] in eu` asks whether it is in the EU. Which three of the four keys `\"maker\"`, `\"market\"`, `\"user\"` and `\"output\"` match the three points of Article 2(1): placing on the market, a deployer in the EU, and output used in the EU?",
            "Check by hand with `reaches(C.SYSTEMS[9], C.EU)`, the route planner: a firm in Portugal uses it, although it was bought in the United States and its output is used in Brazil. So the check expects `True`.",
            "`    for key in [\"market\", ___, ___]:`",
        ],
        why="`[\"market\", \"user\", \"output\"]` holds the three places of Article 2(1): the market of point (a), the user of point (b) and the output of point (c). In the cases that the check shows first, the market and the user are in the same country, so leaving one of the two out only shows up as wrong in the other cases, such as the route planner, which a firm in Portugal uses.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_exception():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which exception applies

        `exception(system)` gives the exception of Article 2 that puts the system `system` outside the AI Act, or `"no exception"`. `system["purpose"]` is what the system is for: `"military"` for only military, defense or national security, `"research"` for only scientific research, `"mixed"` for military and civilian use, and `"police"` or `"work"` for the rest; the first `if` already gives those two exceptions with `return system["purpose"]`. `system["open_source"]` is `True` for a free and open-source system, and `system["risk"]` is its level: `"unacceptable"`, `"high"`, `"limited"` or `"minimal"`. Open source puts a system outside only when it is not high-risk, not a prohibited practice and has no transparency duty, so only at minimal risk. Replace the `...` with the condition for that exception, which gives `"open source"`.

        The check calls `exception({"purpose": "work", "open_source": True, "risk": "minimal"})`, which should give `"open source"`. Then `exception({"purpose": "work", "open_source": True, "risk": "high"})`, which should give `"no exception"`, and `exception({"purpose": "work", "open_source": False, "risk": "minimal"})`, which should give `"no exception"`. Then more cases, with the twelve systems of `C.SYSTEMS` and every level of risk among them.
        """),
        L.task("Let an open-source system go only at minimal risk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exception():
    box_exception = L.code_box("exception", lines=7)
    box_exception
    return (box_exception,)


@app.cell(hide_code=True)
def check_exception(box_exception):
    result_exception = L.check("exception", box_exception.value)
    result_exception
    return (result_exception,)


@app.cell(hide_code=True)
def hints_exception():
    L.hints(
        "exception",
        [
            "`system[\"open_source\"]` is `True` or `False`, and `system[\"risk\"]` is one of `\"unacceptable\"`, `\"high\"`, `\"limited\"` and `\"minimal\"`. Article 2(12) lets an open-source system go unless it is high-risk, a prohibited practice or has a transparency duty: which level is left, and which word joins the two conditions?",
            "Check by hand with `exception(C.SYSTEMS[7])`, the open chatbot: it is open source, but a chatbot has to say that it is an AI, so its risk is `\"limited\"`. So the check expects `\"no exception\"`.",
            "`    if system[___] and system[___] == ___:`",
        ],
        why="`system[\"open_source\"] and system[\"risk\"] == \"minimal\"` lets an open system go only at minimal risk. In the cases that the check shows first, an open system has minimal or high risk, so `!= \"high\"` instead of `== \"minimal\"` only shows up as wrong in the other cases, such as the open chatbot, with limited risk.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which systems the Act covers

        `covered(systems, eu)` gives the names of the systems in the list `systems` that the AI Act covers: a system that infers, that the Act reaches, and that no exception puts outside. In the box, `reaches` and `exception` are the course's own versions of Exercises 1 and 2, so a slip there does not carry over. The loop goes through the systems with `for system in systems:`, `system["infers"]` says whether a system infers, and `names.append(system["name"])` adds its name to the list `names`. Replace the `...` with the condition for a system that the Act covers.

        The check calls `covered(C.SYSTEMS[:4], C.EU)`, the first four systems, which should give `["CV screener", "credit scores"]`. Then `covered(C.SYSTEMS[4:8], C.EU)`, which should give `["drone camera", "open chatbot"]`, and `covered(C.SYSTEMS[8:11], ["Poland"])`, which should give `["police risk score"]`. Then more cases, with all twelve systems among them.
        """),
        L.task("Keep each system that infers, that the Act reaches, and that has no exception."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=7)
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
            "`system[\"infers\"]` is `True` for a system that infers, `reaches(system, eu)` says whether the Act reaches it, and `exception(system)` gives `\"no exception\"` when no exception applies. Which word joins the three, so that all of them must hold?",
            "Check by hand with `covered(C.SYSTEMS[11:], C.EU)`, the thermostat alone: it reaches the EU and has no exception, but it follows a rule that a person wrote and infers nothing. So the check expects `[]`.",
            "`        if system[___] and reaches(___, ___) and exception(___) == ___:`",
        ],
        why="`system[\"infers\"] and reaches(system, eu) and exception(system) == \"no exception\"` asks the three questions in order. In the cases that the check shows first, every system infers, so leaving out `system[\"infers\"]` only shows up as wrong in the other cases, such as the thermostat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Where the system is used

    Use the pictures of your `reaches`, `exception` and `covered`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A firm in Utrecht makes a system that sorts job applications, and sells it only to employers in Canada, who use it there. A firm in Canada makes the same kind of system and sells it to employers in Germany. What does Article 2(1) say about the two?",
        options={
            "right": "It reaches the system from Canada, sold in Germany, and by its three points not the one from Utrecht",
            "dutch": "Only the system from Utrecht falls under the Act, since its maker is in the EU",
            "both": "Both fall under the Act, since a system for hiring has high risk everywhere",
            "neither": "Neither falls under the Act, since it only applies to firms that are established in the EU and that also sell their systems inside the EU, which neither of the two firms does",
        },
        correct="right",
        why={
            "right": "Right: the Act follows a system to where it is placed on the market, used or read in the EU, whatever the country of its maker, and the system from Utrecht is on none of the three points. Which questions come next for the system from Canada, now that the Act reaches it?",
            "dutch": "The country of the maker is not one of the three places of Article 2(1). Where is each system placed on the market and used?",
            "both": "A high risk says which rules hold once the Act applies, not where it applies. Which of the two is placed on the market in the EU?",
            "neither": "Point (a) says the opposite for providers: \"irrespective of whether those providers are established or located within the Union or in a third country\". Which of the two systems is sold in the EU?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The AI Act: from proposal to timeline](/course/open/law-ai-act-origins?lang=en), you saw from which day each part of the AI Act applies, and in [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en), what counts as an AI system; here you saw whom and where the Act reaches at all. By your `reaches`, eleven of the twelve systems reach the EU, five of them with a maker outside it. By your `exception`, open source puts a system outside only at minimal risk. By your `covered`, the Act covers seven of the twelve systems. In *Provider, deployer, importer: roles in the value chain*, you look at who has which duties once the Act applies.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_exception, result_reaches):
    L.wrap_up(result_reaches, result_exception, result_covered, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
