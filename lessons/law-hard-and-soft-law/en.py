# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-hard-and-soft-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-hard-and-soft-law", "en")
    C = L.checks   # who_writes, applies and techniques_named, the rules, sectors and texts, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en) and [Principles and guidelines](/course/open/rai-principles?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_level():
    quick_level = L.choice(
        "quick-level",
        question="The AI Act sorts uses of AI into four levels of risk. What decides the level of a use?",
        options={
            "tech": "The technique inside, such as deep learning",
            "right": "What the use can do to people",
            "size": "The size of the maker",
            "users": "How many people in the EU use the system each day, counted over all member states",
        },
        correct="right",
        why={
            "right": "Right: the same kind of model can be harmless in a game and high risk in hiring. Why would a law look at the use, and not at the technique?",
            "tech": "The Act looks at what a system is used for, not at how it works inside. What can the same model do in a game, and in hiring? See [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en).",
            "size": "A small maker can build a system for hiring too, and its level then follows from that use. What decides the level? See [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en).",
            "users": "A system with few users can still decide who gets a loan. What decides the level? See [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_meanings():
    quick_meanings = L.choice(
        "quick-meanings",
        question="Jobin, Ienca and Vayena compared 84 documents with principles for AI. What did they find about a word such as transparency?",
        options={
            "rare": "Few documents named it",
            "right": "Most named it, with different meanings",
            "same": "Every document gave it the same meaning",
            "law": "Most documents made it a legal duty, with a fine for every company that breaks it",
        },
        correct="right",
        why={
            "right": "Right: 73 of the 84 named transparency, and the documents filled it in differently. What could make a principle such as transparency binding?",
            "rare": "Transparency was the principle named most often, in 73 of the 84 documents. What differed between them? See [Principles and guidelines](/course/open/rai-principles?lang=en).",
            "same": "The words agreed, the meanings did not. What did transparency ask for in different documents? See [Principles and guidelines](/course/open/rai-principles?lang=en).",
            "law": "Jobin, Ienca and Vayena counted which principles the documents name, and how they fill them in. What did they find about the meanings? See [Principles and guidelines](/course/open/rai-principles?lang=en).",
        },
    )
    quick_meanings
    return (quick_meanings,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en), you met the AI Act, a law with fines. In [Principles and guidelines](/course/open/rai-principles?lang=en), you met principles that many organizations name and that no court enforces. Both are rules for AI, but of a different kind. Whether anyone must follow a rule, who writes it, and for which sectors it holds decide what the rule can do. This lesson gives you the words to tell them apart, so that you can read any new rule for AI and place it.

    **An everyday example.** Traffic has the same layers. The speed limit is law: the police can fine you. A cycling club's own rule to ride in single file binds only its members, and the club enforces it itself. And the advice to wear bright clothes in the dark binds no one, yet many people follow it.
    """)
    return


@app.cell(hide_code=True)
def predict_definition():
    guess_definition = L.guess(
        "definition",
        question="In 2021, the European Commission's proposal for the AI Act defined AI with a list of techniques in an annex: machine learning, logic- and knowledge-based approaches, and statistical approaches. What happened to that list in the final AI Act of 2024? Answer before you read on.",
        options={
            "kept": "It was kept as it was",
            "longer": "It grew, with the techniques of later years",
            "right": "It left the definition: the article names no technique",
            "separate": "It moved into a separate law on AI techniques that the Commission brings up to date every year",
        },
        reveal="**It left the definition.** Article 3(1) of the AI Act describes what a system does: it is a \"machine-based system\", \"designed to operate with varying levels of autonomy\", that \"infers, from the input it receives, how to generate outputs\". It names no technique. The list did not vanish without a trace: recital 12, one of the explanations in front of the articles, names machine learning approaches and logic- and knowledge-based approaches as examples. Annex I of the Act is now a list of other laws, about products such as toys, machinery and medical devices.",
    )
    guess_definition
    return (guess_definition,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Hard and soft.** **Hard law** is binding law, made or backed by the state, whose rules a court or regulator can enforce with sanctions, such as an EU regulation like the AI Act. **Soft law** is rules that are not legally binding but still guide behavior, such as guidelines, principles, codes and standards. The OECD, an organization of governments, shows both kinds. "Decisions are adopted by Council and are legally binding on all Members except those which abstain at the time of adoption." Recommendations "are not legally binding. They represent a political commitment to the principles they contain". The OECD AI Principles from [Principles and guidelines](/course/open/rai-principles?lang=en) are such a Recommendation. Kenneth Abbott and Duncan Snidal (2000) see hard and soft as the ends of three scales, not as two boxes. Hard means "precise, legally binding obligations with appropriate third-party delegation", where delegation means that someone outside, such as a court, interprets and enforces the rules. Soft means "various combinations of reduced precision, less stringent obligation, and weaker delegation". So a rule can bind and still be vague. The scale of precision runs from a rule based on principles, which states a goal such as fairness and leaves the details to whoever applies it, to a rule that states exact requirements. Why choose soft law? It "is easier to achieve," and it "provides strategies for dealing with uncertainty": with a technology that changes fast, a principle with room in it can last longer than a detailed rule.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Who writes the rules.** Cary Coglianese and Evan Mendelson (2010) set "traditional, so-called command-and-control regulation", in which the state writes the rules and enforces them, against forms in which those who are regulated do part of the work. In 2003, the European Parliament, the Council and the Commission agreed on what two of these forms mean. **Self-regulation** is when a sector or company sets and enforces its own rules without a law requiring them, such as an AI company's own usage policy: economic operators "adopt amongst themselves and for themselves common guidelines". **Co-regulation** is when a law sets the goals and leaves it to parties in the field, such as companies and standards bodies, to work out how to meet them; standards and codes of practice under the AI Act are examples. In the words of 2003, a law "entrusts the attainment of the objectives defined by the legislative authority" to such parties. The agreement also set a limit: these forms "will not be applicable where fundamental rights or important political options are at stake".
        """),
        mo.md(r"""
        **Co-regulation in the AI Act.** European standards, drafted by CEN and CENELEC at the request of the Commission, fill in the technical requirements of the Act; the two set up a joint committee for AI, JTC 21, in June 2021. Following a standard is a choice: a standard is a technical specification "with which compliance is not compulsory" (Regulation 1025/2012). Yet a high-risk system that follows the standards the Act points to "shall be presumed to be in conformity with the requirements" (Article 40). The General-Purpose AI Code of Practice of 10 July 2025 is "a voluntary tool developed by 13 independent experts, with input from over 1,000 stakeholders"; companies that sign it "will be able to demonstrate compliance" with the Act by following it. Coglianese and Mendelson name one more form: meta-regulation. In the course's words, the law then obliges a company to set up its own system for managing risks, and checks that system instead of each decision. The AI Act does this too, in Article 9: "A risk management system shall be established, implemented, documented and maintained in relation to high-risk AI systems."
        """),
        mo.md(r"""
        **For which sectors.** A horizontal rule holds for all sectors at once. The AI Act is horizontal, and so is the GDPR, the EU law on personal data: both hold whether a system works in health, finance or transport. A sectoral rule holds for one sector, such as Regulation (EU) 2017/745 on medical devices. The two kinds stack: Annex I of the AI Act lists product laws, among them the laws on toys, on machinery and on medical devices, and AI in such a product falls under both. In Exercise 2, `applies(rule, sector)` says whether a rule holds in a sector.

        **Neutral about the technique.** **Technology neutrality** is the principle that a law should regulate what a system does and what effects it has, not one particular technology, so that the law does not age as technology changes. Recital 15 of the GDPR says it outright: "In order to prevent creating a serious risk of circumvention, the protection of natural persons should be technologically neutral and should not depend on the techniques used." A law that names techniques can be dodged with another technique, and it needs a change for every new one. The AI Act moved its list out of the definition, as the prediction showed, but it is not neutral everywhere: the code of practice above exists because the Act has rules of its own for one kind of model. In Exercise 1, `who_writes(writers)` tells who writes a rule, and in Exercise 3, `techniques_named(text, techniques)` finds which techniques a legal text names.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **hard law** | HARD law | binding law, made or backed by the state, whose rules a court or regulator can enforce with sanctions, such as an EU regulation like the AI Act | `"binding": True` |
        | **soft law** | SOFT law | rules that are not legally binding but still guide behavior, such as guidelines, principles, codes and standards; hard law is binding law with sanctions | `"binding": False` |
        | **self-regulation** | self-reg-yuh-LAY-shun | when a sector or company sets and enforces its own rules without a law requiring them, such as an AI company's own usage policy | `"self-regulation"` |
        | **co-regulation** | koh-reg-yuh-LAY-shun | when a law sets the goals and leaves it to parties in the field, such as companies and standards bodies, to work out how to meet them; standards and codes of practice under the AI Act are examples | `"co-regulation"` |
        | **technology neutrality** | tek-NOL-uh-jee noo-TRAL-ih-tee | the principle that a law should regulate what a system does and what effects it has, not one particular technology, so that the law does not age as technology changes | `techniques_named(text, techniques)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 1 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. Laws like these change, so check the text that applies on the day you need it. The two codes of a sector, the five sectors and the list of six techniques are made up by the course, and which writers and sectors each real rule gets in `C.RULES` is the course's short reading."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To place a rule for AI:

    1. Does it bind? Look for who can enforce it: a court or regulator with sanctions makes it hard law; without one it is soft law, however widely people follow it.
    2. Who writes it? The state alone, the state and the field together (co-regulation), or the sector alone (self-regulation).
    3. For which sectors does it hold? All at once (horizontal), or one (sectoral); list every rule that holds in your sector, since they stack.
    4. How precise is it, and does it name a technique? A principle leaves room to fill in; a list of techniques needs a change for every new one.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.RULES` is a list of eight rules for AI, each a dict. `rule["binding"]` is `True` for hard law, and `rule["sectors"]` is the string `"all"` for a rule that holds in every sector, or a list of sectors. Run the cell.
    """)
    return


@app.cell
def example_rules():
    for rule in C.RULES:
        print(rule["name"], rule["binding"], rule["sectors"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first three rules bind, and five of the eight hold in all sectors. The Medical Device Regulation binds and holds in one sector; the OECD AI Principles bind no one and hold in all. Whether a rule binds and where it holds are separate questions. In Exercise 1, you sort the rules by who writes them, in Exercise 2, you say where each holds, and in Exercise 3, you look for techniques in legal texts.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_who_writes():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who writes it?

        `who_writes(writers)` tells from the writers of a rule who writes it. `writers` is a list with one entry for each party that writes the rule: `"state"` for the state, and `"sector"` for a party from the field, such as a bank association or a standards body. `public` is `True` when the state is among the writers, and `private` when the sector is. The function gives `"co-regulation"` when the state and the sector both write, `"self-regulation"` when the sector writes without the state, and `"state"` when the state writes alone. Replace the `...` with a condition: both the state and the sector write the rule.

        The check calls `who_writes(["state"])`, which should give `"state"`. Then `who_writes(["sector"])`, which should give `"self-regulation"`, and `who_writes(["state", "sector"])`, which should give `"co-regulation"`. Then more cases, with the eight rules of the picture and two writers from the sector among them.
        """),
        L.task("Give co-regulation only when the state and the sector both write."),
    ])
    return


@app.cell(hide_code=True)
def exercise_who_writes():
    box_who_writes = L.code_box("who_writes", lines=9)
    box_who_writes
    return (box_who_writes,)


@app.cell(hide_code=True)
def check_who_writes(box_who_writes):
    result_who_writes = L.check("who_writes", box_who_writes.value)
    result_who_writes
    return (result_who_writes,)


@app.cell(hide_code=True)
def hints_who_writes():
    L.hints(
        "who_writes",
        [
            "`public` and `private` are each `True` or `False`. Co-regulation needs both at the same time: which word joins two conditions that must both hold?",
            "Check by hand with `who_writes([\"sector\", \"sector\"])`: two writers, both from the sector, and no state. So the check expects `\"self-regulation\"`.",
            "`    if ___ and ___:`",
        ],
        why="`public and private` is `True` only when the state and the sector both write. Two writers are not enough: in the cases that the check shows first, every rule with two writers has the state and the sector, so `len(writers) > 1` only shows up as wrong in the other cases, such as two writers from the sector.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where does it hold?

        `applies(rule, sector)` says whether a rule holds in a sector. `rule` is a dict like those in `C.RULES`, and `sector` is a string such as `"health"`. For a rule that holds in every sector, `rule["sectors"]` is the string `"all"`; for a sectoral rule, it is a list, such as `["health"]`. When the condition holds, the function gives `True` straight away; after the `if`, `return sector in rule["sectors"]` looks the sector up in the list. Replace the `...` with a condition: the rule holds in all sectors.

        The check calls `applies({"name": "AI Act", "binding": True, "writers": ["state"], "sectors": "all"}, "health")`, which should give `True`. Then `applies({"name": "Medical Device Regulation", "binding": True, "writers": ["state"], "sectors": ["health"]}, "finance")`, which should give `False`, and `applies({"name": "code of a bank association", "binding": False, "writers": ["sector"], "sectors": ["finance"]}, "finance")`, which should give `True`. Then more cases, with all eight rules of the picture in all five sectors among them.
        """),
        L.task("Let a rule for all sectors hold everywhere, whether it binds or not."),
    ])
    return


