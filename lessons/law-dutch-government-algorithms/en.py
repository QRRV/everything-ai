# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-government-algorithms. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-government-algorithms", "en")
    C = L.checks   # missing, reclaim and to_do, the course-made decisions, parents and requirements, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en) and [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_supervisor():
    quick_supervisor = L.choice(
        "quick-supervisor",
        question="By the draft implementation act of the AI Act, which authority would supervise an AI system that a municipality uses to decide on benefits?",
        options={
            "rdi": "The RDI",
            "right": "The AP, the Dutch Data Protection Authority",
            "afm": "The AFM and DNB",
            "audit": "The Court of Audit, since a municipality is part of the government",
        },
        correct="right",
        why={
            "right": "Right: AI that decides on benefits is a high-risk system of Annex III, and the draft act gives most of Annex III to the AP. Which rules does the municipality itself have to keep when it decides with such a system?",
            "rdi": "The RDI and the ILT would supervise AI in critical infrastructure, such as the power grid, not benefits. Which authority gets most of Annex III? See [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en).",
            "afm": "The AFM and DNB would supervise AI used by financial institutions, such as banks and insurers, and a municipality is not one of them. Which authority gets most of Annex III? See [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en).",
            "audit": "The Court of Audit audits the central government, not municipalities, and it is not a market surveillance authority: it reports to parliament. Which authority gets most of Annex III? See [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en).",
        },
    )
    quick_supervisor
    return (quick_supervisor,)


