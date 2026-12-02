# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-human-rights-frameworks. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-human-rights-frameworks", "en")
    C = L.checks   # justified, covered and trigger, the six measures, the seven activities and the six orders, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_profiling():
    quick_profiling = L.choice(
        "quick-profiling",
        question="By Article 38 of the DSA, what must a very large online platform offer in each of its recommender systems?",
        options={
            "time": "A feed with the newest posts first",
            "consent": "Consent before every recommendation",
            "right": "At least one option that is not based on profiling",
            "search": "Nothing more than a small platform: Article 38 is only about search engines",
        },
        correct="right",
        why={
            "right": "Right: Article 38 asks for at least one option of each recommender system that is not based on profiling, and profiling works with personal data. Which older rights protect personal data?",
            "time": "The DSA does not prescribe a feed by time: it asks for one kind of option. Which one? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "consent": "Article 38 does not ask for consent before each recommendation. Which option does it ask for? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "search": "Article 38 applies to very large online platforms and to very large search engines. What does it ask of them? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
        },
    )
    quick_profiling
    return (quick_profiling,)


@app.cell(hide_code=True)
def quick_check_not_in():
    quick_not_in = L.choice(
        "quick-not-in",
        question="What does this program show?\n\n```python\nsent = [\"early warning\"]\nhours = 80\nprint(\"notification\" not in sent and hours > 72)\n```",
        options={
            "empty": "False, since `sent` is not empty",
            "right": "True, since both parts are `True`",
            "error": "An error",
            "not": "False, since `not` turns the whole line around, `hours > 72` included",
        },
        correct="right",
        why={
            "right": "Right: `\"notification\" not in sent` is `True`, since only the early warning was sent, and `80 > 72` is `True`. In this lesson, a measure needs a law, a legitimate aim and necessity: how many parts does `and` join then?",
            "empty": "`not in` asks whether one value is missing from the list, not whether the list is empty. Is `\"notification\"` in `sent`? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "error": "`not in` works on a list and gives `True` or `False`, without an error. Which value does it give here? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
            "not": "`not in` belongs to `\"notification\"` and `sent` only, and `and` joins the rest. What does each part give? See [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en).",
        },
    )
    quick_not_in
    return (quick_not_in,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en), four EU laws gave duties to platforms, firms and makers. Under those laws lie older rights, which bind states themselves. On 5 February 2020, the court in The Hague ruled that the law behind SyRI, a Dutch system that linked data of many government bodies to look for fraud, breached Article 8 of the European Convention on Human Rights: the right to respect for private life. That convention dates from 1950, long before AI, and courts still apply it to AI. In this lesson, you check whether an interference with private life meets the three conditions of Article 8, whether the new AI treaty of the Council of Europe covers an activity, and which ratification brings that treaty into force.

    **An everyday example.** A shop may look in your bag at the exit only on conditions: a rule at the door that says so, a good reason, such as theft, and no more than that reason needs, a look in the bag and not a search of your coat. A state that watches people with AI has to meet conditions of the same kind.
    """)
    return


@app.cell(hide_code=True)
def predict_glukhin():
    guess_glukhin = L.guess(
        "glukhin",
        question="Nikolay Glukhin held a solo demonstration in the Moscow underground with a life-size cardboard figure of a protester. The police found photos of it online, used facial recognition on them and on the cameras of the underground, and arrested Glukhin on a train; the fine of 20,000 roubles, about 283 euros, was upheld by the Moscow City Court in October 2019. What did the European Court of Human Rights decide on 4 July 2023? Answer before you read on.",
        options={
            "fine": "That the fine was fair, since the demonstration broke Russian rules",
            "late": "Nothing: Russia had stopped being a party to the convention in 2022, so the Court could not rule",
            "speech": "That only the freedom of expression was violated",
            "right": "That Russia violated the rights to private life and to freedom of expression",
        },
        reveal="**That Russia violated the rights to private life and to freedom of expression.** On 4 July 2023, the Court found a violation of Article 8 and of Article 10, the freedom of expression. Processing Glukhin's personal data during a peaceful demonstration, \"which had not caused any danger to public order or safety, had been particularly intrusive.\" Russia stopped being a party to the convention on 16 September 2022, but the facts came before that, so the Court could still rule.",
    )
    guess_glukhin
    return (guess_glukhin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Rights that bind states.** The EU laws you met so far mostly give duties to firms and products. Human rights treaties give duties to states: a state must respect the rights itself, and protect them by law. In Europe, four sources of rights matter for AI. Three come from the Council of Europe, an organization of 46 states that is separate from the EU: the European Convention on Human Rights (ECHR), Convention 108 on personal data, and since 2024 the Framework Convention on AI. The fourth is the EU's own Charter of Fundamental Rights. The picture shows what each one protects, as of 2 December 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The ECHR and Article 8.** The ECHR was signed in Rome on 4 November 1950. By Article 1, "The High Contracting Parties shall secure to everyone within their jurisdiction" the rights of the convention: a state owes them to everyone on its territory, citizens or not. Article 8(1) gives everyone the right to respect for private and family life, home and correspondence. Article 8(2) says when a state may still interfere: "There shall be no interference by a public authority with the exercise of this right" "except such as is in accordance with the law and is necessary in a democratic society", for an aim from a list: "in the interests of national security, public safety or the economic well-being of the country," the prevention of disorder or crime, the protection of health or morals, and the protection of the rights and freedoms of others. So an interference needs three things: a law, an aim from the list, and necessity. The court in The Hague tested SyRI in this way. By Article 34, a person "claiming to be the victim of a violation" can apply to the European Court of Human Rights, on the conditions the convention sets out.
        """),
        mo.md(r"""
        **Convention 108 and 108+.** Convention 108 of the Council of Europe, of 28 January 1981, protects people when their personal data are processed automatically. Its update of 2018, Convention 108+, "includes new provisions on biometric data, algorithmic transparency, enhanced oversight", and states outside the Council of Europe can join it. On 15 May 2026, the Republic of Moldova ratified the protocol that makes the update.
        """),
        mo.md(r"""
        **The EU Charter.** The Charter of Fundamental Rights of the EU dates from 7 December 2000, and "It became legally binding with the coming into force of the Treaty of Lisbon on 1 December 2009." It has 54 articles. Article 7 is about respect for private and family life. Article 8 gives everyone the right to the protection of personal data about them: "Such data must be processed fairly for specified purposes" and "on the basis of the consent of the person concerned or some other legitimate basis laid down by law."; everyone may see the data, and has "the right to have it rectified."; and "Compliance with these rules shall be subject to control by an independent authority." The Charter binds the bodies of the EU, "and to the Member States only when they are implementing Union law." Where it holds a right of the ECHR, the Commission writes: "When the Charter contains rights that stem from this convention, their meaning and scope are the same". A limit to a right "must be provided for by law", and "Subject to the principle of proportionality, limitations may be made only if they are necessary".
        """),
        mo.md(r"""
        **The Framework Convention on AI.** The Committee of Ministers of the Council of Europe adopted the Framework Convention on Artificial Intelligence on 17 May 2024. The 46 member states, the EU and 11 states outside the Council of Europe negotiated it, and the Council of Europe calls it "the first international legally binding treaty addressing artificial intelligence". On 5 September 2024, it opened for signature in Vilnius, and Andorra, Georgia, Iceland, Norway, the Republic of Moldova, San Marino, the United Kingdom, Israel, the United States and the EU signed it; more states followed, such as North Macedonia on 8 May 2026.
        """),
        mo.md(r"""
        **What the treaty covers, and when it starts.** The treaty applies to activities within the lifecycle of AI systems "undertaken by public authorities, or private actors acting on their behalf". For the other private actors, each state says in a declaration how it deals with their risks, "either by applying the principles and obligations set forth in Chapters II to VI of this Convention" or by other measures. So the treaty "does not cover the activities of private actors by default", as Babická and Giacomin of the International Commission of Jurists wrote on 5 November 2024; of the first ten signatories, only Norway had declared that it applies those chapters to private actors. A state need not apply the treaty to the protection of its national security interests, to national defense, or to "research and development activities related to artificial intelligence that are not yet available for use". The treaty enters into force on the first day of the month after three months from the date on which "five signatories, including at least three Council of Europe member states, have ratified it". The European Parliament approved the conclusion on 11 March 2026, and the EU ratified it on 15 May 2026, in Chișinău. On 2 December 2026, no source the course read reports that it is in force.
        """),
        mo.md(r"""
        **The rights in Python.** `C.AIMS` holds the six aims of Article 8(2), shortened: `"national security"`, `"public safety"`, `"economic well-being"`, `"prevention of crime"`, `"health or morals"` and `"rights of others"`. `C.MEASURES` holds six measures of a state made up by the course, each a dictionary with `"name"`, `"law"`, which is `True` when a law provides for the measure, `"aim"`, and `"necessary"`, which is `True` when the measure is necessary in a democratic society. `C.EXCLUDED` is `["national security", "national defense", "research"]`, the fields a state need not apply the AI treaty to. `C.ACTIVITIES` holds seven activities with AI made up by the course, each with `"name"`, `"actor"` and `"field"`; the actor is `"public authority"`, `"contractor"`, a private actor acting on behalf of a public authority, or `"private"`. `C.MEMBER` says for each made-up party whether it is a member state of the Council of Europe: `C.MEMBER["union"]` is `False`, like the EU, and `C.MEMBER["alba"]` is `True`. `C.RUNS` holds six made-up orders of ratifications, each a list of parties.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Framework Convention on Artificial Intelligence** | FRAYM-wurk kun-VEN-shun on ar-tih-FISH-ul in-TEL-ih-jens | the treaty of the Council of Europe of 2024 on AI and human rights, democracy and the rule of law, for public authorities and those acting on their behalf; in force once five signatories, three of them member states, have ratified it | `trigger(ratifications)` |
        | **ECHR** | EE-SEE-AYCH-AR | the European Convention on Human Rights of 1950, the human rights treaty of the Council of Europe; its Article 8 protects private life, and allows an interference only by law, for an aim from a list, and when necessary | `justified(measure)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026: signatures, ratifications and declarations change, and courts read each right in far more detail than a few sentences can. Look up the current text before you rely on it."),
        L.watch_out("The course's checks are simpler than the law. A court weighs necessity case by case, the aims of Article 8 are longer than the words in `C.AIMS`, and the AI treaty lets each state choose how it deals with private actors and with national security."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out which rights apply when AI touches people's private life, as the course simplifies it:

    1. Ask who acts: a public authority, a private actor on its behalf, or a firm on its own.
    2. For a state, check Article 8 of the ECHR: a law provides for the interference, it serves an aim from the list, and it is necessary in a democratic society.
    3. When a member state applies EU law, check the Charter as well: Article 7 for private life, and Article 8 for personal data, with consent or another legitimate basis laid down by law.
    4. For a system that processes personal data, check Convention 108+, which states outside the Council of Europe can join.
    5. Check whether the AI treaty covers the activity, and whether it is in force: five ratifications, three of them by member states.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell shows the aims of Article 8(2), camera, the first measure, the fields the AI treaty leaves out next to triage, the third activity, and the first order of ratifications, with whether the union and alba are member states. Run the cell.
    """)
    return


