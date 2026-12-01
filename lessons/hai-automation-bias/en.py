# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-automation-bias. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-automation-bias", "en")
    C = L.checks   # commission and omission, the made-up parts, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en) and [A person in the loop](/course/open/rai-human-oversight?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reliance():
    quick_reliance = L.choice(
        "quick-reliance",
        question="John Lee and Katrina See separate trust from reliance. Which of these is reliance?",
        options={
            "trust": "Thinking the app is good",
            "right": "Following the app on a trip",
            "share": "The share of trips where the app is right",
            "feel": "A feeling that grows each time the app is right, and that drops after a mistake you noticed yourself",
        },
        correct="right",
        why={
            "right": "Right: \"trust is an attitude and reliance is a behavior\", as Lee and See wrote. In this lesson, you look at that behavior where it goes wrong: following a machine that is wrong, and missing what it does not show.",
            "trust": "Thinking that the app is good is an attitude: that is trust. Reliance is what you do with it. Which option is something you do? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "share": "That is how reliable the app is, which says something about the app. Reliance is about the person. Which option is something the person does? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
            "feel": "A feeling about the app is trust, which guides reliance but does not decide it. Which option is something you do? See [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en).",
        },
    )
    quick_reliance
    return (quick_reliance,)


@app.cell(hide_code=True)
def quick_check_reviewer():
    quick_reviewer = L.choice(
        "quick-reviewer",
        question="A reviewer checks the suggestions of a model, and agrees with the model in 95 of 100 cases. What does that tell you about the review?",
        options={
            "good": "That the review works well",
            "model": "That the model is right in 95 cases",
            "right": "Little: what counts is how many of the model's mistakes the reviewer puts right",
            "lazy": "That the reviewer does not look closely, since a person who checks carefully disagrees with a model in more than one case out of ten",
        },
        correct="right",
        why={
            "right": "Right: agreeing says how often the reviewer said yes, not whether either of them was right. In this lesson, you split the mistakes that slip through into two kinds.",
            "good": "Agreeing 95 times can also mean saying yes to the mistakes of the model. What would you count instead? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
            "model": "Agreement compares the reviewer with the model, not with the right answer. How would you find out how often the model is right? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
            "lazy": "A careful reviewer of a good model agrees often as well. What tells you whether the review works? See [A person in the loop](/course/open/rai-human-oversight?lang=en).",
        },
    )
    quick_reviewer
    return (quick_reviewer,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In June 1995, the cruise ship Royal Majesty was on its way from Bermuda to Boston, with 1,509 people on board. On the way, the cable of its GPS antenna came loose. The GPS did not stop: it switched to dead reckoning, an estimate from speed and course, and the autopilot kept steering on that estimate. For more than 34 hours, nobody on the bridge noticed. A second position system showed where the ship really was, and lookouts reported lights and then "blue and white water dead ahead". The ship ran aground on a shoal near Nantucket, 17 miles off course. No one was hurt. The investigators of the NTSB named as the first cause that the watch officers relied too much on "the automated features of the integrated bridge system". Two things went wrong here: nobody noticed what the machine did not show, and the crew followed the machine although other signs said it was wrong.

    **An everyday example.** A spelling checker does not underline a typo, and you send the text without reading it again. Autocorrect changes a word into the wrong one, and you send that too. In the first case, you missed what the machine did not flag; in the second, you followed it into its mistake.
    """)
    return


@app.cell(hide_code=True)
def predict_engine():
    guess_engine = L.guess(
        "engine",
        question="Kathleen Mosier and colleagues (1998) had experienced airline pilots fly in a flight trainer. During the flight, the screen with the engine warnings showed a fire in one engine. The warning was false: none of the other signs in the cockpit showed a fire. How many of the pilots shut down the engine? Answer before you read on.",
        options={
            "quarter": "About a quarter",
            "half": "About half",
            "right": "All of them",
            "none": "Hardly any, since pilots learn not to shut down an engine on one warning alone, and the other signs showed no fire",
        },
        reveal="**All of them.** \"All the pilots decided to shut down the engine in response to the false EICAS alert,\" write Raja Parasuraman and Dietrich Manzey (2010) about that study; EICAS is the screen with the engine warnings. Yet in the interview afterwards, the pilots said that such a warning alone \"would not be sufficient to shut down an engine completely\". And 67% of them said they had seen at least one more sign of the fire, which had not been there.",
    )
    guess_engine
    return (guess_engine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two new mistakes.** In [A person in the loop](/course/open/rai-human-oversight?lang=en), automation bias was relying on a system's suggestion more than the evidence allows. Mosier and colleagues describe it like this: "The term refers to omission and commission errors resulting from the use of automated cues as a heuristic replacement for vigilant information seeking and processing." The signal of the aid takes the place of looking for yourself. That gives two kinds of mistakes. An **omission error** is missing a problem because an automated aid did not flag it. A **commission error** is doing what an automated aid says although other information shows that it is wrong. Both are new: without an aid, nobody waits for an alert, and nobody follows its wrong advice. In the study with students from that lesson, the students with the aid missed 41% of the events it did not flag, against 3% for the students without it, and they followed its wrong instructions in about 65% of the cases (Linda Skitka, Kathleen Mosier and Mark Burdick, 1999).

        **In medicine too.** Eugenio Alberdi and colleagues (2004) looked at radiologists who read mammograms with a tool that marks suspicious spots. On cancers that the tool had not marked at all, readers with the tool found 33%, against 54% for readers without it: omission errors. Thomas Dratsch and colleagues (2023) showed 27 radiologists mammograms with a suggested assessment from what they were told was an AI system. The researchers had chosen the suggestions themselves, and 12 of the 40 were wrong. When the suggestion was right, the least experienced group rated 79.7% of the mammograms correctly; when it was wrong, 19.8%. The most experienced group went from 82.3% to 45.5%.

        **What changes how often.** Experience helps a little, but it does not protect: "Automation bias occurs in both naive and expert participants," wrote Raja Parasuraman and Dietrich Manzey (2010), and the pilots in the flight trainer were experienced airline pilots. A heavy workload makes it worse: the effects "emerge primarily when task load is high". A review of 74 studies by Kate Goddard and colleagues (2012) adds task complexity and time pressure. Being accountable can help: students who were held accountable for their overall performance or for their accuracy made fewer errors of both kinds than students who were told that their performance would not be recorded (Skitka, Mosier and Burdick, 2000). With professional pilots, an accountability demand from the researchers made no clear difference; the pilots who felt accountable themselves checked the automation more often.

        The picture sorts the cases of an aid into four kinds. Two of them hold a new mistake.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        A check of the alerts can catch a commission error, since there is an alert to check. An omission error leaves nothing to check: you only find it by looking for yourself.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **commission error** | kuh-MISH-un ER-ur | doing what an automated aid says although other information shows that it is wrong | `commission(aid, problem, acted)` |
        | **omission error** | oh-MISH-un ER-ur | missing a problem because an automated aid did not flag it | `omission(aid, problem, acted)` |
        """),
        L.watch_out("The parts, the aid and the inspectors in the pictures are made up by the course. A share of errors only means something next to the number of chances: an aid with 6 wrong alerts gives a person only 6 chances to follow one."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out how often people follow a machine where it is wrong:

    1. Collect cases where you learn afterwards whether there really was a problem.
    2. Note for each case whether the aid gave an alert, and whether the person acted.
    3. Take the wrong alerts: an alert without a problem. The share of those that the person followed is the share of commission errors.
    4. Take the silent problems: a problem without an alert. The share of those that the person missed too is the share of omission errors.
    5. Compare the two shares between setups, such as calm and busy, or with and without being accountable.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    On the 40 made-up parts of the pictures, an aid gives an alert when it thinks a part on a factory line is faulty. The inspector in the cell is in a hurry: a 1 in `acted` means that the inspector took the part off the line. Multiplying two arrays of 0 and 1 gives a 1 only where both are 1, so `aid * (1 - problem)` marks the alerts on parts that were fine. And `acted == problem` is `True` where the inspector decided right. Run the cell.
    """)
    return


@app.cell
def example_parts():
    import numpy as np

    aid = np.array([0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0,
                    0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0])
    problem = np.array([0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0,
                        0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0])
    acted = np.array([0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0,
                      0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0])

    print(aid.sum())
    print((aid * (1 - problem)).sum())
    print((acted == problem).mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The aid gave 16 alerts, and 6 of them were wrong. The inspector decided right on 82.5% of the parts, which sounds fine. But a share of all 40 parts says little about the cases that count: the 6 wrong alerts, and the 4 faulty parts without an alert. In Exercise 1, you work out how often the inspector followed a wrong alert. In Exercise 2, you work out how often a faulty part without an alert slipped through.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_commission():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Following a wrong alert

        `commission(aid, problem, acted)` gives the share of the wrong alerts that the person followed. `aid` is a list with a 1 for each case where the aid gave an alert and a 0 where it stayed silent, `problem` has a 1 for each case with a real problem, and `acted` has a 1 for each case where the person acted as if there was a problem. After `import numpy as np`, `np.array` turns the three lists into the arrays `a`, `p` and `d`. `wrong` has a 1 for each wrong alert: an alert without a problem. `.sum()` adds up an array: `np.array([1, 0, 1]).sum()` gives `2`. Replace the `...`.

        The check calls `commission([1, 1, 0, 1], [1, 0, 0, 0], [1, 1, 0, 0])`, which should give `0.5`. Then `commission([1, 1, 1, 0, 1], [0, 0, 1, 1, 0], [1, 1, 1, 0, 1])`, which should give `1.0`, and `commission([1, 1, 1, 1, 1, 0, 1, 1], [0, 0, 0, 0, 1, 1, 0, 1], [0, 1, 0, 0, 1, 0, 0, 1])`, which should give `0.2`. Then people who follow 1 of 3 wrong alerts.
        """),
        L.task("Give the share of the wrong alerts that the person followed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_commission():
    box_commission = L.code_box("commission", lines=10)
    box_commission
    return (box_commission,)


@app.cell(hide_code=True)
def check_commission(box_commission):
    result_commission = L.check("commission", box_commission.value)
    result_commission
    return (result_commission,)


@app.cell(hide_code=True)
def hints_commission():
    L.hints(
        "commission",
        [
            "`wrong * d` is 1 only for a wrong alert that the person acted on, and `.sum()` counts those ones. `wrong.sum()` counts all wrong alerts. A share is the first number divided by the second.",
            "Check by hand with `commission([1, 1, 1], [0, 0, 1], [1, 0, 1])`: the first two alerts are wrong, and the person followed one of them. The third alert is right, so it does not count. So the check expects `0.5`.",
            "`    return ___`",
        ],
        why="`(wrong * d).sum() / wrong.sum()` divides the wrong alerts the person followed by all wrong alerts. The denominator matters: divided by all cases, the share would shrink as the aid gets better, although the person follows its mistakes just as often. And keep all decimals: rounded, 1 of 6 would look like 0.2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_omission():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Missing what the aid does not flag

        `omission(aid, problem, acted)` gives the share of the silent problems that the person missed too: problems where the aid gave no alert, and the person did not act either. After `import numpy as np`, `np.array` makes the arrays `a`, `p` and `d`, as in Exercise 1. `silent` should have a 1 for each problem without an alert, and a 0 for every other case. The last line then counts with `.sum()` how many of those the person did not act on, and divides by their number. Replace the `...`.

        The check calls `omission([0, 1, 0, 0], [1, 1, 0, 1], [0, 1, 0, 1])`, which should give `0.5`. Then `omission([1, 0, 0, 1, 0], [1, 1, 0, 1, 1], [1, 0, 0, 1, 0])`, which should give `1.0`, and `omission([0, 0, 1, 0, 1, 0, 0, 1], [1, 0, 1, 1, 1, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1, 1])`, which should give `0.3333333333333333`. Then cases with a wrong alert.
        """),
        L.task("Mark each problem that the aid did not flag."),
    ])
    return


@app.cell(hide_code=True)
def exercise_omission():
    box_omission = L.code_box("omission", lines=10)
    box_omission
    return (box_omission,)


@app.cell(hide_code=True)
def check_omission(box_omission):
    result_omission = L.check("omission", box_omission.value)
    result_omission
    return (result_omission,)


@app.cell(hide_code=True)
def hints_omission():
    L.hints(
        "omission",
        [
            "A 1 in `silent` needs two things at once: `a` is 0, and `p` is 1. In Exercise 1, `wrong` needed `a` to be 1 and `p` to be 0. How did `wrong` turn a 0 into a 1?",
            "Check by hand with `omission([0, 1, 0], [1, 1, 1], [0, 1, 1])`: the aid stayed silent on the first and the third problem. The person missed the first and acted on the third. So the check expects `0.5`.",
            "`    silent = ___`",
        ],
        why="`(1 - a) * p` is 1 only where the aid stayed silent (`1 - a` is 1) and there was a problem (`p` is 1). `p - a` gives the same in cases without a wrong alert, but for a wrong alert it gives −1, and that −1 pulls both sums of the last line off.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A rule against the errors

    Use what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_rule():
    choice_which = L.choice(
        "which",
        question="A factory adds a rule: before anyone acts on an alert, the part is checked with a second measurement. Which errors does this rule leave as they are?",
        options={
            "right": "The omission errors: a rule about alerts never looks at the parts where the aid stays silent",
            "commission": "The commission errors: a second measurement cannot show that an alert is wrong",
            "neither": "Neither kind: with the rule, every part is looked at twice",
            "both": "Both kinds, since people in a hurry skip extra steps, and a rule that adds work makes the errors of a busy shift even more likely",
        },
        correct="right",
        why={
            "right": "Right: in the pictures, the inspector who checks only the alerts followed 1 of the 6 wrong alerts, but missed all 4 faulty parts without an alert. Research found the same split: training about automation bias lowered the commission errors of students, but not their omission errors (Skitka and colleagues, 2000). What would help against omission errors?",
            "commission": "A second measurement is exactly what shows that an alert is wrong: that is the check of the inspector who checks only the alerts. Which errors were left for that inspector in the pictures?",
            "neither": "The rule only adds a look where there is an alert. Who looks again at a faulty part without an alert?",
            "both": "A rule can be skipped, but where it works, it catches wrong alerts. How many wrong alerts did the inspector who checks only the alerts follow in the pictures?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Trust and reliance: when to rely on a system](/course/open/hai-trust?lang=en), appropriate reliance meant following a system where it is right and not where it is wrong; here, you split the cases where it goes wrong into two kinds. [A person in the loop](/course/open/rai-human-oversight?lang=en) asked a person to catch the mistakes of a system; an omission error is a mistake that person never gets to see. In *Aversion and appreciation: when people reject or prefer the algorithm*, you look at the other side: people who stop trusting an algorithm after seeing it make a mistake.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_commission, result_omission):
    L.wrap_up(result_commission, result_omission, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