@app.cell(hide_code=True)
def quick_check_letter():
    quick_letter = L.choice(
        "quick-letter",
        question="A letter says: \"Your benefit stops on 1 March. You can object within six weeks, at the address below.\" What does someone still need, to object well?",
        options={
            "phone": "A phone number",
            "date": "The date of the letter",
            "right": "The reason for the decision",
            "lawyer": "A lawyer, since nobody may object to a government decision without one",
        },
        correct="right",
        why={
            "right": "Right: without the reason, someone cannot tell which fact or which rule to dispute. Which parts does a Dutch decision need by law?",
            "phone": "A phone number helps, but it does not say what to dispute. What does the letter leave out that someone needs to argue against it? See [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en).",
            "date": "The date matters for the six weeks, but it does not say what to dispute. What does the letter leave out that someone needs to argue against it? See [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en).",
            "lawyer": "In the Netherlands, anyone may object to a decision without a lawyer. What does the letter leave out that someone needs to argue against it? See [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en).",
        },
    )
    quick_letter
    return (quick_letter,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    When a Dutch government body decides about you, such as stopping a benefit, refusing a permit or reclaiming a grant, an algorithm often helps, and sometimes it decides on its own. In [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en), you saw what someone needs to contest such a decision, and in [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en), who checks that the rules are kept. This lesson is about the rules themselves: what Dutch administrative law asks of every government decision, whoever or whatever prepares it, and how the Algoritmekader bundles these and other rules for government algorithms. In this lesson, you write a function that finds the missing parts of a decision, a function that reclaims a benefit in proportion to what went wrong, and a function that picks the requirements for a role in a phase of the lifecycle.

    **An everyday example.** A teacher who gives your essay a low grade should be able to say which criteria it missed, and how you can ask for a second look. "The computer said so" does not count as a reason, and neither does a grade you cannot check. A government decision works the same way, with more at stake: money, a home, a permit.
    """)
    return


@app.cell(hide_code=True)
def predict_reclaim():
    guess_reclaim = L.guess(
        "reclaim",
        question="A parent, made up by the course, got 8,000 euros of childcare benefit for a year, and could not show that 400 of the 10,000 euros of childcare costs were paid. Until October 2019, how much did the Dutch Tax Administration reclaim, as a rule? Answer before you read on.",
        options={
            "right": "All 8,000 euros",
            "unpaid": "400 euros",
            "share": "320 euros",
            "nothing": "Nothing, since 400 euros is only a small part of the costs",
        },
        reveal="**All 8,000 euros**: until October 2019, the highest administrative court read the law as all or nothing. A parent who had not paid all the childcare costs lost, in principle, the whole right to the benefit, and the whole advance had to be paid back. Then the court changed course: the Tax Administration may now lower the benefit instead of setting it to zero. In Exercise 2, you compute what a proportional rule would reclaim from this parent: 320 euros.",
    )
    guess_reclaim
    return (guess_reclaim,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The Awb.** The General Administrative Law Act, the Algemene wet bestuursrecht or Awb, an act of 1992, holds the general rules for how Dutch government bodies decide: a municipality, a ministry, the Tax Administration, the education agency DUO. A decision about someone, such as granting a benefit or refusing a permit, must rest on a sound reasoning (Article 3:46), and the reasoning is stated with the decision, together with, where possible, the legal rule it rests on (Article 3:47). The body must prepare the decision with care: it gathers the knowledge it needs of the relevant facts and of the interests at stake (Article 3:2). Where the rule leaves room, it weighs those interests, and the harm to the people concerned may not be out of proportion to the aims of the decision (Article 3:4). Finally, the decision says who can object, within which period and where (Article 3:45); the period is six weeks. The picture shows these five parts.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The principles of good administration.** Duties such as these are general principles of good administration, the algemene beginselen van behoorlijk bestuur, which a court tests every government decision against. Some are written in the Awb: care (Article 3:2), using a power only for the aim it was given for (Article 3:3), proportionality (Article 3:4) and giving reasons (Articles 3:46 and 3:47). Others come from the courts: equality, which treats equal cases equally, legitimate expectations, which holds a government to clear promises it made, and legal certainty. A court can annul a decision that breaks one of them.
        """),
        mo.md(r"""
        **When an algorithm decides.** None of these rules stops applying when software prepares or takes the decision. On 17 May 2017, in a ruling about permits that the calculation program AERIUS had computed, the Administrative Jurisdiction Division of the Council of State, the highest administrative court, saw that someone who wants to dispute the outcome of such a program cannot look inside it. So a body that decides with it must make the choices, data and assumptions behind it public, completely, in time and of its own accord, so that others can contest them with reasons. In August 2018, the advisory division of the Council of State asked to read the duties of care and of giving reasons more strictly as government goes digital. In the childcare benefits scandal, a strict rule did harm at a large scale: until October 2019, a parent who could not show that all costs were paid lost the whole benefit, the rule of all or nothing. In two rulings that month, the court gave the law a less strict reading: the Tax Administration may now lower the benefit, and in special circumstances not reclaim, in whole or in part. A bill to strengthen the safeguards of the Awb, consulted on in 2024, would make proportionality apply even where a law leaves no room, and ask for reasons that people can understand; by the government's answers to questions from parliament of 21 October 2026, it is to go to parliament at the end of 2027. Rules in the Awb for algorithms in particular do not exist yet: in July 2025, the government decided, after a consultation, to study them further, after scholars had proposed a duty to explain in plain language which data and which decision rules a decision used.
        """),
        mo.md(r"""
        **The Algoritmekader.** The Algoritmekader, the algorithm framework, is a website of the Dutch Ministry of the Interior (BZK), made as a tool for governments that use algorithms, AI included. It began in June 2023 as a report, became the Algoritmekader in 2024, and version 2.5 appeared on 24 March 2026. It bundles the requirements that laws such as the AI Act, the GDPR and the Awb set for government algorithms, 62 on the day the course read it, with measures that help to meet them, and tools. It sorts them by topic, such as transparency and human oversight, by role, such as the lawyer and the developer, and by the phase of the lifecycle, numbered 0 to 8, from the responsibilities of the organization and the analysis of the problem to phasing the algorithm out. Two requirements come from the Awb: decide with care, and be able to explain why and how an algorithm leads to a decision. The website says the overview is not complete. Its requirements bind because the laws behind them bind; its measures are advice.
        """),
        mo.md(r"""
        **The data.** `C.DECISIONS` holds five decisions that the course made up, each a dict with the keys `"outcome"`, `"rule"`, `"facts"`, `"reason"` and `"objection"`, and an empty piece of text, `""`, for a part the decision leaves out. `C.PARTS` holds the four parts to check: `["rule", "facts", "reason", "objection"]`. `C.PARENTS` holds five parents that the course made up, each with a childcare benefit for a year, the childcare costs of that year and the part of the costs they can show was paid, all in euros. `C.REQUIREMENTS` holds six requirements in the style of the Algoritmekader, each a dict with the keys `"roles"` and `"phases"`; their roles and phases are the course's choice. `C.ROLES` holds the four roles, and `C.PHASES` the names of the nine phases, from `C.PHASES[0]` to `C.PHASES[8]`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Awb** (General Administrative Law Act) | AH-way-bay | the Dutch act, of 1992, with the general rules for how government bodies decide: a decision rests on a sound reasoning that names the rule and the facts, is prepared with care, does no harm out of proportion, and says how to object | `missing(decision, parts)` |
        | **principles of good administration** | PRIN-suh-pulz uv good ad-min-uh-STRAY-shun | the principles a court tests every government decision against, such as care, giving reasons, proportionality, equality, legitimate expectations and legal certainty; some are written in the Awb, others come from the courts | `reclaim(benefit, costs, paid)` |
        | **Algoritmekader** | al-goh-RIT-muh-kah-der | a website of the Dutch Ministry of the Interior for governments that use algorithms, AI included: the requirements of the law, measures that help to meet them, and tools, by topic, role and phase of the lifecycle | `to_do(requirements, role, phase)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026, mostly in Dutch. The bill to strengthen the Awb is not law, and may still change. The five parts of a decision are the course's simplification: a real decision is judged on the whole of its reasoning, and the room to weigh interests depends on the rule."),
        L.watch_out("The proportional rule of `reclaim` is the course's own. The court did not prescribe a formula in 2019: it said the Tax Administration may lower the benefit instead of setting it to zero, and in special circumstances not reclaim. The requirements in `C.REQUIREMENTS` are made up in the style of the Algoritmekader; for real work, use the website itself."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check a decision of a Dutch government body, made with an algorithm or without:

    1. Does it name the legal rule it rests on? (Article 3:47 of the Awb)
    2. Does it name the facts, and were they gathered with care? (Articles 3:2 and 3:46)
    3. Does it say why these facts lead to this outcome under this rule? (Article 3:46)
    4. If the rule leaves room: were the interests weighed, and is the harm in proportion to the aim? (Article 3:4)
    5. Does it say who can object, where and within which period? (Article 3:45; the period is six weeks)
    6. For the government body itself: which requirements of the Algoritmekader apply to your role, in this phase of the lifecycle?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.vstack([
        mo.md(r"""
        ### Worked example

        The cell takes the stopped benefit from `C.DECISIONS`, shows its outcome, tests its rule and its facts against `""`, and shows `C.PARTS`. Then it works out the share of the costs that the parent of the guess did not pay, and looks at one requirement of `C.REQUIREMENTS`: its roles, whether phase 4 is one of its phases, and the name of that phase in `C.PHASES`. Run the cell.
        """),
    ])
    return


@app.cell
def example_benefit():
    benefit = C.DECISIONS["benefit stopped"]
    print(benefit["outcome"])
    print(benefit["rule"] == "", benefit["facts"] == "")
    print(C.PARTS)
    print((10000 - 9600) / 10000)
    care = C.REQUIREMENTS["decide with care"]
    print(care["roles"], 4 in care["phases"], C.PHASES[4])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `benefit["rule"] == ""` gives `True`: the decision says that the benefit stops, but not by which rule. `benefit["facts"] == ""` gives `False`: it does name a fact, an income of 2,150 euros a month. Without the rule, nobody can tell whether that income is too high. The parent of the guess could not show 400 of 10,000 euros of costs, a share of `0.04`. `care["roles"]` gives a list, and `4 in care["phases"]` asks whether `4` is one of the numbers in the list `care["phases"]`: it is, and `C.PHASES[4]` is `development`. In Exercise 1, `missing` gives the empty parts of a decision; in Exercise 2, `reclaim` gives how much of a benefit goes back by a proportional rule; in Exercise 3, `to_do` gives the requirements for a role in a phase.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What is missing from the decision?

        `missing(decision, parts)` gives a list of the parts that a decision leaves empty. `decision` is a dict like the ones in `C.DECISIONS`, with `""` for a part it leaves out, and `parts` is a list of the parts to check, like `C.PARTS`. The start code goes through each `part` of `parts` with a for-loop, and adds it to the list `gaps` with `append` when the condition holds; after the for-loop, it gives back `gaps`. Replace the `...` with a condition that is `True` when `decision` leaves `part` empty.

        The check calls `missing(C.DECISIONS["grant reclaimed"], C.PARTS)`, which should give `["rule", "facts", "reason", "objection"]`. Then `missing(C.DECISIONS["permit refused"], C.PARTS)`, which should give `[]`. Then more cases, with the stopped benefit and a shorter list of parts among them.
        """),
        L.task("Make the condition of `missing` hold when `decision` leaves `part` empty."),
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
            "`decision[part]` gives what `decision` says for the part `part`, such as its facts, and `\"\"` is an empty piece of text. Which comparison is `True` when the two are the same?",
            "Check by hand with `C.DECISIONS[\"grant reclaimed\"]`: it gives only its outcome, and its rule, facts, reason and objection are all `\"\"`. So the check expects all four parts of `C.PARTS`: `[\"rule\", \"facts\", \"reason\", \"objection\"]`.",
            "`        if decision[___] == ___:`",
        ],
        why="`decision[part] == \"\"` is `True` when the decision leaves empty the part of this round of the for-loop. In the cases that the check shows first, a decision leaves every part empty or none, so `decision[\"rule\"] == \"\"`, which looks at the rule in every round, only shows up as wrong in the other cases, such as the stopped benefit, which names its facts but not its rule.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reclaim():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How much goes back?

        `reclaim(benefit, costs, paid)` gives how much of a childcare benefit a parent pays back, by a proportional rule that the course made up: the same share of the benefit as the share of the costs that was not paid. `benefit` is the benefit for the year in euros, `costs` the childcare costs of the year, and `paid` the part of the costs that the parent can show was paid. The start code gives back `0` when `paid` is `costs` or more, and otherwise works out `unpaid`, the part of the costs that was not paid. Replace the `...` with the share of `benefit` that matches the share of `costs` that is `unpaid`.

        The check calls `reclaim(8000, 10000, 0)`, which should give `8000.0`. Then `reclaim(8000, 10000, 10000)`, which should give `0`. Then more cases, with the parent of the guess among them.
        """),
        L.task("Make `reclaim` give the share of `benefit` that matches the unpaid share of `costs`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reclaim():
    box_reclaim = L.code_box("reclaim", lines=6)
    box_reclaim
    return (box_reclaim,)


@app.cell(hide_code=True)
def check_reclaim(box_reclaim):
    result_reclaim = L.check("reclaim", box_reclaim.value)
    result_reclaim
    return (result_reclaim,)


@app.cell(hide_code=True)
def hints_reclaim():
    L.hints(
        "reclaim",
        [
            "`unpaid` is the part of the costs that was not paid, `costs` all costs, and `benefit` the whole benefit. A share is a part divided by the whole: which share of `benefit` should go back?",
            "Check by hand with `reclaim(8000, 10000, 0)`: nothing was paid, so `unpaid` is all `10000`, the unpaid share is `10000 / 10000`, which is `1.0`, and the whole benefit goes back. So the check expects `8000.0`.",
            "`    return ___ * ___ / ___`",
        ],
        why="`benefit * unpaid / costs` takes the share of the benefit that matches the share of the costs that was not paid. In the cases that the check shows first, the parent paid nothing or everything, so `benefit`, the whole benefit, only shows up as wrong in the other cases, such as the parent of the guess: by the rule of all or nothing of before 2019, 8,000 euros go back, by the proportional rule 320.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_do():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which requirements are yours now?

        `to_do(requirements, role, phase)` gives a list of the requirements that apply to a role in a phase of the lifecycle. `requirements` is a dict like `C.REQUIREMENTS`, with for each requirement a dict with the keys `"roles"`, a list of roles, and `"phases"`, a list of phase numbers. `role` is a role, such as `"lawyer"`, and `phase` a number from 0 to 8. The start code goes through each `name` of `requirements` with a for-loop, takes its dict as `requirement`, and adds `name` to the list `names` with `append` when the condition holds; after the for-loop, it gives back `names`. Replace the `...` with a condition that is `True` when `role` is one of the roles of `requirement` and `phase` one of its phases.

        The check calls `to_do(C.REQUIREMENTS, "project lead", 2)`, which should give `["decide with care", "explain the decision", "assess privacy risks", "human oversight"]`. Then `to_do(C.REQUIREMENTS, "policy", 4)`, which should give `["decide with care", "no discrimination"]`. Then more cases, with the lawyer in phase 1 and a role that no requirement has among them.
        """),
        L.task("Make the condition of `to_do` hold when `role` and `phase` both fit `requirement`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_do():
    box_to_do = L.code_box("to_do", lines=8)
    box_to_do
    return (box_to_do,)


@app.cell(hide_code=True)
def check_to_do(box_to_do):
    result_to_do = L.check("to_do", box_to_do.value)
    result_to_do
    return (result_to_do,)


@app.cell(hide_code=True)
def hints_to_do():
    L.hints(
        "to_do",
        [
            "`requirement[\"roles\"]` gives the list of roles of the requirement, and `requirement[\"phases\"]` its list of phase numbers. `in` asks whether a value is in a list: is `role` in the one list, and `phase` in the other? Both must hold.",
            "Check by hand with `to_do(C.REQUIREMENTS, \"policy\", 4)`: \"decide with care\" has `\"policy\"` among its roles and `4` among its phases, and so has \"no discrimination\"; every other requirement has neither. So the check expects `[\"decide with care\", \"no discrimination\"]`.",
            "`        if ___ in requirement[___] and ___ in requirement[___]:`",
        ],
        why="`role in requirement[\"roles\"] and phase in requirement[\"phases\"]` is `True` only when the role and the phase both fit. In the cases that the check shows first, each requirement fits both or neither, so `or`, or a condition on the role alone, only shows up as wrong in the other cases, such as the lawyer in phase 1, who has nothing to do yet for keeping the records.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Why open up the program?

    In its ruling of 17 May 2017 about the calculation program AERIUS, the Administrative Jurisdiction Division of the Council of State said that a government body that decides with such a program must make the choices, data and assumptions behind it public, completely, in time and of its own accord.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Why did the court ask for that?",
        options={
            "reuse": "So that other government bodies can reuse the program",
            "right": "So that people affected can check the decision and contest it with reasons",
            "source": "Because the GDPR requires every government program to be open source",
            "court": "So that the court itself can run every calculation again, since judges must check each number before a permit can be given",
        },
        correct="right",
        why={
            "right": "Right: someone who wants to dispute a permit cannot look inside the program, and nobody can argue against choices and data they cannot see. Which article of the Awb asks for a sound reasoning?",
            "reuse": "Reuse may be a good idea, but the court was concerned with the people the decision affects. What could they not do while nobody could look inside the program?",
            "source": "The GDPR asks no such thing, and the court did not rest its ruling on it. What could someone who wanted to dispute the permit not do?",
            "court": "Judges do not run every calculation again. The court asked for openness for the parties. What could someone who wanted to dispute the permit not do?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Deciding about people automatically](/course/open/rai-automated-decisions?lang=en), you saw what someone needs to contest a decision; here, you saw that Dutch law asks for it of every government decision, made by a person or an algorithm. In [Who supervises algorithms in the Netherlands](/course/open/law-dutch-supervision?lang=en), you saw who checks the rules; the Awb and the principles of good administration are the rules a court checks a single decision against. Your `missing` found that only one of the five decisions gives every part. By your `reclaim`, the five parents pay back 11,860 euros in all, where all or nothing would take 28,000. By your `to_do`, a developer has something to do in six of the nine phases, as the Algoritmekader sorts its requirements by role and phase. In *Three ways to regulate AI: the EU, the US and China*, you compare the rules of the Netherlands and the EU with those of two other large powers.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_missing, result_reclaim, result_to_do):
    L.wrap_up(result_missing, result_reclaim, result_to_do, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