@app.cell(hide_code=True)
def exercise_applies():
    box_applies = L.code_box("applies", lines=5)
    box_applies
    return (box_applies,)


@app.cell(hide_code=True)
def check_applies(box_applies):
    result_applies = L.check("applies", box_applies.value)
    result_applies
    return (result_applies,)


@app.cell(hide_code=True)
def hints_applies():
    L.hints(
        "applies",
        [
            "`rule[\"sectors\"]` holds the sectors of the rule: the string `\"all\"`, or a list. Which comparison tells that it is the string `\"all\"`? Whether the rule binds plays no part here.",
            "Check by hand with `applies({\"name\": \"OECD AI Principles\", \"binding\": False, \"writers\": [\"state\"], \"sectors\": \"all\"}, \"hiring\")`: the principles bind no one, yet they hold in every sector. So the check expects `True`.",
            "`    if ___ == \"all\":`",
        ],
        why="`rule[\"sectors\"] == \"all\"` asks where a rule holds, not whether it binds: soft law such as the OECD AI Principles holds in every sector too. In the cases that the check shows first, every rule for all sectors binds, so a condition that also asks whether the rule binds only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_techniques():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Does the text name a technique?

        `techniques_named(text, techniques)` gives the techniques from the list `techniques` that a legal text names, in the order of the list. `techniques` holds names in lowercase letters, such as `"deep learning"`, and `text` is the whole text. The loop goes through the list with `for technique in techniques:`, and `found.append(technique)` adds a technique to `found`. `in` tells whether one string occurs inside another. A legal text starts its sentences with a capital, as in "Machine learning approaches", and `"Machine learning".lower()` gives `"machine learning"`. Replace the `...` with a condition: the technique occurs in the text, whatever its capitals.

        The check calls `techniques_named("a system based on deep learning", ["deep learning", "expert systems"])`, which should give `["deep learning"]`. Then `techniques_named("rules written by experts, with no learning", ["deep learning", "expert systems"])`, which should give `[]`, and `techniques_named("expert systems and deep learning together", ["deep learning", "expert systems"])`, which should give `["deep learning", "expert systems"]`. Then more cases, with the five legal texts of the picture and capitals among them.
        """),
        L.task("Keep each technique that the text names, with or without capitals."),
    ])
    return


@app.cell(hide_code=True)
def exercise_techniques():
    box_techniques = L.code_box("techniques", lines=7)
    box_techniques
    return (box_techniques,)


@app.cell(hide_code=True)
def check_techniques(box_techniques):
    result_techniques = L.check("techniques", box_techniques.value)
    result_techniques
    return (result_techniques,)


@app.cell(hide_code=True)
def hints_techniques():
    L.hints(
        "techniques",
        [
            "`technique` is one name from the list, in lowercase letters, and `text` is the whole text. Which of the two should occur in the other? And what does a capital at the start of the text do to the comparison?",
            "Check by hand with `techniques_named(\"Deep learning for images\", [\"deep learning\"])`: the text starts with a capital D, and still names deep learning. So the check expects `[\"deep learning\"]`.",
            "`        if ___ in ___.lower():`",
        ],
        why="`technique in text.lower()` looks for the technique in the text written in lowercase letters, so \"Machine learning\" at the start of a sentence counts too. In the cases that the check shows first, every text is in lowercase letters, so a function without `.lower()` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_form():
    mo.md(r"""
    ### Exercise 4. Which form fits?

    Use what the agreement of 2003 says about co- and self-regulation.
    """)
    return


@app.cell(hide_code=True)
def choice_form_cell():
    choice_form = L.choice(
        "form",
        question="A made-up country wants rules for AI that decides who gets a welfare benefit. The rights of the people who apply are at stake. Which form fits best?",
        options={
            "self": "A code the benefit offices write for themselves",
            "right": "A binding law, written and enforced by the state",
            "co": "Goals in a law, with the details left to a code of the sector",
            "oecd": "The OECD AI Principles alone, since the governments of many countries already agreed on them",
        },
        correct="right",
        why={
            "right": "Right: the agreement of 2003 rules out co- and self-regulation \"where fundamental rights or important political options are at stake\". Who would check that the offices follow the law?",
            "self": "A code that the offices write for themselves binds no one by law, and they enforce it themselves. Which form can a court enforce, when the rights of applicants are at stake?",
            "co": "Co-regulation leaves the details to the field, and the agreement of 2003 rules it out where fundamental rights are at stake. Which form is left?",
            "oecd": "The OECD AI Principles are a Recommendation, which is not legally binding. What happens when an office ignores a principle?",
        },
    )
    choice_form
    return (choice_form,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [People and machines: what is hard for whom, and what the AI Act forbids](/course/open/soc-people-and-machines?lang=en), you met the risk pyramid of the AI Act; here you saw what kind of rule the Act is: hard law for all sectors, with standards and a code of practice written together with the field. In [Principles and guidelines](/course/open/rai-principles?lang=en), principles had no court behind them; here they got a name, soft law. By your `who_writes`, 4 of the 8 rules come from the state alone, 2 from co-regulation and 2 from self-regulation, and all 3 binding rules come from the state. By your `applies`, 7 of the 8 rules hold in health, since the horizontal rules come on top of the sector's own. By your `techniques_named`, the list of 2021 names 5 of the 6 techniques, the final definition none. In *Regulating by risk: before or after the harm*, you see how a law puts its heaviest rules where the expected harm is largest.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_form, result_applies, result_techniques, result_who_writes):
    L.wrap_up(result_who_writes, result_applies, result_techniques, choice_form)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
