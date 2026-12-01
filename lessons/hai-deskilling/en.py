# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-deskilling. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-deskilling", "en")
    C = L.checks   # drop and skill, the made-up endoscopists and the skill model, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_omission():
    quick_omission = L.choice(
        "quick-omission",
        question="An inspector lets a faulty part through because the automated aid gave no alert for it. Which error is that?",
        options={
            "commission": "A commission error: following a wrong alert",
            "right": "An omission error: missing what the aid did not flag",
            "alert": "A wrong alert",
            "neither": "Neither, since the aid made the mistake, and a mistake of the aid is not an error of the person",
        },
        correct="right",
        why={
            "right": "Right: an omission error is missing a problem because an automated aid did not flag it. It happens while the aid is there. In this lesson, you look at a cost that comes later: after an aid has done a task for a long time, people can get worse at doing it themselves.",
            "commission": "A commission error is doing what an automated aid says although other information shows that it is wrong. Here, the aid said nothing. Which error is missing what the aid did not flag? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
            "alert": "A wrong alert is an alert without a problem, and here there was no alert at all. What did the inspector miss, and why? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
            "neither": "The aid missed the faulty part, but the inspector let it through: relying on the silence of the aid is an error of the person. What is it called? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
        },
    )
    quick_omission
    return (quick_omission,)


