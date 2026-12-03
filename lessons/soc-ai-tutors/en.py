# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-tutors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-tutors", "en")
    C = L.checks   # stage_means, vs_control and median, the made-up class and test scores, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en) and [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_assistant():
    quick_assistant = L.choice(
        "quick-assistant",
        question="You are stuck on an exercise and ask your AI assistant for help. Which request keeps the thinking with you?",
        options={
            "answer": "Give me the code that passes the check",
            "right": "Give me one hint, or ask me a question back",
            "fix": "Fix my code",
            "explain": "Explain every step of the solution in detail, then write out the full code so that I can copy it into the box",
        },
        correct="right",
        why={
            "right": "Right: a hint or a question back leaves the last step to you, so the thinking stays yours. What would a tutor built for learning do when a student asks for the answer?",
            "answer": "Then the assistant does the step you were meant to learn, and the check measures its code, not what you can do. What could you ask for instead? See [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en).",
            "fix": "A fix hands you working code without the reason it works, so the thinking stays with the assistant. What could you ask for instead? See [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en).",
            "explain": "With the full solution written out, nothing is left for you to find. Which request leaves the last step to you? See [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en).",
        },
    )
    quick_assistant
    return (quick_assistant,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Seven students score 2, 3, 3, 4, 4, 5 and 20 points on a quiz. Which number describes the middle best?",
        options={
            "mean": "The mean, about 5.9",
            "right": "The median, 4, since one outlier hardly moves it",
            "max": "The highest score, 20",
            "sum": "The sum, 41, since every score counts in it and none of the seven students is left out",
        },
        correct="right",
        why={
            "right": "Right: sorted, the fourth of the seven scores is 4, and the 20 does not pull it up. Why would a study of test scores report the median?",
            "mean": "The mean adds the 20 in and lands above six of the seven scores. Which middle hardly moves for one outlier? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "max": "The highest score is the outlier itself, at the edge of the data. Which number lies in the middle? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "sum": "A sum grows with the number of students and says nothing about the middle. Which number lies in the middle? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Skills for working with AI](/course/open/soc-skills?lang=en), training worked best when it started from the work people really do. School is training too, and AI now sits in every pocket: it can explain, quiz and give feedback at any hour. Does that help students learn, or does it do the learning for them? In [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en), you already asked an assistant for hints instead of answers; here, you see what research says about that choice. In this lesson, you see two randomized trials: one where a plain chatbot raised grades during practice and lowered them on the exam, and one where a tutor built on what is known about teaching helped students learn more than a lesson in class. Then you compute the mean of each group of a made-up class, its change against the control group, and the median of made-up test scores, the middle value you met in [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).

    **An everyday example.** A student pastes a homework problem into a chatbot and copies the answer. The homework is done, and it is right. A week later comes the test, without a chatbot, and the student has never worked through a problem like it alone.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_exam = L.guess(
        "chatbot",
        question="At high schools in Turkey, students practiced math with a plain chatbot and later took an exam without it. How did they do on the exam, compared with students who never had the chatbot? Answer before you read on.",
        options={
            "much": "Much better, since the chatbot explained every problem they practiced, so they saw many more worked answers",
            "bit": "A little better",
            "same": "About the same",
            "right": "Worse than the control group",
        },
        reveal="**Worse.** During practice, the grades of the chatbot group rose by 48 percent, but on the exam without it, the group \"performed 17% worse than the control group.\" Students who had a tutor version that gave hints \"scored about the same on the exam as the control group.\"",
    )
    guess_exam
    return (guess_exam,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A tutor, not an answer machine.** An **AI tutor** is a chatbot built on an LLM that helps a learner the way a personal tutor would, by asking questions and giving hints instead of handing out answers. Any chatbot can answer a homework question; a tutor is built so that the learner does the thinking.

        **Help that hurts.** In a randomized trial published in 2025, Hamsa Bastani and others gave "nearly a thousand high school math students" in Turkey help during practice sessions. One group got a plain chat interface "similar to ChatGPT-4". Another got a tutor version that "includes teacher input and is designed to guide students with hints rather than directly giving answers." A control group practiced with the textbook and notes. During practice, grades rose: by 48 percent with the plain chatbot, and by 127 percent with the tutor. Then came an exam without AI, and the plain chatbot group "performed 17% worse than the control group." The authors saw students use the AI as a "crutch": it did the thinking during practice, so less stayed with them. With the tutor, "These negative learning effects are largely mitigated by the safeguards": its group "scored about the same on the exam as the control group." And the students did not see it coming: "students who used AI assistance were overly optimistic about their learning capabilities".

        **Help that works.** Gregory Kestin and others tested an AI tutor in "a large undergraduate physics course (N = 194) at Harvard University", published in 2025. Each student had two lessons on two topics: one in class with experienced teachers, where students worked on problems together, and one on their own with the AI tutor. Before each lesson and after it, students took a short test, scored out of 5. The median score was 2.75 before, 3.5 after the lesson in class and 4.5 after the AI tutor: a gain of 0.75 points in class and 1.75 with the tutor, about 2.3 times as much; those sums are the course's own. The authors put it this way: "students learn more than twice as much in less time when using an AI tutor". "The median time on task for students in the AI group was 49 minutes." And "83% of students reported that the AI tutor's explanations were as good as, or better than, those from human instructors".

        **Why this tutor worked.** It was not a plain chatbot. The teachers built it on principles of teaching, among them "managing cognitive load" and "promoting a growth mindset". It led students through each problem one part at a time, and the teachers gave it the worked solution of every problem, so that its feedback would be correct. Even so, the authors warn that "an AI tutor should not replace in-person teaching", and that "instructors should avoid using AI in situations where students are likely to use it as a crutch": a way to skip the thinking. As the Harvard Gazette sums up their view: "AI tutors shouldn't replace in-person instruction, but help all students better prepare for it."

        **What it means.** Put together: an AI that hands out answers can raise the work students turn in without raising what they learn, and the students may not notice. An AI built to tutor, with hints, steps and questions, can help, as long as learning is measured without the AI and the teacher stays.

        **From research to code.** The course turns these ideas into three functions on made-up data. `stage_means` gives the mean score of each group, in practice or on the exam. `vs_control` gives the change of each group against the control group, in percent. And `median` gives the middle value of a list of test scores, the number the study at Harvard reported.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Above, four bars for high school math, against the control group: with the plain chatbot, grades rose by 48 percent in practice and fell by 17 percent on the exam; with the tutor, they rose by 127 percent in practice and stayed about the same on the exam. Below, the median physics test score out of 5: 2.75 before the lesson, 3.5 after the lesson in class and 4.5 after the AI tutor.

        **The data in code.** `C.GROUPS` is a dict of three made-up groups of a class, `"control"`, `"chatbot"` and `"tutor"`, each a list of 10 students. Each student is a tuple `(practice, exam)`: the score out of 100 on the practice problems, and the score on the exam without AI. `C.MEANS` holds the mean of each group, in `C.MEANS["practice"]` and `C.MEANS["exam"]`. `C.PRE`, `C.AI_POST` and `C.CLASS_POST` are made-up test scores out of 5 of 8 students: before the lessons, after the lesson with the AI tutor and after the lesson in class.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI tutor** | ay-EYE TOO-tur | a chatbot built on an LLM that helps a learner the way a personal tutor would, with questions and hints instead of answers | |
        | **control group** | kun-TROHL GROOP | the group in a trial that gets no new help, so that the other groups can be compared with it | `vs_control` |
        | **crutch** | KRUTCH | help that takes over the work you should learn to do yourself | |
        | **practice score and exam score** | PRAK-tis SKOR, ig-ZAM SKOR | the score while the help is there, and the score on a test without it | `stage_means` |
        | **median of an even list** | MEE-dee-un | with an even number of values, the value halfway between the two middle values | `median` |
        """),
        L.watch_out("The class, the students and all scores are made up by the course: they show the ideas of the sources, not their measurements. The means of the made-up class give the 48, 127 and 17 percent of Bastani and others."),
        L.watch_out("Each trial ran in one setting: math at high schools in Turkey, and physics at Harvard. A result in one setting is a reason to test it in another, not a promise that it holds there."),
        L.watch_out("A higher score with the AI next to you says how well the work went, not how much you learned. Measure learning on a test without it."),
        L.watch_out("The tutor at Harvard was built by the teachers of the course for these lessons, with the worked solutions in it. A plain chatbot with the word tutor in its name is something different."),
        L.watch_out("The students in Turkey thought they had learned more than they had: how sure you feel about your learning is not a measure of it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To learn with AI, or to judge a tool that claims to help students learn:

        1. Decide what you, or the students, should be able to do without the AI afterward.
        2. Ask the AI for hints, questions and feedback, not for the answer.
        3. Do the last step yourself, and explain it in your own words.
        4. Measure the learning on a test without the AI, against a control group or a moment without it.
        5. Compare the middle of the scores, with the median when a few scores lie far off.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell goes through the groups in `C.GROUPS` and shows the first student of each group, with the number of students in it. Then it shows the means of the groups in `C.MEANS`, in practice and on the exam, and the test scores before the lessons in `C.PRE`. Run the cell.
    """)
    return


@app.cell
def example_data():
    for name, students in C.GROUPS.items():
        print(name, students[0], len(students))

    print(C.MEANS["practice"])
    print(C.MEANS["exam"])
    print(C.PRE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Each group has `10` students. The first student of the control group scored `25` on the practice problems and `45` on the exam; the first of the tutor group scored `80` and `46`. In practice, the mean of the control group is `40.0`, of the chatbot group `59.2` and of the tutor group `90.8`; on the exam, `60.0`, `50.0` and `60.0`. Before the lessons, the 8 test scores run from `1.5` to `4.0`. In Exercise 1, `stage_means` computes these means; in Exercise 2, `vs_control` turns them into changes against the control group; in Exercise 3, `median` finds the middle of the test scores.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_stage_means():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The mean of each group

        `stage_means(groups, stage)` gives the mean score of each group, rounded to one decimal. `groups` is a dict like `C.GROUPS`, with a list of students for each group, and `stage` is `0` for the practice problems or `1` for the exam. `means` starts as an empty dict. The outer loop goes through `groups.items()`: `name` is a group, and `students` its list. For each group, `total` starts at `0`, and the inner loop goes through `students`: each `student` is a tuple, and `total += student[stage]` adds the score of this stage. Replace the `...` with the mean of the group.

        The check calls `stage_means(C.GROUPS, 0)`, which should give `{"control": 40.0, "chatbot": 59.2, "tutor": 90.8}`. Then `stage_means(C.GROUPS, 1)`, which should give `{"control": 60.0, "chatbot": 50.0, "tutor": 60.0}`. Then more cases, with groups of other sizes among them.
        """),
        L.task("Make `means[name]` the total of the group divided by its number of students."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stage_means():
    box_stage_means = L.code_box("stage_means", lines=9)
    box_stage_means
    return (box_stage_means,)


@app.cell(hide_code=True)
def check_stage_means(box_stage_means):
    result_stage_means = L.check("stage_means", box_stage_means.value)
    result_stage_means
    return (result_stage_means,)


@app.cell(hide_code=True)
def hints_stage_means():
    L.hints(
        "stage_means",
        [
            "`means[name]` should hold the mean of the group `name`, which `round(..., 1)` rounds to one decimal. `total` holds the scores of the group added up, `students` is its list of students, and `len` counts the items of a list. A mean is the total divided by what?",
            "Check by hand for the control group in practice: its 10 scores add up to `400`, and `400` divided by `10` is `40.0`. A hidden case has one group of 2 students, `(70, 50)` and `(90, 60)`: in practice, its mean should be `80.0`.",
            "`        means[name] = round(___ / len(___), 1)`",
        ],
        why="`total / len(students)` divides the total of each group by its own number of students. The check first shows groups of 10 students, so `total / 10` gives the same there; but a group of 2 students with practice scores 70 and 90 should give `80.0`, not `16.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_vs_control():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Against the control group

        `vs_control(means, control)` gives, for each group, how far its mean lies above or below the mean of the control group, in percent, rounded to a whole number. `means` is a dict like `C.MEANS["practice"]`, with the mean of each group, and `control` is the name of the control group, such as `"control"`. `base` is the mean of the control group, and `changes` starts as an empty dict. The loop goes through `means.items()`: `name` is a group, and `mean` its mean. `change` should hold the change as a share of `base`; the next line multiplies it by 100 and rounds it. Replace the `...` with that share.

        The check calls `vs_control(C.MEANS["practice"], "control")`, which should give `{"control": 0, "chatbot": 48, "tutor": 127}`. Then `vs_control({"control": 40.0, "app": 50.0}, "control")`, which should give `{"control": 0, "app": 25}`. Then more cases, with another control group among them.
        """),
        L.task("Make `change` the distance from the mean of the control group, as a share of `base`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_vs_control():
    box_vs_control = L.code_box("vs_control", lines=8)
    box_vs_control
    return (box_vs_control,)


@app.cell(hide_code=True)
def check_vs_control(box_vs_control):
    result_vs_control = L.check("vs_control", box_vs_control.value)
    result_vs_control
    return (result_vs_control,)


@app.cell(hide_code=True)
def hints_vs_control():
    L.hints(
        "vs_control",
        [
            "`change` should hold how far `mean` lies from `base`, as a share of `base`. Which comes first in the difference, so that a group above the control group gets a positive change? And what do you divide by?",
            "Check by hand for the chatbot group in practice: `59.2` minus `40.0` is `19.2`, and `19.2` divided by `40.0` is `0.48`, so `48`. A hidden case is `vs_control({\"lecture\": 3.5, \"tutor\": 4.5}, \"lecture\")`, which should give `29` for the tutor.",
            "`        change = (mean ___ base) ___ base`",
        ],
        why="`(mean - base) / base` gives the change of each group against the control group of this call. The check first shows cases where the mean of the control group is `40.0`, so `(mean - 40) / 40` gives the same there; but on the exam, with the control group at `60.0`, the chatbot group should give `-17`, not `25`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_median():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The middle of the test scores

        `median(values)` gives the middle value of a list of scores. `ordered` holds the values sorted, by `sorted`, and `middle` is half the number of values, rounded down by `//`. When the number of values is odd, `len(ordered) % 2`, the remainder after dividing by 2, is `1`: then `ordered[middle]` is the middle value, and the `if` gives it back. With an even number, two values share the middle, and the median lies halfway between them. Replace the `...` with that value.

        The check calls `median(C.PRE)`, which should give `2.75`. Then `median(C.AI_POST)`, which should give `4.5`. Then more cases, with lists of other lengths among them.
        """),
        L.task("Make the last `return` give the value halfway between the two middle values of `ordered`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_median():
    box_median = L.code_box("median", lines=7)
    box_median
    return (box_median,)


@app.cell(hide_code=True)
def check_median(box_median):
    result_median = L.check("median", box_median.value)
    result_median
    return (result_median,)


@app.cell(hide_code=True)
def hints_median():
    L.hints(
        "median",
        [
            "With 8 values, `middle` is `4`, and the two middle values of `ordered` sit at the places `middle - 1` and `middle`, counted from 0. Halfway between two numbers is their sum divided by 2. How do you write that with `ordered` and `middle`?",
            "Check by hand for `C.PRE`: sorted, it is `[1.5, 2.0, 2.5, 2.5, 3.0, 3.5, 3.5, 4.0]`, and the two middle values are `2.5` and `3.0`, so `2.75`. A hidden case is `median([2.0, 4.0, 1.0, 3.0, 5.0, 6.0])`, which should give `3.5`.",
            "`    return (ordered[middle ___ 1] ___ ordered[middle]) / 2`",
        ],
        why="`(ordered[middle - 1] + ordered[middle]) / 2` lies halfway between the two middle values of any even list. The check first shows lists of 8 scores, so `(ordered[3] + ordered[4]) / 2` gives the same there; but `median([2.0, 4.0, 1.0, 3.0, 5.0, 6.0])` should give `3.5`, not `4.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up school gives every student a chatbot for homework. Within a month, the homework grades go up. The school board wants to know whether the students learn more, and what to do next.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which plan fits the lesson best?",
        options={
            "grades": "Keep the plain chatbot, since the homework grades went up",
            "right": "Use a tutor that gives hints, and measure learning on a test without AI",
            "ban": "Ban all AI at the school for good",
            "everywhere": "Let every student use any chatbot on the exams as well, so that the exam grades go up too and match the homework grades",
        },
        correct="right",
        why={
            "right": "Right: a tutor with hints keeps the thinking with the students, and a test without AI shows what they learned, not what the chatbot did. How would you compare with a control group?",
            "grades": "In the trial in Turkey, grades with a plain chatbot rose by 48 percent in practice, while the exam without it fell by 17 percent. What do the homework grades measure?",
            "ban": "A ban also gives up the help a well-built tutor gave the physics students at Harvard. Which kind of AI could help, and how would you know?",
            "everywhere": "With a chatbot on the exam, the score measures the chatbot too, and the students in Turkey already thought they had learned more than they had. What would show what the students can do alone?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Skills for working with AI](/course/open/soc-skills?lang=en), training worked when it started from the work; here, you saw that help with the work is not the same as learning. In [Learning with your own AI assistant](/course/open/start-your-own-assistant?lang=en), you asked for hints instead of answers, and the two trials show why that matters. By your `stage_means`, the practice mean rose from 40 in the control group to 59.2 with the chatbot and 90.8 with the tutor, while on the exam the chatbot group scored 50, below the 60 of the control group. By your `vs_control`, that is 48 and 127 percent up in practice, and 17 percent down for the chatbot group on the exam. By your `median`, the made-up test scores give 2.75 before, 4.5 after the AI tutor and 3.5 after the lesson in class, the medians of the study at Harvard; [Describing data: mean, median and spread](/course/open/stats-describe?lang=en) showed why the median hardly moves for a few scores far off. Next on the route of this domain comes *Tests, plagiarism and AI detectors*: how schools try to tell work written by AI from work written by students.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_median, result_stage_means, result_vs_control):
    L.wrap_up(result_stage_means, result_vs_control, result_median, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
