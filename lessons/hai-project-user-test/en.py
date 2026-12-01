# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-project-user-test. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-project-user-test", "en")
    C = L.checks   # success_rate and task_time, TownBot and its made-up test, the pictures and the report


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Judging output with people](/course/open/hai-human-evaluation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mqm():
    quick_mqm = L.choice(
        "quick-mqm",
        question="With the weights of MQM, 5 for a major error and 1 for a minor one, what penalty does a translation with one major error and two minor errors get?",
        options={
            "count": "3, one for each error",
            "right": "7, the sum of the weights",
            "all": "15, 5 for each of the three errors",
            "worst": "5, since a translation counts only its worst error, and that one is major",
        },
        correct="right",
        why={
            "right": "Right: 5 + 1 + 1 = 7. In this lesson you count again, but now what people manage to do with an application: which number would tell you that a task works?",
            "count": "3 is the number of errors, and MQM weighs each error by its severity. What do 5, 1 and 1 add up to? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
            "all": "15 weighs every error as major, and two of them are minor. What do 5, 1 and 1 add up to? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
            "worst": "MQM adds up the weights of all the errors, not only the worst one. What do 5, 1 and 1 add up to? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
        },
    )
    quick_mqm
    return (quick_mqm,)


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="A team lets people judge the answers of its chatbot. What makes the result easier to trust?",
        options={
            "one": "Let one expert judge every answer alone, so that no two judgments of the same answer can ever differ",
            "mean": "Report only the mean score",
            "right": "Let two people judge the same answers, and report how well they agree beyond chance",
            "tell": "Tell the judges which version made which answer",
        },
        correct="right",
        why={
            "right": "Right: with Cohen's kappa, you can see how far the judges agree beyond chance. Here, people do something with an application instead of judging its output: what would you write down for each try?",
            "one": "With one judge, you cannot see whether another person would judge the same way. How can you find that out? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
            "mean": "A mean says nothing about how far the judges agree. What else belongs in the report? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
            "tell": "Judges who know which system made which answer can favor one of them. What makes the result easier to trust? See [Judging output with people](/course/open/hai-human-evaluation?lang=en).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Judging output with people](/course/open/hai-human-evaluation?lang=en), people judged what a system makes. In this lesson, people try an application, and you count what happens. The makers of an application know where everything is, so they cannot see what a new user trips over. Only a test with people shows it: which tasks they finish, how long each one takes, and how they feel about it afterwards. This is the first step of your project: you describe an AI application of your own choice, and test it with people.

    **An everyday example.** You explain the way to your house to a friend. To you, every turn is clear, since you walk it every day. Your friend still gets lost at the second corner.
    """)
    return


@app.cell(hide_code=True)
def predict_completion():
    guess_completion = L.guess(
        "completion",
        question="Sauro collected 1189 tasks from 115 usability tests, with 3472 users in all. On average, what share of the attempts at a task succeeded? Answer before you read on.",
        options={
            "half": "About half",
            "right": "About four in five",
            "most": "About 19 in 20",
            "all": "Nearly all of them: 99 in 100 or more",
        },
        reveal="**About four in five.** Sauro (2011): \"An analysis of almost 1200 usability tasks shows that the average task-completion rate is 78%.\" The tests came from \"over a dozen organizations\". So on average, about one attempt in five fails, and a task that every tester finishes is better than usual.",
    )
    guess_completion
    return (guess_completion,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three things to measure.** **Usability** is, in the words of the standard ISO 9241-11 of 1998: "The extent to which a product can be used by specified users to achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use." In a test with people, each of the three can be measured: effectiveness as whether a tester finishes a task, efficiency as how long it takes, and satisfaction as how it felt afterwards, with the System Usability Scale of *Designing with users: personas, Wizard of Oz and usability tests*.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Success.** Nielsen (2001) calls the **success rate** "the percentage of users who were able to complete a task in a study". Nielsen sometimes gives "partial credit for a partially successful task", with levels from complete success to failure, and then advises "that you assign word labels to levels of success instead of numbering them". This lesson keeps two: a tester finishes a task, or not. In the guess, the average over 1189 tasks was 78%.
        """),
        mo.md(r"""
        **Time.** The **task time** is the median time of the attempts at a task that succeeded. Sauro and Lewis (2010) looked at 61 tasks from 7 studies: "The distribution of task time data in usability studies is positively skewed." The reason: "This skew comes from users who take an unusually long time to complete the task". One slow tester pulls the mean up, so a median says more. For fewer than 25 users, they found another average, the geometric mean, closer still; for more, "the sample median does a good job". The course takes only the attempts that succeeded: a tester who gives up after 30 seconds would make a task look fast, and the failure already counts in the success rate.
        """),
        mo.md(r"""
        **Your application.** Before a test, write down what you test: its name, what it is for, who uses it, which data it gets, and which decisions about people it affects, if any. Then the tasks: things a real user would want to do, each with a clear end, such as "find the form for a parking permit". The project comes back to the same application in the module on law, where its next step takes it through the AI Act and the GDPR; that step needs the users, the data and the decisions you write down here.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **usability** | yoo-zuh-BIL-ih-tee | how well specified users reach specified goals with a product: effectively, efficiently and with satisfaction | — |
        | **success rate** | | the share of the attempts at a task that succeeded, from 0 to 1 | `success_rate(attempts, task)` |
        | **task time** | | the median time in seconds of the attempts at a task that succeeded | `task_time(attempts, task)` |
        | `application` | | in your project: the dictionary that describes your AI application, with its tasks | `application["tasks"]` |
        """),
        L.watch_out("TownBot, its five testers, their attempts and their answers are made up by the course; the studies and their numbers are real. When you test with people yourself: ask first, say that you test the application and not them, let them stop whenever they want, and write down no names, only tester 1, tester 2."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To test an application with people:

    1. Describe the application, and write at least three tasks, each with a clear end.
    2. Find testers who match the users, at least a few, and let each one try every task without your help. Write down for each attempt whether it succeeded, and how many seconds it took.
    3. After the tasks, let each tester answer the ten statements of the System Usability Scale.
    4. Per task, compute the success rate and the median time of the attempts that succeeded; then the SUS score of each tester. Look first at the task with the lowest success rate.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    TownBot is a made-up chatbot on the website of a town, and five testers tried its three tasks. The course keeps their attempts in `C.ATTEMPTS`. Each attempt is a tuple of three values: the number of the task, whether it succeeded (`True` or `False`), and the seconds it took. `for number, done, seconds in attempts:` takes each tuple apart into its three names. The cell picks the attempts at task 2, finding the form for a parking permit. Run the cell.
    """)
    return


@app.cell
def example_attempts():
    attempts = C.ATTEMPTS
    for number, done, seconds in attempts:
        if number == 2:
            print(done, seconds)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Five testers tried task 2, and three of them succeeded: a success rate of 3 / 5 = 0.6. The three who found the form took 95, 160 and 110 seconds; sorted, 95, 110 and 160, so the median is 110. The two who gave up stopped after 30 and 45 seconds. Counted along, they would pull the median down to 95, as if the task went faster. In Exercise 1, you describe your own application; in Exercises 2 and 3, you compute these numbers for any task.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_application():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Your application

        `application` is a dictionary that describes the AI application you will test. Choose one you can use yourself, such as a chatbot, the search in the photo app of your phone, or a translation app. It has six keys: `name`, `purpose` (what it is for), `users` (who uses it), `data` (which data it gets), `decisions` (which decisions about people it affects, or none) and `tasks`, a list of at least three tasks that a tester can try. Replace each `...` with your own text between quotes, and the `...` in the list of `tasks` with your tasks.

        The check reads whether each of the first five keys has a text, and whether `tasks` holds at least three tasks, each a text. What you write is yours. Once it is right, your description goes into your project.
        """),
        L.task("Describe your own AI application, with at least three tasks."),
    ])
    return