@app.cell
def example_rights():
    print(C.AIMS)
    print(C.MEASURES[0])
    print(C.EXCLUDED, C.ACTIVITIES[2])
    print(C.RUNS[0], C.MEMBER["union"], C.MEMBER["alba"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Camera, `{'name': 'camera', 'law': True, 'aim': 'public safety', 'necessary': True}`, has a law, an aim from the list and necessity: a justified interference. Triage, `{'name': 'triage', 'actor': 'contractor', 'field': 'health'}`, is run by a contractor on behalf of a public authority, in health, which is not in `['national security', 'national defense', 'research']`: the treaty covers it, with a declaration or without one. In the first order, `['union', 'alba', 'isle', 'brio', 'cora', 'dune']`, the union counts as a ratification and not as a member state, `False`, and alba as both, `True`. In Exercise 1, `justified` says whether a measure meets the three conditions; in Exercise 2, `covered` says whether the AI treaty covers an activity; in Exercise 3, `trigger` gives the party whose ratification brings the treaty into force.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_justified():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Is the interference justified?

        `justified(measure)` says whether the measure `measure` of a state meets the conditions of Article 8(2) of the ECHR, as the course simplifies them: a law provides for it, it serves an aim from the list, and it is necessary in a democratic society. In the box, `AIMS` is given: it is the same as `C.AIMS`. The function first works out `legitimate`, which is `True` when the aim of `measure` is in `AIMS`. Replace the `...` with a condition that is `True` when `measure` has a law, `legitimate` is `True`, and `measure` is necessary.

        The check calls `justified(C.MEASURES[0])`, which should give `True`. Then `justified(C.MEASURES[1])`, which should give `False`. Then `justified(C.MEASURES[2])`, which should give `False`. Then more cases, with score, tracker, faces, and a measure for which nothing holds, among them.
        """),
        L.task("Make `justified` give `True` only when the measure has a law, a legitimate aim and necessity."),
    ])
    return


@app.cell(hide_code=True)
def exercise_justified():
    box_justified = L.code_box("justified", lines=4)
    box_justified
    return (box_justified,)


@app.cell(hide_code=True)
def check_justified(box_justified):
    result_justified = L.check("justified", box_justified.value)
    result_justified
    return (result_justified,)


@app.cell(hide_code=True)
def hints_justified():
    L.hints(
        "justified",
        [
            "`measure` keeps whether a law provides for it under `\"law\"`, and whether it is necessary under `\"necessary\"`, both `True` or `False`, and `legitimate` holds the answer about the aim. Which word joins conditions that must all hold?",
            "Check by hand with `justified(C.MEASURES[1])`: scan serves the prevention of crime, an aim from the list, and is necessary, but no law provides for it. So the check expects `False`.",
            "`    return measure[___] and ___ and measure[___]`",
        ],
        why="`measure[\"law\"] and legitimate and measure[\"necessary\"]` is `True` only when all three conditions hold. In the cases that the check shows first, every measure with a law and a legitimate aim is necessary too, so leaving out the necessity shows up as wrong in the other cases, such as `justified(C.MEASURES[3])`, score.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Does the AI treaty cover it?

        `covered(activity, declared)` says whether the principles and obligations of the AI treaty apply to the activity `activity`, in a state where `declared` is `True` when the state declared that it applies them to private actors, as the course simplifies Article 3. In the box, `EXCLUDED` is given: it is the same as `C.EXCLUDED`. The function gives `False` when the field of `activity` is in `EXCLUDED`. Replace the `...` with a condition that is `True` when the actor of `activity` is not private, or when `declared` is `True`.

        The check calls `covered(C.ACTIVITIES[0], False)`, which should give `True`. Then `covered(C.ACTIVITIES[1], False)`, which should give `False`. Then `covered(C.ACTIVITIES[1], True)`, which should give `True`. Then more cases, with triage, border, drone, lab and loans among them.
        """),
        L.task("Make `covered` give `True` for a public authority or a contractor, and for a private actor in a state that declared it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=5)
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
            "`activity` keeps who acts under `\"actor\"`, and `declared` says whether the state declared that the treaty applies to private actors. Which sign asks whether two values differ, and which word joins two conditions when one of the two is enough?",
            "Check by hand with `covered(C.ACTIVITIES[1], True)`: hiring is done by a private firm, in jobs, which is not in `EXCLUDED`, and the state declared it. So the check expects `True`.",
            "`    return activity[___] != ___ ___ declared`",
        ],
        why="`activity[\"actor\"] != \"private\" or declared` is `True` for a public authority, for a contractor acting on its behalf, and for a private actor in a state that declared it. In the cases that the check shows first, no contractor comes up, so asking for a public authority only shows up as wrong in the other cases, such as `covered(C.ACTIVITIES[2], False)`, triage.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trigger():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which ratification brings it into force?

        `trigger(ratifications)` gives the party whose ratification brings the AI treaty into force, as the course simplifies it: the first party with which five parties have ratified, at least three of them member states of the Council of Europe. When that never happens, it gives `None`. In the box, `MEMBER` is given: it is the same as `C.MEMBER`. The function goes through each `party` of `ratifications` in order, counts the ratifications so far in `total`, and the member states among them in `members`; `MEMBER[party]` is `True` for a member state. Replace the `...` with a condition that is `True` when `total` is at least 5 and `members` at least 3.

        The check calls `trigger(C.RUNS[0])`, which should give `"cora"`. Then `trigger(C.RUNS[1])`, which should give `None`. Then `trigger(C.RUNS[2])`, which should give `"elm"`. Then more cases, with orders where the fifth ratification is not enough, and an empty list, among them.
        """),
        L.task("Make `trigger` give the first party with at least 5 ratifications and at least 3 member states, or `None`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_trigger():
    box_trigger = L.code_box("trigger", lines=11)
    box_trigger
    return (box_trigger,)


@app.cell(hide_code=True)
def check_trigger(box_trigger):
    result_trigger = L.check("trigger", box_trigger.value)
    result_trigger
    return (result_trigger,)


@app.cell(hide_code=True)
def hints_trigger():
    L.hints(
        "trigger",
        [
            "`total` counts the ratifications so far, and `members` the member states among them. Which sign asks whether a number is at least another, and which word joins two conditions that must both hold?",
            "Check by hand with `trigger(C.RUNS[1])`: the union, alba and brio make three ratifications, two of them by member states, and the list ends there. So the check expects `None`.",
            "`        if ___ >= 5 ___ members >= ___:`",
        ],
        why="`total >= 5 and members >= 3` stops at the first party with which both counts are high enough. In the cases that the check shows first, the fifth ratification brings three member states or never comes, so counting the ratifications only shows up as wrong in the other cases, such as `trigger(C.RUNS[3])`, where the fifth ratification, elm, brings only two member states.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A fraud check with a model

    A household that a city picked for a fraud check asks what its rights are.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A city picks households for a fraud check with a model that combines data on water use, debts and addresses. No law says which data the model may use, and nobody outside the city may see how it picks. A household that was picked asks what the ECHR offers. What do you answer?",
        options={
            "right": "The household can go to court on Article 8 of the ECHR, as people did against SyRI in 2020",
            "old": "Nothing: the ECHR dates from 1950 and does not know AI",
            "treaty": "Only a complaint under the AI treaty, which is in force since 2024",
            "gdpr": "Nothing yet: human rights only bind the EU itself, so the household first has to wait for a ruling under the GDPR",
        },
        correct="right",
        why={
            "right": "Right: the check is an interference with private life by a public authority, and without a law that says how it works, it fails the first condition of Article 8(2). Which two conditions would a court look at next?",
            "old": "Article 8 protects private life whatever the technique: the court in The Hague applied it to SyRI in 2020. Which conditions does Article 8(2) set?",
            "treaty": "The AI treaty was signed in 2024, but on 2 December 2026 no source the course read reports that it is in force. Which older treaty already protects private life?",
            "gdpr": "The ECHR binds the states of the Council of Europe, and a household can rely on it before a court. Which article protects private life?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act](/course/open/law-eu-digital-rulebook?lang=en), four EU laws gave duties to platforms, firms and makers; here, the rights under those laws bind states, and the EU itself. By your `justified`, camera and tracker meet the three conditions of Article 8(2): scan lacks a law, profile a legitimate aim, and score and faces the necessity. By your `covered`, the AI treaty covers benefits and triage in every state, hiring and loans only with a declaration, and border, drone and lab never. By your `trigger`, cora, elm, fjord and gale bring the treaty into force, and the second and the last order never get there. In *Dark patterns, nudges and manipulation*, you see how a design can steer a choice, and when steering becomes manipulation.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_justified, result_trigger):
    L.wrap_up(result_justified, result_covered, result_trigger, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
