# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ce-marking. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ce-marking", "en")
    C = L.checks   # presumed, who_checks and next_step, the requirements, standards, areas, steps and systems, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_when():
    quick_when = L.choice(
        "quick-when",
        question="One law says that a system must pass a check before it may be sold. Another says that a company pays for the damage that its system causes. Which of the two acts ex ante?",
        options={
            "after": "The duty to pay for the damage",
            "right": "The check before the system may be sold",
            "both": "Both, since each one deters",
            "neither": "Neither of the two, since only a ban on a whole kind of use counts as a rule before the harm",
        },
        correct="right",
        why={
            "right": "Right: the check acts before any harm, while the duty to pay acts after it. Who should carry out such a check?",
            "after": "The duty to pay acts after the harm has happened, so it acts ex post. Which of the two acts before? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "both": "Both can deter, but only one of the two acts before the harm. Which one? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "neither": "A ban is one kind of rule before the harm, and a check before the market is another. Which of the two in the question acts before? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
        },
    )
    quick_when
    return (quick_when,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="A use of AI has two harms: one with probability 0.1 and severity 20, and one with probability 0.01 and severity 50. What is its expected harm?",
        options={
            "right": "2.5: 0.1 × 20 plus 0.01 × 50",
            "seventy": "70: 20 plus 50",
            "chances": "0.11: 0.1 plus 0.01",
            "matrix": "It cannot be computed without a risk matrix that puts the use in a box",
        },
        correct="right",
        why={
            "right": "Right: 0.1 × 20 = 2 and 0.01 × 50 = 0.5, together 2.5. Would a use like that need checks before it reaches the market?",
            "seventy": "70 adds up the severities and leaves out how likely each harm is. What is each severity times its probability, added up? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "chances": "0.11 adds up the probabilities and leaves out how bad each harm is. What is each severity times its probability, added up? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "matrix": "A risk matrix only sorts risks into rough boxes, and the expected harm is a sum you can compute. What is each severity times its probability? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Before a high-risk AI system may be sold in the EU, someone must check that it meets the requirements of the AI Act, and the system must carry two letters: CE. Who does that check, what it rests on, and what the two letters promise decide how much the rules for high-risk systems protect people in practice. The AI Act takes the route of EU product law here, the route that toys and medical devices take too: its Annex I lists the EU laws on both. Once you know that route, you can read what a CE marking on an AI system says, and what it does not say.

    **An everyday example.** Suppose a rule says that a shelf must hold 30 kilograms. The rule says what, not how. A standard can then say how: which wood, how thick, how many screws. A carpenter who follows the standard does not have to prove the 30 kilograms from scratch; one who builds the shelf another way has to show that it holds. EU product law works like this, and so does the AI Act for high-risk systems.
    """)
    return


@app.cell(hide_code=True)
def predict_bodies():
    guess_bodies = L.guess(
        "bodies",
        question="The AI Act lists eight areas of high-risk uses, such as education, hiring and policing. In how many of the eight must an outside organization check a system before it reaches the market, at least in some cases? Answer before you read on.",
        options={
            "all": "All eight",
            "half": "About half of them",
            "right": "Only one of the eight",
            "none": "None, since the AI Act leaves all checks to the courts after a harm has happened",
        },
        reveal="**Only one: biometrics.** For uses in biometrics, an outside organization checks the system unless its provider followed harmonized standards in full. For the seven other areas, Article 43 says that providers follow \"the conformity assessment procedure based on internal control\", \"which does not provide for the involvement of a notified body.\" The provider then checks its own system. In Exercise 2, you write this rule.",
    )
    guess_bodies
    return (guess_bodies,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **One template for products.** EU law for products follows one template. The European Commission writes: "Adopted in 2008, the new legislative framework aims to improve the internal market for goods", and "It also clarifies the use of CE marking and creates a toolbox of measures for use in product legislation." One of its acts, Decision 768/2008, is "a template for future product harmonisation legislation". The **New Legislative Framework** is the EU's standard approach to product safety laws; the law sets essential requirements, harmonized standards fill in the details, products are checked in a conformity assessment and then get a CE marking. The law says what a product must achieve, not how. For high-risk AI systems, the essential requirements are in Articles 9 to 15 of the AI Act. In the course's short names: risks (a system to manage them), data, documentation (the technical documentation), logs (keeping records), information (for those who use the system at work), oversight (by people), and robustness (with accuracy and cybersecurity).
        """),
        mo.md(r"""
        **Standards that say how.** A **harmonized standard** is a European standard written at the request of the European Commission; a product that follows it is presumed to meet the matching legal requirements. For the AI Act, the European standards bodies CEN and CENELEC write them, in a joint committee for AI, JTC 21. Such a standard "is created following a request from the European Commission", and its reference "must be published in the Official Journal of the European Union (OJEU)." Article 40(1) of the AI Act says that a high-risk system that conforms to such standards, "the references of which have been published in the Official Journal of the European Union", "shall be presumed to be in conformity with the requirements set out in Section 2 of this Chapter", "to the extent that those standards cover those requirements or obligations." So the presumption holds requirement by requirement, and only through a standard whose reference is cited. Following a standard stays a choice: "The use of these standards remains voluntary." A provider who builds a system another way has to show itself that the system meets the requirement. In Exercise 1, `presumed(requirement, standards)` says whether a requirement is presumed met through the standards that a provider followed.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Who checks.** A **conformity assessment** is the check, before a high-risk AI system goes on the market, that it meets all requirements of the AI Act; for most systems the provider does it itself, for some a notified body. Article 3(20) calls it "the process of demonstrating whether the requirements set out in Chapter III, Section 2" "relating to a high-risk AI system have been fulfilled". A **notified body** is an independent organization, approved by a member state and reported to the European Commission, that carries out conformity assessments as a third party, through "testing, certification and inspection" (Article 3(21)). Article 43 says who checks. For uses in biometrics, a provider who followed harmonized standards in full may choose between internal control, by the provider itself, and a check "with the involvement of a notified body"; a provider who followed them only in part, or found none, needs the notified body. For the seven other areas on the AI Act's list, such as education, hiring and credit, providers follow internal control, "which does not provide for the involvement of a notified body." Under internal control, "The provider verifies that the established quality management system is in compliance with the requirements of Article 17", and examines the technical documentation (Annex VI). For AI in a product that has its own EU law, such as a toy or a medical device, the provider follows the check "as required in accordance with the relevant Union harmonisation legislation" (Article 43(3)). A system that changes after its assessment, in a way its provider did not plan in advance, needs a new one (Article 43(4)). In Exercise 2, `who_checks(area, standards_in_full)` gives who must carry out the check in an area of use.
        """),
        mo.md(r"""
        **A claim, then the letters.** Before the system goes on the market, Article 16 asks its provider to "ensure that the high-risk AI system undergoes the relevant conformity assessment procedure", to "draw up an EU declaration of conformity", and to "affix the CE marking". Article 47: "By drawing up the EU declaration of conformity, the provider shall assume responsibility" for meeting the requirements, and the provider keeps the declaration "for 10 years" for the national authorities. A **CE marking** is the CE logo on a product, by which the maker declares that it meets the EU's requirements; high-risk AI systems need it before they may be sold or used in the EU. Article 3(24) defines it as "a marking by which a provider indicates that an AI system is in conformity with the requirements". It "shall be affixed visibly, legibly and indelibly", and "Where applicable, the CE marking shall be followed by the identification number of the notified body" (Article 48). So the two letters are a claim by the provider, with a number after them only when a notified body took part. The steps come in an order: the documentation, the assessment that examines it, the declaration that takes responsibility for the result, and only then the marking. In Exercise 3, `next_step(steps, done)` gives the step that a provider must take next.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **New Legislative Framework** | NOO LEJ-is-lay-tiv FRAYM-wurk | the EU's standard approach to product safety laws; the law sets essential requirements, harmonized standards fill in the details, products are checked in a conformity assessment and then get a CE marking | `C.STEPS` |
        | **harmonized standard** | HAR-muh-nyzd STAN-derd | a European standard written at the request of the European Commission; a product that follows it is presumed to meet the matching legal requirements | `presumed(requirement, standards)` |
        | **conformity assessment** | kun-FOR-mi-tee uh-SES-muhnt | the check, before a high-risk AI system goes on the market, that it meets all requirements of the AI Act; for most systems the provider does it itself, for some a notified body | `who_checks(area, standards_in_full)` |
        | **notified body** | NOH-ti-fyd BOD-ee | an independent organization, approved by a member state and reported to the European Commission, that carries out conformity assessments as a third party | `"notified body"` |
        | **CE marking** | SEE-EE MAR-king | the CE logo on a product, by which the maker declares that it meets the EU's requirements; high-risk AI systems need it before they may be sold or used in the EU | `"CE marking"` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 1 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. After those changes, the rules for high-risk systems apply from 2 December 2027 for the areas on the AI Act's list, and from 2 August 2028 for AI in products such as toys and medical devices. Laws like these change, so check the text that applies on the day you need it. The short names of the requirements and the areas, the three standards, the steps and the four systems are made up by the course, and the steps leave out others, such as the registration of a system in an EU database."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find what a high-risk system needs before it may go on the EU market:

    1. Look up the essential requirements that apply: for a high-risk AI system, Articles 9 to 15 of the AI Act.
    2. For each requirement, look for a harmonized standard whose reference is cited in the Official Journal. Follow it, and the requirement is presumed met; show each other requirement another way.
    3. Find who must carry out the conformity assessment: the provider itself, a notified body, or the check of the product's own EU law.
    4. Draw up the EU declaration of conformity, and only then affix the CE marking, with the number of the notified body if one took part.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.STANDARDS` is a list of three made-up standards that a provider followed. Each is a list `[name, cited, covers]`: its name, whether its reference is cited in the Official Journal, and the requirements it covers. `C.REQUIREMENTS` holds the course's short names of the seven requirements. Run the cell.
    """)
    return


@app.cell
def example_standards():
    for name, cited, covers in C.STANDARDS:
        print(name, cited, covers)
    print(C.REQUIREMENTS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Standard A is cited and covers risks, so a system that follows it is presumed to meet the requirement on risks; B does the same for data and logs. Standard C covers oversight and robustness, but its reference is not cited, so following it gives no presumption. For oversight and robustness, the provider has to show it another way, as for documentation and information, which no standard covers. That makes 3 of the 7 requirements presumed met. In Exercise 1, you write this rule, in Exercise 2, you find who checks, and in Exercise 3, you find the next step on the way to the CE marking.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_presumed():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Presumed to comply

        `presumed(requirement, standards)` says whether a requirement is presumed met. `requirement` is a short name such as `"logs"`, and `standards` is a list like `C.STANDARDS`, with one `[name, cited, covers]` for each standard that the provider followed: `name` is the name of the standard, `cited` is `True` when its reference is cited, and `covers` is the list of requirements it covers. The loop goes through the standards with `for name, cited, covers in standards:`. As soon as one standard gives the presumption, `return True` ends the function; when none does, it ends with `return False`. A standard gives the presumption when its reference is cited and it covers the requirement; `requirement in covers` is `True` when the requirement is in the list `covers`. Replace the `...` with that condition.

        The check calls `presumed("logs", [["B", True, ["data", "logs"]]])`, which should give `True`. Then `presumed("oversight", [["A", True, ["risks"]]])`, which should give `False`, and `presumed("data", [["A", True, ["risks"]], ["B", True, ["data", "logs"]]])`, which should give `True`. Then more cases, with the seven requirements of the picture and standards that are not cited among them.
        """),
        L.task("Say yes only for a cited standard that covers the requirement."),
    ])
    return


@app.cell(hide_code=True)
def exercise_presumed():
    box_presumed = L.code_box("presumed", lines=6)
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
            "`cited` is `True` or `False`, and `requirement in covers` says whether the standard covers the requirement. Which word joins two conditions that must both hold?",
            "Check by hand with `presumed(\"oversight\", [[\"C\", False, [\"oversight\", \"robustness\"]]])`: standard C covers oversight, but its reference is not cited. So the check expects `False`.",
            "`        if ___ and ___ in ___:`",
        ],
        why="`cited and requirement in covers` holds only when both hold, so a covered requirement with a standard that is not cited gives no presumption. In the cases that the check shows first, every standard is cited, so a function that leaves out `cited` only shows up as wrong in the other cases, such as standard C.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_who():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who checks

        `who_checks(area, standards_in_full)` gives who must carry out the conformity assessment of a high-risk system. `area` is one of the course's short names of the eight areas, such as `"biometrics"` or `"education"`, and `standards_in_full` is `True` when the provider followed harmonized standards in full. The function returns `"notified body"` when the condition holds, and `"provider"` otherwise: then the provider may check the system itself. The course leaves out the Commission's own common specifications, which count here as standards do. `not` turns `True` into `False`, and `False` into `True`. Replace the `...` with a condition: the area is biometrics, and the standards were not followed in full.

        The check calls `who_checks("employment", False)`, which should give `"provider"`. Then `who_checks("biometrics", False)`, which should give `"notified body"`, and `who_checks("education", True)`, which should give `"provider"`. Then more cases, with all eight areas with and without standards in full, biometrics with standards in full among them.
        """),
        L.task("Ask for a notified body only for biometrics without standards followed in full."),
    ])
    return