@app.cell(hide_code=True)
def exercise_application():
    box_application = L.code_box("application", lines=10)
    box_application
    return (box_application,)


@app.cell(hide_code=True)
def check_application(box_application):
    result_application = L.check("application", box_application.value)
    result_application
    return (result_application,)


@app.cell(hide_code=True)
def hints_application():
    L.hints(
        "application",
        [
            "A dictionary pairs each key with a value, such as `\"name\": \"TownBot\"`, with a comma after each pair. Each `...` becomes a text between quotes; under `tasks` comes a list of texts between square brackets.",
            "Check by hand with `len(application[\"tasks\"])`: it counts your tasks, and a test needs three or more. So the check expects a number of 3 or more, and a text for each of the other five keys.",
            "`    \"tasks\": [\"___\", \"___\", \"___\"],`",
        ],
        why="The solution describes TownBot, the chatbot of the worked example. The check reads only whether each field has a text, so any application of your own is right too, with at least three tasks: with fewer, one task that goes wrong decides the whole test.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_success():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Did it work?

        `success_rate(attempts, task)` gives the success rate of one task: the share of the attempts at `task` that succeeded, from 0 to 1. `attempts` is a list of tuples, as in the worked example. The loop takes each one apart into `number`, `done` and `seconds`; for each attempt at `task`, `tried` grows by one, and `succeeded` too when `done` is `True`. When nobody tried the task, the function gives `None`. Replace the `...` with the share.

        The check calls `success_rate([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)], 1)`, which should give `0.75`. Then `success_rate([(2, True, 30), (2, True, 45)], 2)`, which should give `1.0`, and `success_rate([(3, False, 200)], 3)`, which should give `0.0`. Then more cases, with attempts at several tasks mixed, and the test of TownBot among them.
        """),
        L.task("Give the share of the attempts at this task that succeeded."),
    ])
    return


@app.cell(hide_code=True)
def exercise_success():
    box_success = L.code_box("success", lines=12)
    box_success
    return (box_success,)


@app.cell(hide_code=True)
def check_success(box_success):
    result_success = L.check("success", box_success.value)
    result_success
    return (result_success,)


@app.cell(hide_code=True)
def hints_success():
    L.hints(
        "success",
        [
            "After the loop, `tried` holds how many attempts were at this task, and `succeeded` how many of those worked. The share is one of the two divided by the other.",
            "Check by hand with `success_rate([(1, True, 20), (2, False, 15), (2, True, 80), (1, False, 9)], 2)`: two attempts were at task 2, and one of them succeeded. So the check expects `0.5`.",
            "`    return ___ / ___`",
        ],
        why="`succeeded / tried` divides the attempts that worked by all the attempts at this task. With `len(attempts)` below the line, the attempts at the other tasks count too. The check first shows cases in which every attempt is at the same task, so that `len(attempts)` only goes wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_timing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long did it take?

        `task_time(attempts, task)` gives the task time: the median time of the attempts at `task` that succeeded. The loop takes each attempt apart into `number`, `done` and `seconds`, and `times.append(seconds)` keeps the time of an attempt in `times`. When `len(times)` is 0, nobody succeeded, and the function gives `None`. The last lines find the median, as in *Describing data: mean, median and spread*: `times.sort()` sorts the times, and `middle` is the place in the middle, since `//` divides and drops what is left over. `len(times) % 2 == 1` is true for an odd number of times, since `%` gives the remainder; with an even number, the median is the mean of the two in the middle. Replace the `...` with a condition: the attempt is at this task, and it succeeded.

        The check calls `task_time([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)], 1)`, which should give `50`. Then `task_time([(2, True, 30), (2, True, 45)], 2)`, which should give `37.5`, and `task_time([(3, False, 200)], 3)`, which should give `None`. Then more cases, with attempts at several tasks mixed, and the test of TownBot among them.
        """),
        L.task("Keep the time of an attempt only when it is at this task and it succeeded."),
    ])
    return