@app.cell(hide_code=True)
def quick_check_load():
    quick_load = L.choice(
        "quick-load",
        question="When did automation bias show up most, according to Raja Parasuraman and Dietrich Manzey (2010)?",
        options={
            "calm": "In a calm shift",
            "novice": "Only with people new to the task",
            "right": "When the workload is high",
            "accountable": "When people know that they will have to account for each of their decisions afterwards",
        },
        correct="right",
        why={
            "right": "Right: the effects \"emerge primarily when task load is high\", wrote Parasuraman and Manzey. A system that takes work off people changes something else too, as this lesson shows: how often they still do the work themselves.",
            "calm": "In a calm shift, people have time to check the aid for themselves. When did the effects show up most? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
            "novice": "\"Automation bias occurs in both naive and expert participants,\" wrote Parasuraman and Manzey: experience does not protect. When did it show up most? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
            "accountable": "Being held accountable made students make fewer errors of both kinds, not more. When did the effects show up most? See [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en).",
        },
    )
    quick_load
    return (quick_load,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    At four endoscopy centers in Poland, doctors began to use an AI system that marks polyps during a colonoscopy, an examination of the large intestine with a camera. Budzyń and colleagues (2025) looked at the colonoscopies that 19 experienced endoscopists, each with over 2,000 colonoscopies behind them, did without the AI in the 3 months before it came in and in the 3 months after. Before, the endoscopists found at least one adenoma, a growth that can turn into cancer, in 28.4% of those colonoscopies: 226 of 795. After, in 22.4%: 145 of 648. "Continuous exposure to AI might reduce the ADR of standard non-AI assisted colonoscopy," the authors write; the ADR, the adenoma detection rate, is the share of colonoscopies with at least one adenoma found. The study is observational, so other changes may play a part, and the authors call it a study "designed to generate hypotheses rather than to provide definitive conclusions". Their advice: "Clinicians should be aware that while AI can boost detection rates, prolonged reliance may subtly affect their performance". In [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en), people made mistakes while the aid was there; here, the cost shows up when it is not.

    **An everyday example.** You let a navigation app guide every drive. One day the battery of your phone is empty, in a part of town you have driven through many times, and you find that you do not know the way. Louisa Dahmani and Véronique Bohbot (2020) tested 50 drivers and found that "people with greater lifetime GPS experience have worse spatial memory during self-guided navigation". Their study shows a link, not a cause.
    """)
    return


@app.cell(hide_code=True)
def predict_exam():
    guess_exam = L.guess(
        "exam",
        question="Hamsa Bastani and colleagues (2025) had nearly a thousand high school students practice math, some with GPT-4 as a helper and some without. With the plain version of the AI, grades on the practice problems went up by 48%. Then came an exam without any AI. How did the students who had practiced with that AI do on the exam, compared with students who never had AI? Answer before you read on.",
        options={
            "better": "About 48% better, as in practice",
            "same": "About the same",
            "right": "About 17% worse",
            "solutions": "Better, since practicing with an AI that solves the problems shows the students many worked solutions",
        },
        reveal="**About 17% worse.** Once the AI was taken away, \"students actually perform worse than those who never had access (17% reduction in grades for GPT Base)\", write Bastani and colleagues. Without guardrails, they write, students tried to use the AI as a \"crutch\". A second version, GPT Tutor, came with \"prompts designed to safeguard learning\": it was built to guide students with hints instead of giving the answers. With it, grades on the practice problems went up even more, by 127%, and on the exam, the students who had used it did about as well as the students who never had AI: \"These negative learning effects are largely mitigated by the safeguards in GPT Tutor.\"",
    )
    guess_exam
    return (guess_exam,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Use it or lose it.** Lisanne Bainbridge (1983) wrote about the ironies of automation: "Unfortunately, physical skills deteriorate when they are not used, particularly the refinements of gain and timing. This means that a formerly experienced operator who has been monitoring an automated process may now be an inexperienced one." Knowledge fades in the same way: "efficient retrieval of knowledge from longterm memory depends on frequency of use". And the person is needed most on the rare day the system fails, so the better the system, the less practice it leaves: "Perhaps the final irony is that it is the most successful automated systems, with rare need for manual intervention, which may need the greatest investment in human operator training." That is **deskilling**: losing a skill because an AI system now does the work, so that people can no longer do it well themselves or notice when the system is wrong.

        **In the cockpit.** Stephen Casner and colleagues (2014) had 16 airline pilots fly a Boeing 747-400 simulator. Flying by hand held up: "We found pilots' instrument scanning and manual control skills to be mostly intact, even when pilots reported that they were infrequently practiced." The thinking part of flying held up worse. When the pilots had to keep track of where the plane was without a map display, decide which navigation steps came next, or recognize a failing instrument, "we observed more frequent and significant problems". When the airspeed indicator gave wrong readings, 15 of the 16 pilots followed it until the stall warning went off. Pilots whose minds wandered more while the automation flew had more of these problems. The study tested each pilot once, so it shows a link with practice and attention, not a decline over the years. A year earlier, the Federal Aviation Administration (FAA) had warned airlines: "continuous use of autoflight systems could lead to degradation of the pilot's ability to quickly recover the aircraft from an undesired state."

        **Designs that keep the skill.** The FAA asked airlines to make sure "there are appropriate opportunities for pilots to exercise manual flying skills", for example when the workload is low. For colonoscopy, a group of doctors and researchers from Rotterdam and Delft proposed, in a letter about the study, "scheduling deliberate AI-off practice" and "auditing with-AI and without-AI performance as separate indicators". A system can also teach instead of doing the work, as GPT Tutor did with its hints. Krzysztof Gajos and Lena Mamykina (2022) saw the same with decisions about food. When people got the recommendation of an AI with an explanation, "they made better decisions than they did when they received no such help, but they did not learn." When they got only the explanation and had to decide for themselves: "This condition led to both more accurate decisions and learning gains."

        The picture follows a made-up skill through the three phases.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The skill climbs while the person does the task by hand, then slides toward a floor while the system does it: the part that stays. On the day the system fails, the skill is low, just when it is needed.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **deskilling** | dee-SKIL-ing | losing a skill because an AI system now does the work, so that people can no longer do it well themselves or notice when the system is wrong | `drop(before, after)` |
        """),
        L.watch_out("The four endoscopists, their colonoscopies and the skill model in the pictures are made up by the course. A real skill does not follow one simple formula, and a drop in a rate after a system comes in can have other causes too, such as other patients."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether people lose a skill to a system, and to keep it:

    1. Measure how well people do the task without the system, before it comes in.
    2. Measure it again without the system, some time after it came in, on cases like the first ones.
    3. Compare rates, not counts: the number of cases can differ between the two periods.
    4. Keep tracking the results with and without the system separately, so that a drop without it does not hide behind the help of the system.
    5. Plan regular work without the system, or let the system give hints instead of answers.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The study of Budzyń and colleagues gives counts: before the AI came in, 226 of 795 colonoscopies without AI had an adenoma found, and after, 145 of 648. Dividing turns each count into a rate, and `round(x, 3)` rounds a number `x` to 3 decimals. Run the cell.
    """)
    return


@app.cell
def example_rates():
    before = 226 / 795
    after = 145 / 648
    print(round(before, 3), round(after, 3))
    print(round(before - after, 2))
    print(round(1 - after / before, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The rate dropped from 0.284 to 0.224: by 0.06, or 6 percentage points, which is about a fifth of the rate before (0.21). The number of colonoscopies with a find fell by 81, from 226 to 145, but that number says less: there were also 147 fewer colonoscopies without AI after the AI came in, since many were now done with it. With the AI, the rate after was 25.3%: still below the 28.4% from before, without it. Compare rates, not counts. In Exercise 1, you work out the drop in the rate from a list per colonoscopy. In Exercise 2, you follow a made-up skill that slides while a system does the work, and climbs back with practice.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_drop():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How much did the rate drop?

        `drop(before, after)` gives how much the detection rate dropped: the share of colonoscopies with a find before, minus that share after. `before` has a 1 for each colonoscopy before the AI came in where the endoscopist found an adenoma, and a 0 for each one without; `after` has the same for the colonoscopies without AI after it came in. The two lists can have different lengths. After `import numpy as np`, `np.array` turns them into the arrays `b` and `a`. `.mean()` gives the average of an array: `np.array([1, 0, 0, 0]).mean()` gives `0.25`, the share of 1s. Replace the `...`.

        The check calls `drop([1, 0, 1, 0], [1, 0, 0, 0])`, which should give `0.25`. Then `drop([1, 1, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0])`, which should give `0.125`, and `drop([0, 1, 0, 0], [1, 1, 0, 0])`, which should give `-0.25`. Then periods with fewer colonoscopies after than before.
        """),
        L.task("Give how much the share of colonoscopies with a find dropped."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drop():
    box_drop = L.code_box("drop", lines=8)
    box_drop
    return (box_drop,)


@app.cell(hide_code=True)
def check_drop(box_drop):
    result_drop = L.check("drop", box_drop.value)
    result_drop
    return (result_drop,)


@app.cell(hide_code=True)
def hints_drop():
    L.hints(
        "drop",
        [
            "Each find counts as 1 and each colonoscopy without a find as 0, so `b.mean()` is the share of colonoscopies with a find before, and `a.mean()` the share after. A drop is positive when the share after is lower. Which of the two comes first in the `return`?",
            "Check by hand with `drop([1, 1, 0, 0], [1, 0])`: before, 2 of 4 colonoscopies had a find, a rate of 0.5; after, 1 of 2, also 0.5. The rate did not drop, although there was one find fewer. So the check expects `0.0`.",
            "`    return ___`",
        ],
        why="`b.mean() - a.mean()` takes the rate after away from the rate before. Taking the counts apart, `b.sum() - a.sum()`, says how many finds fewer there were, and that changes with the number of colonoscopies as well. Dividing that difference by `len(b)` only gives the right answer when both periods have the same number of colonoscopies.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skill():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A skill that slides

        `skill(practice, start, floor, forget, learn)` follows a made-up skill month by month, on a scale from 0 to 1. `practice` has a 1 for each month in which the person does the task by hand, and a 0 for each month in which the system does it. `start` is the skill at the start. In a month by hand, the skill `s` climbs a share `learn` of the way up to 1. In a month with the system, it should slide a share `forget` of the way down to `floor`: the part of the skill that stays. The `for` loop goes through the months with `p`, the `if` picks the kind of month, and `levels.append(s)` adds the skill after each month to the list `levels`. Replace the `...`.

        The check calls `skill([0, 0, 1], 1.0, 0.0, 0.5, 0.5)`, which should give `[0.5, 0.25, 0.625]`. Then `skill([0, 1, 0, 1], 1.0, 0.0, 0.25, 0.5)`, which should give `[0.75, 0.875, 0.65625, 0.828125]`, and `skill([1, 0, 0], 0.5, 0.0, 0.5, 0.5)`, which should give `[0.75, 0.375, 0.1875]`. Then skills with a floor above 0.
        """),
        L.task("Let the skill slide toward the floor in a month with the system."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skill():
    box_skill = L.code_box("skill", lines=11)
    box_skill
    return (box_skill,)


@app.cell(hide_code=True)
def check_skill(box_skill):
    result_skill = L.check("skill", box_skill.value)
    result_skill
    return (result_skill,)


@app.cell(hide_code=True)
def hints_skill():
    L.hints(
        "skill",
        [
            "The distance from `s` down to `floor` is `s - floor`. After a month with the system, a share `forget` of that distance is gone, so a share `1 - forget` of it is left. The new `s` is that rest on top of what?",
            "Check by hand with `skill([0], 1.0, 0.5, 0.5, 0.5)`: the skill starts at 1.0 and the floor is 0.5, so the skill is 0.5 above the floor. With `forget` at 0.5, half of that distance is gone after one month, and 0.25 is left above the floor. So the check expects `[0.75]`.",
            "`            s = ___`",
        ],
        why="`floor + (s - floor) * (1 - forget)` keeps the part of the distance above `floor` that is not forgotten, and puts it on top of `floor`. `s * (1 - forget)` lets the skill slide all the way to 0, which only matches when `floor` is 0, as in the first cases of the check. `s + forget * (floor - s)` is the same step, written as a step toward `floor`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A plan for the hospital

    Use what the pictures of Exercises 1 and 2 showed, and the guess at the start.
    """)
    return


@app.cell(hide_code=True)
def choice_which_plan():
    choice_which = L.choice(
        "which",
        question="A hospital now uses an AI system in every colonoscopy. Which plan does most to keep the doctors' own skill, and to notice when it slips?",
        options={
            "together": "Track only the overall detection rate, with and without AI together",
            "right": "Plan regular colonoscopies without AI, and track the rate with and without AI separately",
            "stop": "Stop using the AI",
            "experienced": "Nothing, since doctors with more than 2,000 colonoscopies each have a skill that cannot slip anymore",
        },
        correct="right",
        why={
            "right": "Right: the letter about the study proposed \"scheduling deliberate AI-off practice\" and \"auditing with-AI and without-AI performance as separate indicators\", and the FAA asked airlines for moments in which pilots fly by hand. In the picture of Exercise 2, what did one month by hand in four do to the skill?",
            "together": "With and without AI together, the help of the AI can hide a drop without it: after the AI came in, the rate with AI was 25.3%, and without it 22.4%. Which of the two numbers shows the doctors' own skill?",
            "stop": "The AI helps to find adenomas, and stopping gives up that help. With GPT Tutor, and in the study of Gajos and Mamykina, a different design kept both the better results and the learning. Is there a plan that keeps the AI and the skill?",
            "experienced": "The 19 endoscopists in the study had done more than 2,000 colonoscopies each, and their rate without AI still dropped. In the picture of Exercise 2, where does the skill go without practice, even from a high start?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Following the machine when it is wrong](/course/open/hai-automation-bias?lang=en), people made commission and omission errors while they worked with an aid: its signal took the place of looking for themselves. Deskilling is a cost that comes later: after months in which the system does the task, people do it worse without the system, and they also notice less often when the system is wrong. In *Will people use it? Technology acceptance*, you look at the step before all of this: whether people take up a system at all.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_drop, result_skill):
    L.wrap_up(result_drop, result_skill, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
