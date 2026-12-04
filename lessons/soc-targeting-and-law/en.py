# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-targeting-and-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-targeting-and-law", "en")
    C = L.checks   # review, wrong_share and checked, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en) and [Bayes' rule](/course/open/prob-bayes?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_consensus():
    quick_consensus = L.choice(
        "quick-consensus",
        question="Under consensus, 152 states vote for a proposal and 4 vote against it. What does `passes(152, 4, \"consensus\")` give?",
        options={
            "true": "`True`",
            "share": "`0.97`",
            "right": "`False`: the 4 states against block it",
            "large": "`True`, as `passes` under `\"consensus\"` asks for a large majority, and 152 of the 156 votes cast are in favor, far more than two thirds",
        },
        correct="right",
        why={
            "right": "Right: under consensus, a proposal passes only when nobody objects, and 4 states do. What would `passes(152, 4, \"two-thirds\")` give?",
            "true": "`True` is what a majority or two thirds would give. Under consensus, how many states may object? See [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en).",
            "share": "`passes` gives `True` or `False`, and not a share of the votes. Which of the two? See [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en).",
            "large": "Consensus does not count votes: one state against is enough to block. What do 4 states against do? See [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en).",
        },
    )
    quick_consensus
    return (quick_consensus,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="A test finds a rare illness in 90% of the people who have it, and gives a false alarm for 5% of the people who do not. One in a hundred people has the illness. What does `bayes(0.01, 0.9, 0.05)` give?",
        options={
            "hit": "`0.9`",
            "right": "`0.1538`: most positive tests are false alarms",
            "joint": "`0.009`",
            "rest": "`0.95`, as `bayes` gives the chance that a positive test is right, which is one minus the share of false alarms of 5%",
        },
        correct="right",
        why={
            "right": "Right: a share of 0.009 of all people has the illness and tests positive, and 0.0495 tests positive without it, so 0.009 of the 0.0585 who test positive have it. What would `bayes(0.1, 0.9, 0.05)` give?",
            "hit": "`0.9` is P(B | A), how likely a positive test is with the illness. Is that how likely the illness is after a positive test? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "joint": "`0.009` is the share of all people who have the illness and test positive. What do you still divide it by? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "rest": "One minus the false alarms leaves out how rare the illness is. What does the prior of 0.01 do? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en), you asked who stays in control of a weapon that chooses and attacks targets by itself. In [Bayes' rule](/course/open/prob-bayes?lang=en), you saw that a positive test for a rare illness is often a false alarm. This lesson brings the two together for AI that does not use force itself, but suggests: systems that help armed forces sort through large amounts of information, while people decide. The laws of war set rules for every attack, whatever tool helps to prepare it. What do those rules ask, who checks that a new system can be used within them, and what happens when a system makes many suggestions and people have little time to check them? Then you work it out yourself: which review a system needs, how many of the marks of a made-up system are wrong, and how many marks a team can check with care.

    **An everyday example.** Your bank blocks a card payment, as its system flags it as possible fraud. Most such flags turn out to be fine: someone at the bank checks, or you confirm the payment yourself. What would happen if the bank had far more flags than people to check them?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_wrong = L.guess(
        "wrong-share",
        question="A made-up decision support system looks at 1000 objects, and 20 of them are military objectives. It marks 90% of the military objectives, and by mistake 5% of the other objects. Of all its marks, what share is wrong? Answer before you read on.",
        options={
            "few": "About 5%",
            "right": "About 73%",
            "tenth": "About 10%",
            "none": "Hardly any, as a system that finds 90% of the military objectives makes few mistakes, and 5% of false alarms is a small share",
        },
        reveal="**About 73%.** The system marks 18 of the 20 military objectives, and 5% of the 980 other objects: 49 objects. Of its 67 marks, 49 are wrong. When military objectives are rare among the objects, even a small share of false alarms gives many wrong marks. Below, you see what the laws of war ask, and why each mark needs a careful check by a person.",
    )
    guess_wrong
    return (guess_wrong,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The laws of war.** **International humanitarian law**, also called the laws of war, is the set of rules for how the parties to an armed conflict may fight, to limit the harm it does. Much of it is in the four Geneva Conventions of 1949 and their Additional Protocols. Additional Protocol I, of 8 June 1977, holds three rules that apply to every attack, whatever tool helps to prepare it. Distinction: Article 48 says that "the Parties to the conflict shall at all times distinguish between the civilian population and combatants", and that attacks may be directed only at military objectives. Proportionality: Article 51 forbids an attack that may be expected to cause harm to civilians and civilian objects that is "excessive in relation to the concrete and direct military advantage anticipated." Precautions: Article 57 says that "constant care must be taken to spare the civilian population, civilians and civilian objects".

        **A review of each new weapon.** Article 36 of the same Protocol asks each state to determine whether a new weapon, means or method of warfare can be used within the law. In the words of the ICRC, the International Committee of the Red Cross, a state must ensure that the new weapons, means or methods "that it studies, develops, acquires or adopts comply with the rules of international humanitarian law." The Protocol does not say how: "It is up to each State to set up its own review mechanism." In 2011, the ICRC wrote that "only a few countries are known to have set up formal review mechanisms for new weapons." Where no rule of a treaty fits, there is still the Martens clause, which first appeared in the Hague Convention (II) of 1899. In a wide reading, it means that what a treaty does not forbid is not allowed for that reason alone; but as Rupert Ticehurst wrote in 1997, lawyers do not agree on how to read the clause.

        **AI that suggests.** Not every military AI system is a weapon. An **AI decision support system** is an AI system that gives people assessments, recommendations or predictions to help them decide, while the decision stays with people. The ICRC writes that such systems "may offer benefits in certain circumstances". In 2024, Wen Zhou of the ICRC and Anna Rosalie Greipl of the Geneva Academy described what they give: "complex assessment and nuanced outputs", such as recommendations and predictions, to help people decide. They also named the risks: "unforeseen errors", "problematic biases", and that people find it hard to see "how and why" a system gives an output. One risk is automation bias, "the tendency of humans to over-trust machine-generated recommendations or outputs", in the words of the ICRC. Then a person can become a "human rubber stamp" who approves what the system suggests. The ICRC warns that "These systems can amplify the speed and scale of errors and risk unintended escalation". Zhou and Greipl wrote that "states should consider conducting legal reviews of all AI DSS that form part of military decisions to use force". In October 2026, the ICRC made 16 preliminary recommendations, such as "ensuring meaningful human engagement and the ability to challenge AI outputs", and wrote: "These recommendations emphasize the importance of preserving human judgment and control."

        **A company and its employees.** In 2018, Google worked on Project Maven, a project of the Department of Defense of the United States to analyze video from drones with AI. In April 2018, "about 4,000 Google employees signed a letter" against the work, with the line "Google should not be in the business of war." About a dozen employees resigned. On 1 June 2018, Google told its employees that it would not extend the contract, and on 7 June it published principles that ruled out technologies that "cause or directly facilitate injury to people." In February 2025, Google removed that part, titled "applications we will not pursue", from its principles; the new principles speak of "widely accepted principles of international law and human rights." The rules of a company can change; the laws of war bind states.

        **False alarms and the base rate.** A decision support system that marks objects for a closer look makes mistakes, as every model does. How many of its marks are wrong depends on more than its share of false alarms: it depends just as much on the base rate, the prior of Bayes' rule: how rare the military objectives are among the objects it looks at. When the base rate is low, even a small share of false alarms gives many wrong marks. A system that did well in tests where half of the objects were military objectives can be wrong far more often where they are rare.

        **Time to check.** A person who checks a mark with care needs time: to understand why the system made it, to compare it with other information, and to ask whether the rules above are met. When a system makes more marks than people can check in the time they have, either some marks get no careful check, or each check gets less time. Both make a human rubber stamp more likely.

        **What states agreed.** In February 2023, the Netherlands held the first summit on Responsible AI in the Military Domain, REAIM, in The Hague; "South Korea was the co-host." There, 57 states signed a "joint call to action on the responsible development, deployment and use of artificial intelligence (AI)."; China and the United States both endorsed it. On the same day, the United States announced a Political Declaration on Responsible Military Use of Artificial Intelligence and Autonomy; by 27 November 2024, 58 states had signed it. In September 2024, at the summit in Seoul, "About 60 countries including the United States endorsed a 'blueprint for action'"; China did not. In December 2024, the General Assembly of the United Nations adopted resolution 79/239 on AI in the military domain, a proposal of the Netherlands and South Korea, by 159 votes to 2, with 5 abstentions. In February 2026, at the third summit in A Coruña in Spain, "Only 35 countries out of 85 attending" endorsed its Pathways to Action, about 41%, and neither China nor the United States did. None of these texts binds a state.

        **What it means.** When a state or a company says that people decide and that the AI only supports them, four questions help: was the system reviewed before use, and by whom; how often is it wrong where it is used, and not only in tests; do the people who decide have the time and the information to check each suggestion and to say no; and who answers for a wrong decision?

        **From law to code.** `review(new, changed, supports)` gives which review a system needs: `"Article 36"` for a weapon, means or method that is new or was changed, `"advised"` for an AI system that takes part in decisions to use force, as the ICRC advises, and `"none"` otherwise. `wrong_share(base, hit, false_alarm)` gives, with Bayes' rule, the share of the marks of a system that are wrong. `checked(marks, people, hours, needed)` gives how many marks a team can check with care in the time it has.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the three rules of Additional Protocol I and the review of Article 36. In the middle, the made-up system of the guess as a bar of its 67 marks: 18 right and 49 wrong. At the bottom, what states agreed on military AI from 2023 to 2026.

        **The data in code.** `C.KINDS` holds the eight kinds of system, each as a list of `new`, `changed` and `supports`, such as `[False, False, True]`. `C.SETTINGS` holds six made-up decision support systems, each as a list of the base rate, the share of the military objectives the system marks, and the share of the other objects it marks by mistake, such as `[0.02, 0.9, 0.05]`. `C.DAYS` holds five made-up days, each as a list of the marks of a system, the people who check them, their hours, and the seconds a careful check of one mark takes, such as `[1000, 2, 8, 120]`. `C.review`, `C.wrong_share` and `C.checked` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **international humanitarian law** | in-ter-NASH-uh-nul hyoo-man-ih-TAIR-ee-un LAW | the rules for how the parties to an armed conflict may fight, such as distinction, proportionality and precautions; also called the laws of war | `C.review` |
        | **AI decision support system** | AY-EYE dih-SIZH-un suh-PORT SIS-tum | an AI system that gives people assessments, recommendations or predictions to help them decide, while the decision stays with people | `C.wrong_share` |
        """),
        L.watch_out("This lesson is not legal advice. It gives the rules of the laws of war in short, and leaves out much of what lawyers weigh."),
        L.watch_out("A person who approves each suggestion is not yet a check: the person also needs the time, the information and the power to say no."),
        L.watch_out("A share of false alarms says little by itself: how many marks are wrong also depends on how rare the military objectives are."),
        L.watch_out("The texts that states agreed on in The Hague, Seoul and A Coruña, and the resolutions of the General Assembly, bind no state."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge whether an AI decision support system can be used within the laws of war:

        1. Find out what the system does: does it only suggest, or does it decide?
        2. Ask whether it had a legal review under Article 36, or the review the ICRC advises, and who carried it out.
        3. Ask how often it is wrong where it is used, and how rare what it looks for is there.
        4. Count how many suggestions it makes, and how much time people have to check each one.
        5. Check that people have the information and the power to say no, and that they are trained on automation bias.
        6. Ask who answers for a wrong decision.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Which review does a new system need that takes part in decisions to use force, and which one a system that is not new and not changed, and takes part in such decisions? What share of the marks of the system of the guess is wrong, and how many of 1000 marks can 2 people check in 8 hours, at 120 seconds a mark? The cell shows `C.review` of `True`, `False` and `True`, and of `False`, `False` and `True`, `C.wrong_share` of the system of the guess, rounded to four decimals, and `C.checked` of that day. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.review(True, False, True))
    print(C.review(False, False, True))
    print(round(C.wrong_share(0.02, 0.9, 0.05), 4))
    print(C.checked(1000, 2, 8, 120))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `Article 36`: a new system needs a review under Article 36, even when it takes part in decisions to use force, as the first `if` comes first. `advised`: a system that is not new and not changed, and takes part in decisions to use force, gets the review the ICRC advises. `0.7313`: as in the guess, 49 of the 67 marks are wrong. `480`: 2 people in 8 hours have 57,600 seconds, enough for 480 careful checks of 120 seconds, so 520 of the 1000 marks get none. In Exercise 1, you write `review`; in Exercise 2, `wrong_share`; and in Exercise 3, `checked`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_review():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which review?

        `review(new, changed, supports)` gives which review a system needs. `new` is `True` when the system is a new weapon, means or method of warfare that a state studies, develops, acquires or adopts; `changed` is `True` when a state changed a system that it already had; and `supports` is `True` when it is an AI system that takes part in decisions to use force. In this lesson, a changed system counts as new, as a change can make a system act differently from the one that was reviewed. The test after the first `if` should hold for a system that is new, and for one that was changed; then the function gives `"Article 36"`. Otherwise `if supports:` gives `"advised"`, and the last line gives `"none"`. Replace the `...` with that test: `or` holds when one of its two sides holds.

        The check calls `review(True, False, False)`, which should give `"Article 36"`. Then `review(False, False, True)`, which should give `"advised"`. Then the other kinds, with a changed system such as `review(False, True, False)` among them.
        """),
        L.task("Make the test after the first `if` hold for a system that is `new`, and for a system that was `changed`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_review():
    box_review = L.code_box("review", lines=7)
    box_review
    return (box_review,)


@app.cell(hide_code=True)
def check_review(box_review):
    result_review = L.check("review", box_review.value)
    result_review
    return (result_review,)


@app.cell(hide_code=True)
def hints_review():
    L.hints(
        "review",
        [
            "The test should hold for a system that is `new`, and just as well for a system that was `changed`. Join the two with `or`, which holds when one of its sides holds. Is one of the two enough?",
            "Check by hand: `review(True, False, False)` is a new system, so it should give `\"Article 36\"`. A hidden case is `review(False, True, False)`: a system that a state changed, so it needs a new review and should give `\"Article 36\"` too.",
            "`    if new or ___:`",
        ],
        why="`new or changed` holds for a new system, for a changed one, or for both; each by itself calls for a review under Article 36.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wrong_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many marks are wrong?

        `wrong_share(base, hit, false_alarm)` gives, with Bayes' rule, the share of the marks of a decision support system that are wrong. `base` is the base rate, the share of the objects that are military objectives; `hit` is the share of the military objectives that the system marks; and `false_alarm` is the share of the other objects that it marks by mistake. `right` is the share of all objects that are military objectives and get a mark. `wrong` should be the share of all objects that are not military objectives and still get a mark. The last line divides the wrong marks by all the marks. Replace the `...` with `wrong`: how big is the share of the other objects, and how often does the system mark one of them?

        The check calls `wrong_share(0.5, 0.9, 0.2)`, which should give about `0.1818`. Then `wrong_share(0.5, 0.6, 0.3)`, about `0.3333`. Then more systems, with rare military objectives such as `wrong_share(0.02, 0.9, 0.05)` among them.
        """),
        L.task("Make `wrong` the share of all objects that are not military objectives and get a mark by mistake."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wrong_share():
    box_wrong_share = L.code_box("wrong_share", lines=5)
    box_wrong_share
    return (box_wrong_share,)


@app.cell(hide_code=True)
def check_wrong_share(box_wrong_share):
    result_wrong_share = L.check("wrong_share", box_wrong_share.value)
    result_wrong_share
    return (result_wrong_share,)


@app.cell(hide_code=True)
def hints_wrong_share():
    L.hints(
        "wrong_share",
        [
            "`wrong` should count the objects that are not military objectives and get a mark. Their share of all objects is one minus `base`, and the system marks a share `false_alarm` of them. Multiply the two: how do you write one minus `base` in Python?",
            "Check by hand: in `wrong_share(0.5, 0.9, 0.2)`, half of the objects are military objectives, so `right` is 0.45 and `wrong` is 0.2 times 0.5, which is 0.1; it gives 0.1 over 0.55, about `0.1818`. A hidden case is `wrong_share(0.02, 0.9, 0.05)`: `right` is 0.018 and `wrong` is 0.05 times 0.98, which is 0.049, so it should give about `0.7313`.",
            "`    wrong = false_alarm * (___)`",
        ],
        why="`false_alarm * (1 - base)` is the share of all objects that are not military objectives and still get a mark: the false alarms among the other objects.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_checked():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Time to check

        `checked(marks, people, hours, needed)` gives how many marks of a system get a careful check by people in one day. `marks` is how many marks the system makes, `people` how many people check them, `hours` how many hours each of them works, and `needed` how many seconds a careful check of one mark takes. `capacity` is how many careful checks fit in the time of the team: `//` divides and rounds down to a whole number. A team cannot check more marks than there are, and not more than its `capacity`. Replace the `...` with that number: `min` gives the smallest of its values.

        The check calls `checked(1000, 2, 8, 120)`, which should give `480`. Then `checked(300, 1, 4, 60)`, which should give `240`. Then more days, with fewer marks than time such as `checked(100, 2, 8, 120)` among them.
        """),
        L.task("Make the function give the number of marks that get a careful check: at most `marks`, and at most `capacity`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_checked():
    box_checked = L.code_box("checked", lines=4)
    box_checked
    return (box_checked,)


@app.cell(hide_code=True)
def check_checked(box_checked):
    result_checked = L.check("checked", box_checked.value)
    result_checked
    return (result_checked,)


@app.cell(hide_code=True)
def hints_checked():
    L.hints(
        "checked",
        [
            "The team can check no more marks than there are, `marks`, and no more than fit in its time, `capacity`. `min` gives the smallest of its values: which two values do you give it?",
            "Check by hand: in `checked(1000, 2, 8, 120)`, 2 people in 8 hours have 57,600 seconds, enough for 480 checks, fewer than the 1000 marks, so it should give `480`. A hidden case is `checked(100, 2, 8, 120)`: there is time for 480 checks, and only 100 marks, so it should give `100`.",
            "`    return min(___, capacity)`",
        ],
        why="`min(marks, capacity)` is the smaller of the marks and the checks that fit in the time: a team cannot check more marks than there are, or more than its time allows.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. People decide

    A state says that its AI decision support system meets the laws of war: the system only suggests, and a person approves each suggestion before anything happens.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What should you ask before you believe that?",
        options={
            "tests": "Whether the system did well in its tests",
            "approve": "Nothing: a person who approves each suggestion is in the loop, so the laws of war are met",
            "right": "Whether the system had a legal review, how often it is wrong where it is used, and whether the people who approve have the time and the information to check each suggestion and to say no",
            "tool": "Nothing, as the laws of war apply only to weapons that use force by themselves, and a system that only suggests is not a weapon, so no rule of Additional Protocol I and no review under Article 36 applies to it or to the way it is used",
        },
        correct="right",
        why={
            "right": "Right: a person who approves is only a check when the system was reviewed, when its mistakes are known, and when the person can judge and refuse. How could the state show that?",
            "tests": "Good tests say how the system did where it was tested, and not how often it is wrong where it is used, where military objectives may be rarer. What does a lower base rate do to the share of wrong marks?",
            "approve": "A person who approves many suggestions without the time to check them can become a human rubber stamp. Is that a decision?",
            "tool": "Distinction, proportionality and precautions apply to every attack, whatever tool helps to prepare it, and the ICRC advises a legal review of AI decision support systems as well. Who must apply those rules?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Autonomous weapons and meaningful human control](/course/open/soc-autonomous-weapons?lang=en), you asked who stays in control of a weapon that chooses and attacks targets by itself. In [Bayes' rule](/course/open/prob-bayes?lang=en), you saw that a positive test for a rare illness is often a false alarm. Here, you saw what the laws of war ask of every attack, and what that means for AI that only suggests. Your `review` showed that of the eight kinds of system, six need a review under Article 36, one gets the review the ICRC advises, and one needs none. Your `wrong_share` showed that the rarer the military objectives, the more of the marks are wrong: about 18% when half of the objects are military objectives, and 73% at a base rate of 0.02. And your `checked` showed that on the first day, 520 of the 1000 marks get no careful check, and on the last day 80 of the 2000. Next on the route of this domain comes *Surveillance and face recognition*: AI that watches people in public spaces, and the rules for it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_checked, result_review, result_wrong_share):
    L.wrap_up(result_review, result_wrong_share, result_checked, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