@app.cell(hide_code=True)
def exercise_timing():
    box_timing = L.code_box("timing", lines=13)
    box_timing
    return (box_timing,)


@app.cell(hide_code=True)
def check_timing(box_timing):
    result_timing = L.check("timing", box_timing.value)
    result_timing
    return (result_timing,)


@app.cell(hide_code=True)
def hints_timing():
    L.hints(
        "timing",
        [
            "`number` is the task of an attempt, and `done` says whether it succeeded. Keep the time only when both fit: `number` equals `task`, and `done` is `True`. Two conditions are joined with `and`.",
            "Check by hand with `task_time([(1, True, 20), (2, True, 70), (2, True, 80), (1, True, 9)], 1)`: the two attempts at task 1 took 20 and 9 seconds, and the median of two times is their mean. So the check expects `14.5`.",
            "`        if ___ == task and ___:`",
        ],
        why="`number == task and done` keeps an attempt only when it is at this task and it succeeded. With `done` alone, the attempts at the other tasks count too. The check first shows cases in which every attempt is at the same task, so that `done` alone only goes wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_own_test():
    mo.vstack([
        mo.md(r"""
        ### What your project can do now

        Now test your application for real. Find a few people who match its users; if nobody is around, test it yourself, knowing that you are not a new user. Give each tester your tasks one by one, without helping, and time each attempt with a stopwatch. Write down whether it succeeded; a tester who gives up, or takes longer than five minutes, did not succeed. After the tasks, let each tester answer the ten statements of the System Usability Scale, from 1, strongly disagree, to 5, strongly agree:
        """),
        mo.Html(C.statements(L.lang)),
        mo.md(r"""
        Then replace the attempts and the answers of TownBot in the cell below with those of your own test: in `my_attempts`, a tuple for each attempt, and in `my_sus`, a list of ten answers for each tester. Run the cell. The report under it uses your `success_rate` and `task_time`, and the tasks of your `application`.
        """),
    ])
    return


@app.cell
def my_test():
    my_attempts = [
        (1, True, 35), (2, True, 95), (3, True, 70),
        (1, True, 52), (2, False, 30), (3, True, 64),
        (1, True, 41), (2, True, 160), (3, False, 200),
        (1, True, 38), (2, True, 110), (3, True, 58),
        (1, True, 120), (2, False, 45), (3, True, 81),
    ]
    my_sus = [
        [4, 2, 4, 2, 4, 2, 4, 2, 4, 2],
        [3, 3, 3, 2, 4, 3, 3, 3, 3, 2],
        [5, 1, 4, 2, 5, 1, 4, 1, 5, 2],
        [4, 2, 4, 1, 4, 2, 4, 2, 3, 2],
        [2, 4, 3, 3, 3, 4, 2, 4, 3, 3],
    ]
    return my_attempts, my_sus


@app.cell(hide_code=True)
def demo_report(my_attempts, my_sus, result_application, result_success, result_timing):
    _r = (result_application, result_success, result_timing)   # so that this cell runs after every check
    mo.Html(C.report(my_attempts, my_sus, L.lang))
    return


@app.cell(hide_code=True)
def text_exercise_claim():
    mo.md(r"""
    ### Exercise 4. One sentence in the report

    Use the report of TownBot's test: all 5 testers finished task 1, in a median of 41 seconds; 3 of the 5 finished task 2, in 110 seconds; 4 of the 5 finished task 3, in 67 seconds; and the mean SUS score is 67.
    """)
    return


@app.cell(hide_code=True)
def choice_claim_cell():
    choice_claim = L.choice(
        "claim",
        question="Which sentence belongs in TownBot's report?",
        options={
            "people": "40% of the people in the town cannot find the parking form with TownBot",
            "percent": "TownBot is 67% usable, since its mean SUS score is 67",
            "right": "Two of the five testers did not find the parking form: fix task 2 first, then test again",
            "fast": "Task 2 is quick for most people: half of all its attempts, the failed ones included, ended within 95 seconds",
        },
        correct="right",
        why={
            "right": "Right: five testers show where people get stuck, and a test after the fix shows whether it helped. Which task would you look at after task 2?",
            "people": "Five testers say little about all the people in a town: with other testers, the share could come out quite different. What can five testers show you?",
            "percent": "A SUS score is not a percentage, even though it runs from 0 to 100. What does the report show about each task?",
            "fast": "The two failed attempts were short because those testers gave up, not because the task went fast. Which attempts does the time of a task belong to?",
        },
    )
    choice_claim
    return (choice_claim,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Judging output with people](/course/open/hai-human-evaluation?lang=en), people judged what a system makes; here, people tried an application, and you counted what happened. By your `success_rate`, every tester finished task 1 of TownBot, three of five task 2, and four of five task 3: 12 of the 15 attempts, 80%, close to the 78% that Sauro found on average. By your `task_time`, task 2 takes 110 seconds; with the two testers who gave up, it would look faster, at 95. The mean SUS score, 67, is just below the average of 68, while the median is 75: one tester at 37.5 pulls the mean down, as a slow tester pulls up a mean time. Your description is in your project now; the module on law takes the same application through the AI Act and the GDPR. In *Ethical theories applied to AI*, you look at one decision of an AI system through several ethical theories.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_claim, result_application, result_success, result_timing):
    L.wrap_up(result_application, result_success, result_timing, choice_claim)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
