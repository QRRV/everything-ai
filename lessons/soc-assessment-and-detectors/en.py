# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-assessment-and-detectors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-assessment-and-detectors", "en")
    C = L.checks   # false_flags, innocent_share and flagged_by, the made-up essays, detectors and schools, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en) and [Bayes' rule](/course/open/prob-bayes?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tutors():
    quick_tutors = L.choice(
        "quick-tutors",
        question="In a trial at high schools, students practiced math with a plain chatbot and later took an exam without it. How did they do on the exam?",
        options={
            "right": "Worse than the control group, though their grades in practice had gone up",
            "better": "Better than the control group",
            "same": "No change at all",
            "skip": "Better than ever, since the chatbot had explained every practice problem to them, so they had seen the answer to every kind of problem",
        },
        correct="right",
        why={
            "right": "Right: with a plain chatbot, grades rose by 48 percent in practice and fell by 17 percent on the exam without it. Why would a school then want to know who wrote the homework?",
            "better": "That was the hope, but on the exam without the chatbot, the group scored 17 percent below the control group. What happened in practice? See [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en).",
            "same": "The grades did change: up in practice, and down on the exam without the chatbot. Which way did the exam go? See [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en).",
            "skip": "The chatbot did the thinking during practice, and on the exam without it, the group scored 17 percent below the control group. What did the grades in practice measure? See [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en).",
        },
    )
    quick_tutors
    return (quick_tutors,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="A test for a rare illness is right 99 percent of the time, for ill and healthy people alike. One person in 10,000 has the illness. Someone tests positive. What is most likely?",
        options={
            "ill": "The person is ill, since the test is right 99 percent of the time",
            "right": "The person is healthy: there are so many healthy people that their false positives far outnumber the ill",
            "half": "Fifty-fifty",
            "certain": "The person is certainly ill, since a test that is right 99 times out of 100 almost never gets a positive result wrong, whoever takes it",
        },
        correct="right",
        why={
            "right": "Right: of 10,000 people, about 1 is ill and tests positive, while about 100 healthy people test positive too, so the chance of illness is about 1 percent. What happens when a detector looks at many honest students and few cheaters?",
            "ill": "The 99 percent is the chance of a positive test for someone ill, not the chance of illness after a positive test. With so few ill people, which group gives most of the positives? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "half": "Fifty-fifty leaves out how rare the illness is: about 100 healthy people test positive for every ill one. What does the prior do? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "certain": "A test that is right 99 times out of 100 is wrong for 1 in 100 healthy people, and there are 9,999 of them for each ill person. Which group gives most of the positives? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en), a plain chatbot raised the grades in practice and lowered them on the exam without it. So schools want to know who did the work: the student or an AI. Many have turned to AI detectors, programs that score how likely it is that AI wrote a text. But a detector can be wrong, and a wrong flag can mean a zero or a charge of cheating for a student who did nothing wrong. In this lesson, you see how often detectors flag writing by people, why they flag writers of English as a second language far more often, and why, with few cheaters, even a detector that is rarely wrong accuses many innocent students: the base rates of [Bayes' rule](/course/open/prob-bayes?lang=en). You also see online proctoring, software that watches students during an exam at home. Then you count the false flags of a made-up detector per group, work out the share of innocent students among the flagged ones, and count the essays that at least a number of detectors flag.

    **An everyday example.** A student writes an essay in English, the second language of the student, without any help. The teacher runs it through a detector, and the detector says 80 percent AI. The student wrote every word, and now has to prove it.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_toefl = L.guess(
        "toefl",
        question="Researchers ran 91 essays through seven AI detectors. Students in China had written them for the TOEFL, a test of English as a second language. How many essays did at least one detector flag as written by AI? Answer before you read on.",
        options={
            "n5": "About 5, since people wrote them all",
            "n20": "About 20",
            "n45": "About 45",
            "right": "89 of the 91",
        },
        reveal="**89 of the 91.** \"89 of the 91 TOEFL essays (97.80%) are flagged as AI-generated by at least one detector\", and \"All seven detectors unanimously identified 18 of the 91 TOEFL essays (19.78%) as AI-authored\". People wrote every one of them.",
    )
    guess_toefl
    return (guess_toefl,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A score, not a verdict.** An **AI writing detector** is a program that gives a text a score for how likely it is that AI wrote it, and flags the text when the score reaches a threshold. Schools use detectors to check essays and homework, often inside the software they already use against plagiarism: handing in words written by someone else as your own.

        **Mistakes both ways.** A detector can flag a text that a person wrote, a false positive, and it can miss a text that AI wrote. OpenAI released a classifier for AI-written text in January 2023. It "correctly identifies 26% of AI-written text (true positives)", and it labeled "human-written text as AI-written 9% of the time (false positives)." OpenAI warned that "It should not be used as a primary decision-making tool", and in July 2023 took it down "due to its low rate of accuracy." Turnitin, whose software many schools use against plagiarism, reported in 2023 that its "sentence-level false positive rate is around 4%", and advised teachers to "use the information to initiate a conversation, not to draw a conclusion." Debora Weber-Wulff and others tested 12 public tools and two commercial systems in 2023 and concluded that "the available detection tools are neither accurate nor reliable". Most of their mistakes went the other way, with AI text called human, and "content obfuscation techniques significantly worsen the performance of tools."

        **Unfair to writers of a second language.** Weixin Liang and others ran seven popular detectors on "91 human-authored TOEFL essays obtained from a Chinese educational forum", essays for a test of English as a second language, and on 88 essays by US students in eighth grade. On the US essays, "The detectors demonstrated near-perfect accuracy". On the TOEFL essays, the detectors flagged 61.22 percent on average as written by AI; at least one detector flagged 89 of the 91, and all seven agreed on 18. The authors point to "limited linguistic variability and word choices": a detector takes simple, predictable words as a sign of AI. When they had ChatGPT rewrite the TOEFL essays with the prompt "Enhance the word choices to sound more like that of a native speaker", the false positive rate fell from 61.22 to 11.77 percent. When they made the words of the US essays simpler, it rose "from an average of 5.19% across detectors to 56.65%". And essays written by ChatGPT, rewritten with literary language, saw "significantly reduced detection rates from 100% to 13%". So one prompt helps a cheater slip through, while an honest writer with simple words gets flagged. The authors note that "the sample sizes employed in this research are relatively small", and they warn against detectors in education, "particularly when assessing the work of non-native English speakers".

        **Few cheaters, many false alarms.** Here Bayes' rule comes in. Take 1,000 students, and say 50 of them let AI write their essay. A detector catches 90 percent of them, 45 students, and wrongly flags 1 percent of the 950 others, 9.5 students on average. Of the 54.5 flagged students, 9.5 did nothing wrong: 17 percent. At a false positive rate of 4 percent, it is 46 percent. And with the 26 and 9 percent of OpenAI's classifier, at a school where 1 student in 100 cheats, 97 percent of the flags hit innocent students. Those sums are the course's own. It is the base rate at work: when few students cheat, a small false positive rate, applied to all the honest students, still gives many false alarms. And a student who is flagged has no easy way to show that the text is the student's own.

        **Watched at home.** **Online proctoring** is supervising an exam taken at home with software that watches the student through the webcam, the microphone and the screen, often with AI that flags what it finds suspect, such as a face that leaves the picture. It asks students to let software look into their homes, a question of privacy, and its face detection can fail more often for some groups. At VU Amsterdam, a student complained that the exam software Proctorio did not recognize the student's face, and suspected the dark skin of the student; the software only worked with an extra light. The Netherlands Institute for Human Rights looked into "whether a student was discriminated against during the COVID-19 pandemic by the algorithm of Proctorio". In October 2023, it ruled that "no discrimination occurred in this individual case": the university showed that the student had no more trouble logging in than others. But it also ruled that the university "did not handle the student's complaint with sufficient care", and, as NL Times reported, found that "it is entirely possible that the use of Proctorio or similar AI software could indeed lead to discrimination".

        **What it means.** A detector score is a guess, not proof. It can be wrong both ways, it is wrong more often for some groups, and when few students cheat, many of its flags hit innocent students. A careful school uses a score at most to start a conversation, as Turnitin itself advises, and changes the test instead: writing in class, drafts, an oral exam, a talk about the work.

        **From research to code.** The course turns these ideas into three functions on made-up data. `false_flags` gives, for each group of essays written by people, the percentage a detector flags from a threshold on. `innocent_share` uses Bayes' rule to give the share of flagged students who did not cheat. And `flagged_by` gives the percentage of essays that at least a number of detectors flag.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Above, the average false positive rate of the seven detectors of Liang and others: 61.22 percent on the TOEFL essays, 5.19 percent on the US essays, 11.77 percent on the TOEFL essays with richer words and 56.65 percent on the US essays with simpler words. Below, the flagged students out of 1,000 at three made-up schools, by the course's sums: dark for cheaters caught, light for innocent students flagged.

        **The data in code.** `C.SCORES` is a dict of two made-up groups of 20 essays, all written by people: `"non-native"`, by writers of English as a second language, and `"native"`, by native speakers. Each essay has an AI score from 0 to 100 by one made-up detector, and `C.THRESHOLD`, `50`, is the score from which it says AI. `C.RESULTS` is a list of 50 made-up essays by writers of English as a second language, each a list of 7 values, one for each made-up detector: `True` when that detector flags the essay. `C.SETTINGS` holds three made-up schools, each as `(cheat_rate, catch_rate, false_rate)`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI writing detector** | ay-EYE RY-ting dih-TEK-tur | a program that scores how likely it is that AI wrote a text, and flags the text from a threshold on | `false_flags` |
        | **false positive rate** | FAWLS POZ-ih-tiv RAYT | the share of texts by people that a detector wrongly flags as AI | `false_rate` |
        | **base rate** | BAYS RAYT | how common something is before any test, here the share of students who cheat | `cheat_rate` |
        | **online proctoring** | ON-lyn PROK-tur-ing | supervising an exam at home with software that watches the student through the webcam, the microphone and the screen | |
        | **plagiarism** | PLAY-juh-riz-um | handing in words or ideas of someone else as your own | |
        """),
        L.watch_out("The essays, their scores, the detectors and the schools are made up by the course: they show the ideas of the sources, not their measurements. The made-up results give about the 97.80, 19.78 and 61.22 percent of Liang and others."),
        L.watch_out("Liang and others tested 91 TOEFL essays and 88 US essays, small samples, as the authors say themselves, and detectors change from version to version. The pattern matters more than the exact percentages."),
        L.watch_out("A detector score is a guess about a text, not proof that a student cheated."),
        L.watch_out("The 17, 46 and 97 percent are the course's sums with made-up base rates. At a real school, nobody knows how many students cheat, and that number decides how many flags are wrong."),
        L.watch_out("Simple words are not a sign of AI: many writers of a second language write that way."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge an AI detector, or a decision based on one:

        1. Ask how often it flags texts by people, and for which groups, not only how often it catches AI.
        2. Estimate how many students cheat: the base rate.
        3. Work out with Bayes' rule how many of the flagged students did nothing wrong.
        4. Use a flag at most to start a conversation, never as proof.
        5. Prefer tests that show the learning itself: writing in class, drafts, an oral exam.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell goes through the groups in `C.SCORES` and shows the first score of each group, with the number of essays in it. Then it shows `C.THRESHOLD`, the number of essays in `C.RESULTS` with the first of them, and the careful school of `C.SETTINGS`. Run the cell.
    """)
    return


@app.cell
def example_data():
    for name, scores in C.SCORES.items():
        print(name, scores[0], len(scores))

    print(C.THRESHOLD)
    print(len(C.RESULTS), C.RESULTS[0])
    print(C.SETTINGS["careful"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Each group has `20` essays. The first essay of the non-native group scores `72`, above the threshold of `50`; the first of the native group scores `12`. `C.RESULTS` holds `50` essays, and four of the seven detectors flag the first one: `[True, True, True, True, False, False, False]`. The careful school is `(0.05, 0.9, 0.01)`: 5 in 100 students cheat, the detector catches 90 percent of them, and it flags 1 percent of the others. In Exercise 1, `false_flags` counts the false flags of each group; in Exercise 2, `innocent_share` works out how many flagged students are innocent; in Exercise 3, `flagged_by` counts the essays that at least a number of detectors flag.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_false_flags():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. False flags per group

        `false_flags(groups, threshold)` gives, for each group of essays, the percentage the detector flags as written by AI, rounded to a whole number. People wrote every essay in these groups, so every flag is a false positive. `groups` is a dict like `C.SCORES`, with a list of AI scores for each group, and `threshold` is the score from which the detector says AI. `rates` starts as an empty dict. The outer loop goes through `groups.items()`: `name` is a group, and `scores` its list. For each group, `flagged` starts at `0`, and the inner loop goes through `scores`: when the condition after `if` holds for a `score`, `flagged += 1` counts it. The last line turns the count into a percentage with `round` and `len`. Replace the `...` with the condition.

        The check calls `false_flags(C.SCORES, 50)`, which should give `{"non-native": 60, "native": 5}`. Then `false_flags({"essays": [30, 50, 70, 90]}, 50)`, which should give `{"essays": 75}`. Then more cases, with other thresholds among them.
        """),
        L.task("Make the `if` count a score from `threshold` on: equal to it or above it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_false_flags():
    box_false_flags = L.code_box("false_flags", lines=10)
    box_false_flags
    return (box_false_flags,)


@app.cell(hide_code=True)
def check_false_flags(box_false_flags):
    result_false_flags = L.check("false_flags", box_false_flags.value)
    result_false_flags
    return (result_false_flags,)


@app.cell(hide_code=True)
def hints_false_flags():
    L.hints(
        "false_flags",
        [
            "The condition should be true when `score` is at least `threshold`. Python compares two numbers with `<`, `>`, `<=` and `>=`. Which of them also holds when the two numbers are equal?",
            "Check by hand for `C.SCORES[\"non-native\"]`: 12 of the 20 scores are `50` or more, one of them exactly `50`, and 12 of 20 is `60` percent. A hidden case is `false_flags({\"b\": [10, 20]}, 15)`, which should give `{\"b\": 50}`.",
            "`            if score ___ threshold:`",
        ],
        why="`score >= threshold` counts every score from the threshold of this call on. The check first shows cases with a threshold of 50, so `score >= 50` gives the same there; but `false_flags(C.SCORES, 80)` should give `{\"non-native\": 25, \"native\": 0}`, not `{\"non-native\": 60, \"native\": 5}`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_innocent_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Innocent among the flagged

        `innocent_share(cheat_rate, catch_rate, false_rate)` gives, of all students the detector flags, the percentage who did not cheat, rounded to a whole number. `cheat_rate` is the share of students who cheat, such as `0.05` for 5 in 100; `catch_rate` is the share of cheaters the detector flags; and `false_rate` is its false positive rate, the share of innocent students it flags all the same. `caught` is the share of all students who cheat and are flagged, and `innocent` the share of all students who did not cheat and are flagged too. The last line turns `share` into a percentage with `round`. Replace the `...` with the share of the flagged students that is innocent.

        The check calls `innocent_share(0.05, 0.9, 0.01)`, which should give `17`. Then `innocent_share(0.05, 0.9, 0.04)`, which should give `46`. Then more cases, with other shares of cheaters among them.
        """),
        L.task("Make `share` the flagged students who did not cheat, divided by all flagged students."),
    ])
    return


@app.cell(hide_code=True)
def exercise_innocent_share():
    box_innocent_share = L.code_box("innocent_share", lines=6)
    box_innocent_share
    return (box_innocent_share,)


@app.cell(hide_code=True)
def check_innocent_share(box_innocent_share):
    result_innocent_share = L.check("innocent_share", box_innocent_share.value)
    result_innocent_share
    return (result_innocent_share,)


@app.cell(hide_code=True)
def hints_innocent_share():
    L.hints(
        "innocent_share",
        [
            "`share` should hold the part of all flagged students that did not cheat. All flagged students together are `innocent` and `caught`. What do you divide by what?",
            "Check by hand for the first case: `caught` is `0.05 * 0.9`, which is `0.045`, and `innocent` is `0.95 * 0.01`, which is `0.0095`. Together that is `0.0545`, and `0.0095 / 0.0545` is about `0.17`, so `17`. A hidden case is `innocent_share(0.01, 0.26, 0.09)`, which should give `97`.",
            "`    share = innocent ___ (innocent ___ caught)`",
        ],
        why="`innocent / (innocent + caught)` divides the innocent flagged students by all flagged students. The check first shows cases where `caught` is `0.045` both times, so `innocent / (innocent + 0.045)` gives the same there; but `innocent_share(0.5, 0.9, 0.01)` should give `1`, not `10`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_flagged_by():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How many detectors agree

        `flagged_by(results, needed)` gives the percentage of essays that at least `needed` detectors flag as AI, rounded to a whole number. `results` is a list like `C.RESULTS`: for each essay, a list `flags` with `True` for each detector that flags it, and `False` for each that does not. `hits` starts at `0`, and the loop goes through `results`: when the condition after `if` holds for `flags`, `hits += 1` counts the essay. The last line turns the count into a percentage with `round` and `len`. A list's method `count` counts how often a value is in the list: `[True, False, True].count(True)` is `2`. Replace the `...` with the condition: at least `needed` values in `flags` are `True`.

        The check calls `flagged_by(C.RESULTS, 1)`, which should give `98`. Then `flagged_by(C.RESULTS, 7)`, which should give `20`. Then more cases, with fewer detectors among them.
        """),
        L.task("Make the `if` count an essay when at least `needed` of its flags are `True`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flagged_by():
    box_flagged_by = L.code_box("flagged_by", lines=7)
    box_flagged_by
    return (box_flagged_by,)


@app.cell(hide_code=True)
def check_flagged_by(box_flagged_by):
    result_flagged_by = L.check("flagged_by", box_flagged_by.value)
    result_flagged_by
    return (result_flagged_by,)


@app.cell(hide_code=True)
def hints_flagged_by():
    L.hints(
        "flagged_by",
        [
            "The condition should be true when at least `needed` of the values in `flags` are `True`. The method `count` of a list counts how often a value is in it, and `>=` asks whether one number is at least another. How do you put the two together?",
            "Check by hand for the first essay of `C.RESULTS`, `[True, True, True, True, False, False, False]`: four detectors flag it, so it counts when `needed` is `4` or less. A hidden case is `flagged_by([[True, False], [False, False]], 1)`, which should give `50`.",
            "`        if flags.count(___) >= ___:`",
        ],
        why="`flags.count(True) >= needed` counts every essay with at least `needed` flags, whatever the number of detectors. The check first shows lists of 7 detectors, so `7 - flags.count(False) >= needed` gives the same there; but `flagged_by([[True, False], [False, False]], 1)` should give `50`, not `100`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up university buys an AI detector and plans to give a zero to every essay that scores above 50. In a trial run on last year's essays, the detector flags 3 in 100 of them.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which plan fits the lesson best?",
        options={
            "zero": "Give a zero to every flagged essay, since the detector is right most of the time",
            "right": "Use a score only to start a conversation, and judge the work by drafts or an oral exam",
            "higher": "Raise the threshold to 90 and keep the zeros",
            "all": "Run every essay through seven detectors and give a zero as soon as one of them flags it, so that no cheater can slip through the net",
        },
        correct="right",
        why={
            "right": "Right: a score is a guess, wrong both ways and more often for some writers, and a talk about the work or an oral exam shows what the student can do. Why does the base rate matter for how many flags are wrong?",
            "zero": "Right most of the time is not enough: with few cheaters, many of the flagged essays come from innocent students, and writers of a second language are flagged far more often. What would you need to know to tell how many flags are wrong?",
            "higher": "A higher threshold flags fewer innocent students, but still some, and each zero still rests on a guess. What could the university use instead of a zero?",
            "all": "With seven detectors and one flag enough, nearly every essay gets flagged: at least one of seven detectors flagged 89 of the 91 TOEFL essays that people wrote. What does that do to the innocent students?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI as a tutor: helping or replacing learning?](/course/open/soc-ai-tutors?lang=en), help with the work was not the same as learning, so schools want to know who did the work; here, you saw why a detector cannot settle that. By your `false_flags`, the made-up detector flags 60 percent of the essays by writers of English as a second language and 5 percent of those by native speakers, while people wrote them all. By your `innocent_share`, 17 of every 100 flagged students are innocent at the careful school, 46 at 4 percent false flags, and 97 with the rates of the classifier OpenAI withdrew: the base rates of [Bayes' rule](/course/open/prob-bayes?lang=en) at work. By your `flagged_by`, at least one of seven made-up detectors flags 98 percent of the essays, close to the 97.80 percent of Liang and others. Next on the route of this domain comes *AI literacy and policy at school*: what students should learn about AI, and how a school sets its rules for it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_false_flags, result_flagged_by, result_innocent_share):
    L.wrap_up(result_false_flags, result_innocent_share, result_flagged_by, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