@app.cell(hide_code=True)
def exercise_who():
    box_who = L.code_box("who_checks", lines=5)
    box_who
    return (box_who,)


@app.cell(hide_code=True)
def check_who(box_who):
    result_who = L.check("who_checks", box_who.value)
    result_who
    return (result_who,)


@app.cell(hide_code=True)
def hints_who():
    L.hints(
        "who_checks",
        [
            "`area` is a string, and `standards_in_full` is `True` or `False`. Compare `area` with the string `\"biometrics\"` using `==`, and turn `standards_in_full` around with `not`. Which word joins the two?",
            "Check by hand with `who_checks(\"biometrics\", True)`: the provider followed harmonized standards in full, so no notified body is required. So the check expects `\"provider\"`.",
            "`    if area == ___ and not ___:`",
        ],
        why="`area == \"biometrics\" and not standards_in_full` only asks for a notified body when both hold. In the cases that the check shows first, biometrics only comes without standards in full, so `area == \"biometrics\"` alone only shows up as wrong in the other cases, such as biometrics with standards in full.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_next():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The next step

        `next_step(steps, done)` gives the step that a provider must take next. `steps` is a list like `C.STEPS`, with the steps in their order: `["documentation", "assessment", "declaration", "CE marking"]`. `done` is the list of steps that the provider took, in the order taken. A step only counts in its own place: the step at place `k` of `done` must be the step at place `k` of `steps`. The loop goes through the places with `for k in range(len(steps)):`, where `range(len(steps))` counts 0, 1, 2 and so on up to the last place. `k >= len(done)` holds when place `k` of `done` is still empty; it stands before `or`, so that Python only looks at the item at place `k` of `done` when that place exists. The function returns `steps[k]`, the first step that is missing or out of place, and `"market"` when every step is in its place. `!=` means "is not equal to". Replace the `...` with a condition: the step at place `k` of `done` is not the step at place `k` of `steps`.

        The check calls `next_step(["documentation", "assessment", "declaration", "CE marking"], [])`, which should give `"documentation"`. Then `next_step(["documentation", "assessment", "declaration", "CE marking"], ["documentation", "assessment"])`, which should give `"declaration"`, and `next_step(["documentation", "assessment", "declaration", "CE marking"], ["documentation", "assessment", "declaration", "CE marking"])`, which should give `"market"`. Then more cases, with the four systems of the picture and steps taken in the wrong order among them.
        """),
        L.task("Give the first step that is not in its place."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next():
    box_next = L.code_box("next_step", lines=6)
    box_next
    return (box_next,)


@app.cell(hide_code=True)
def check_next(box_next):
    result_next = L.check("next_step", box_next.value)
    result_next
    return (result_next,)


@app.cell(hide_code=True)
def hints_next():
    L.hints(
        "next_step",
        [
            "`done[k]` is the step taken at place `k`, and `steps[k]` the step that belongs there; `k >= len(done)` already takes care of an empty place. Which comparison holds when the two steps differ?",
            "Check by hand with `next_step([\"documentation\", \"assessment\", \"declaration\", \"CE marking\"], [\"documentation\", \"assessment\", \"CE marking\", \"declaration\"])`: places 0 and 1 hold the right steps, but place 2 holds the CE marking instead of the declaration. So the check expects `\"declaration\"`.",
            "`        if k >= len(done) or ___[k] != ___[k]:`",
        ],
        why="`done[k] != steps[k]` finds the first place where the step taken differs from the step that belongs there, so a step taken too early does not count. In the cases that the check shows first, the steps taken are the first ones, in order, so `steps[k] not in done` only shows up as wrong in the other cases, such as the loan checker, which put the CE marking on before the declaration.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_meaning():
    mo.md(r"""
    ### Exercise 4. What the two letters say

    Use what Articles 3, 43 and 48 say.
    """)
    return


@app.cell(hide_code=True)
def choice_meaning_cell():
    choice_meaning = L.choice(
        "meaning",
        question="A made-up tool that sorts CVs for hiring is sold with the CE marking, and no number after it. What do the two letters tell you?",
        options={
            "lab": "An independent lab tested the tool",
            "right": "Its provider claims that it meets the requirements",
            "eu": "The tool was made in the EU",
            "approved": "The European Commission approved the tool after its own staff tested it",
        },
        correct="right",
        why={
            "right": "Right: by Article 3(24), the CE marking is \"a marking by which a provider indicates that an AI system is in conformity with the requirements\", and with no number after it, no notified body took part, as for every hiring tool. Who answers for the claim if it turns out to be false?",
            "lab": "With no number after the letters, no notified body took part: for hiring, the provider checks its own system. Whose claim are the two letters?",
            "eu": "The CE marking says nothing about where a product was made: it indicates that the product is in conformity with the requirements (Article 3(24)). Who makes that claim?",
            "approved": "The Commission does not test each system: for hiring, the provider carries out the check itself, by internal control. Whose claim are the two letters?",
        },
    )
    choice_meaning
    return (choice_meaning,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en), you saw that rules can act before the harm; here you saw how the AI Act's rules before the market work, through standards, a conformity assessment, a declaration and a marking. By your `presumed`, 3 of the 7 requirements are presumed met through the made-up standards, while standard C, which is not cited, gives no presumption. By your `who_checks`, a notified body is needed in 1 of the 16 cases: biometrics without standards in full. By your `next_step`, only the benefits checker may go on the market, and the loan checker still has to draw up its declaration. In *Too early or too late: the Collingridge dilemma and sandboxes*, you see why the timing of rules like these is hard.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_meaning, result_next, result_presumed, result_who):
    L.wrap_up(result_presumed, result_who, result_next, choice_meaning)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
