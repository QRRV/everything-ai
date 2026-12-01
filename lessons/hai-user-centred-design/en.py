# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-user-centred-design. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-user-centred-design", "en")
    C = L.checks   # sus and testers_needed, the made-up testers of a library chatbot, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en) and [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fallback():
    quick_fallback = L.choice(
        "quick-fallback",
        question="A made-up chatbot of a shop did not understand a customer twice. What does a good fallback strategy do now?",
        options={
            "right": "Hand over to a person, or offer another way",
            "repeat": "Ask the same question again",
            "guess": "Guess the most likely answer",
            "end": "End the chat without a word, since a third try would only annoy the customer more",
        },
        correct="right",
        why={
            "right": "Right: when repair keeps failing, a fallback takes over, so that nobody stays stuck. But whether a design like this works, only its users can show. Who should try it before it goes live?",
            "repeat": "The same question after two misses rarely works. What took over when repair kept failing? See [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en).",
            "guess": "A guess after two misses can book the wrong thing. What took over when repair kept failing? See [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en).",
            "end": "Ending the chat leaves the customer stuck. What did people trust most once the repair had failed? See [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en).",
        },
    )
    quick_fallback
    return (quick_fallback,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Five testers give a system the scores 80, 22.5, 95, 67.5 and 50. What is the median?",
        options={
            "mean": "63",
            "right": "67.5",
            "low": "22.5",
            "middle": "95, since it stands in the middle of the list",
        },
        correct="right",
        why={
            "right": "Right: sorted, the scores are 22.5, 50, 67.5, 80 and 95, and 67.5 is the middle one. In this lesson, you compute such scores yourself, from the answers of testers. Why can one very low score pull the mean down more than the median?",
            "mean": "63 is the mean: the sum divided by five. What is the middle value once you sort the scores? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "low": "22.5 is the lowest score. What is the middle value once you sort the scores? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "middle": "95 stands in the middle of the list as given, but the list is not sorted. What is the middle value once you sort the scores? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The people who build a system know it too well. They know which words it understands, where each button is, and what it means when it says nothing. The people who will use it know none of this, and they come with their own goals, words and situations. A design that seems clear to its makers can therefore confuse almost everyone else. In [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en), you wrote out the paths of a conversation. Whether those paths work, only the people who talk to the system can show. This lesson is about designing with them: from the start, and round after round.

    **An everyday example.** You explain the way to your house to a friend: left at the bakery, then the third street on the right. You know the way so well that you forget that the bakery closed two years ago. Only when your friend calls, lost, do you see what your directions left out.
    """)
    return


@app.cell(hide_code=True)
def predict_five():
    guess_five = L.guess(
        "five",
        question="Nielsen and Landauer looked at 11 studies in which people tested designs. On average, one test user found 31% of the problems of a design. Which share of the problems do five test users find together? Answer before you read on.",
        options={
            "half": "About 50%",
            "most": "About 65%",
            "right": "About 85%",
            "all": "All of them, since five times 31% is more than 100%",
        },
        reveal="**About 85%.** Each new user runs into many of the problems that the others found already. Nielsen (2000) puts it like this: \"As you add more and more users, you learn less and less because you will keep seeing the same things again and again.\" By the model of Nielsen and Landauer (1993), five users find 84.4% of the problems, and Nielsen rounds this up: \"After the first study with five participants has found 85% of the usability problems, you will want to fix these problems in a redesign.\"",
    )
    guess_five
    return (guess_five,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Designing with users.** In 1985, Gould and Lewis described three principles for designing a usable system: "early and continual focus on users", "empirical measurement of usage", and "iterative design whereby the system (simulated, prototype, and real) is modified, tested, modified again, tested again". Today, the standard ISO 9241-210 describes the same approach, with six principles, among them "users are involved throughout design and development" and "the process is iterative". **Human-centered design** is designing a system around the people who will use it, by studying their situation, involving them early, and testing and improving the design in rounds.
        """),
        mo.md(r"""
        **Personas.** A team cannot keep hundreds of users in mind, and "the user" easily becomes someone like the team itself. Alan Cooper described personas in a book of 1999: "Personas are not real people, but they represent them throughout the design process." And: "They are hypothetical archetypes of actual users." A **persona** is a made-up but concrete user, with a name, a goal and a situation, built from research with real users, so that a design team keeps the same people in mind. Pruitt and Grudin (2003) write that "their greatest value is in providing a shared basis for communication." But they also describe personas that failed: "either they were obviously designed by committee (not based on data) or the relationship to data was not clear." A scenario is a short story of a persona who uses the system for one goal, step by step.
        """),
        mo.md(r"""
        **Wizard of Oz.** How do you test an AI system that does not exist yet? In 1984, Kelley at IBM described a way for a program that would understand typed English: "an experimental simulation which I call the OZ paradigm, in which experimental participants are given the impression that they are interacting with a program that understands English as well as another human would." Behind the screen sat a person: "The experimenter surreptitiously intercepts communications between participant and program, supplying answers and new inputs as needed." From what 15 people typed, Kelley built the language processor, until "the experimenter was phased out of the communications loop". A **Wizard of Oz** test is a test of a system that does not exist yet, in which a hidden person plays the system while the test user thinks that a computer answers, and the test is explained to the user afterwards. Dahlbäck, Jönsson and Ahrenberg (1993) call that person "the wizard", and ask for "a debriefing session afterwards, explaining what you have done and why you found it necessary to do so".
        """),
        mo.md(r"""
        **Testing with five users.** **Usability testing** is watching real users try to do tasks with a system, to find out where they get stuck, make mistakes or misunderstand it. Nielsen and Landauer (1993) counted the problems found in 11 studies. One user found on average 31% of them, and in the words of Nielsen (2000): "The typical value of L is 31%, averaged across a large number of projects we studied." If each user finds each problem with a chance of 31%, then n users together find the share 1 minus 0.69 to the power n, so five users find about 85%. "After the fifth user, you are wasting your time by observing the same findings repeatedly but not learning much new." To find all problems, "you need to test with at least 15 users", so Nielsen advises: "Spend this budget on 3 studies with 5 users each!" Fix what the first five found, and test the new design with five others. Five is a rule for one group of users: "You need to test additional users when a website has several highly distinct groups of users."
        """),
        mo.md(r"""
        **A score for usability.** After a test, many teams ask each user to fill in a short questionnaire. Brooke built one at Digital Equipment in the UK: "So, in 1986, I made SUS freely available to a number of colleagues". From "a pool of 50 potential questionnaire statements" the team kept 10, half positive, such as "I thought the system was easy to use.", and half negative, such as "I found the system unnecessarily complex." In Brooke's words: "We alternated the items in order to avoid response biases". The **System Usability Scale** is a questionnaire of ten statements about how easy a system is to use, each answered from 1, strongly disagree, to 5, strongly agree, which together give one score from 0 to 100. "For items 1, 3, 5, 7, and 9 (the positively worded items) the score contribution is the scale position minus 1." "For items 2, 4, 6, 8, and 10 (the negatively worded items), the contribution is 5 minus the scale position." "You then multiply the sum of the scores by 2.5 to obtain the overall value of SUS." But "SUS scores are not percentages, despite returning a value between 0 and 100." Sauro (2013) found: "When looking at scores from 500 products, we found the average SUS score to be a 68." And: "Eleven percent of researchers mis-scored the SUS, because they forgot to reverse the even items." Bangor, Kortum and Miller (2009) found a mean of 69.5 in 3,463 questionnaires.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The four steps go round: after each test, the team learns something new about its users, and the design gets better in the next round.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **human-centered design** | HYOO-mun SEN-terd dih-ZINE | designing a system around the people who will use it, by studying their situation, involving them early, and testing and improving the design in rounds | — |
        | **persona** | pur-SOH-nuh | a made-up but concrete user, with a name, a goal and a situation, built from research with real users, so that a design team keeps the same people in mind | — |
        | **Wizard of Oz** | WIZ-urd uv OZ | a test of a system that does not exist yet, in which a hidden person plays the system while the test user thinks that a computer answers, and the test is explained to the user afterwards | — |
        | **usability testing** | yoo-zuh-BIL-uh-tee TEST-ing | watching real users try to do tasks with a system, to find out where they get stuck, make mistakes or misunderstand it | `testers_needed(rate, goal)` |
        | **System Usability Scale** | SIS-tum yoo-zuh-BIL-uh-tee SKALE | a questionnaire of ten statements about how easy a system is to use, each answered from 1, strongly disagree, to 5, strongly agree, which together give one score from 0 to 100 | `sus(answers)` |
        """),
        L.watch_out("The library chatbot with its six testers and their answers, the rule for a skipped statement, the worked example and the team of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 31% per user over 11 studies, and the average of 68 over 500 products."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To design a system with its users:

    1. Find out who will use the system, and in which situation: talk to them, and sum them up in a few personas, each with a goal.
    2. Write scenarios: short stories of a persona who reaches a goal with the system.
    3. Test early with a prototype; for an AI system that does not exist yet, let a hidden person play it, and tell the testers afterwards.
    4. Let about five users do real tasks, watch where they get stuck, and let each of them fill in the SUS.
    5. Fix what you saw, and test the new design with five other users: round after round.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How much do the first five users find? By the model of Nielsen and Landauer, `n` users find the share `1 - (1 - rate) ** n` of the problems, with `rate` the share that one user finds. The `while` loop computes it for 1 to 5 users, with `rate = 0.31`, and `round(share, 3)` rounds the share to three decimals. Run the cell.
    """)
    return


@app.cell
def example_curve():
    rate = 0.31
    n = 1
    while n <= 5:
        share = 1 - (1 - rate) ** n
        print(n, round(share, 3))
        n = n + 1
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first user finds 31% of the problems, the second only about 21% more, and the fifth about 7%: each new user runs into many problems that the others found already. Five users find 84.4%, which Nielsen rounds to 85%. In Exercise 1, you compute the SUS score of one tester. In Exercise 2, you turn this loop around: how many users does a goal take?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sus():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The SUS score of one tester

        After a test, each tester answers the ten statements of the SUS, from 1, strongly disagree, to 5, strongly agree. `sus(answers)` gives the score of one tester, and `answers` holds the ten answers, in the order of the statements. `for i in range(10):` goes through them, and `answer` is the answer to statement `i + 1`: Python counts from 0, so `i in [0, 2, 4, 6, 8]` picks the odd statements 1, 3, 5, 7 and 9. The made-up app saves a skipped statement as 0, and the code makes it 3, the middle of the scale. An odd statement adds `answer - 1` to `total`, and `return total * 2.5` gives the score from 0 to 100. Replace the `...` with what an even statement adds.

        The check calls `sus([4, 2, 4, 1, 5, 2, 4, 2, 4, 1])`, which should give `82.5`. Then `sus([5, 1, 5, 1, 5, 1, 5, 1, 5, 1])`, which should give `100.0`, and `sus([2, 4, 3, 4, 2, 5, 3, 3, 2, 4])`, which should give `30.0`. Then more cases, with the six made-up testers of the picture among them.
        """),
        L.task("Add what an even statement contributes: 4 for a 1, down to 0 for a 5."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sus():
    box_sus = L.code_box("sus", lines=12)
    box_sus
    return (box_sus,)


@app.cell(hide_code=True)
def check_sus(box_sus):
    result_sus = L.check("sus", box_sus.value)
    result_sus
    return (result_sus,)


@app.cell(hide_code=True)
def hints_sus():
    L.hints(
        "sus",
        [
            "`answer` is the answer to this statement, after a skipped statement became 3. An even statement is negative, so a 1, strongly disagree, is good news and adds 4, and a 5 adds 0. `total = total + ...` adds what comes after the `+` to `total`.",
            "Check by hand with `sus([1, 5, 1, 5, 1, 5, 1, 5, 1, 5])`: each odd statement gets a 1 and adds 0, and each even statement gets a 5 and adds 0 as well. So the check expects `0.0`.",
            "`            total = total + ___`",
        ],
        why="`5 - answer` gives 4 for a 1 and 0 for a 5: an even statement says something bad about the system, so disagreeing counts in its favor. `5 - answers[i]` misses the 3 of a skipped statement, and the score of tester e then grows from 70 to 77.5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_testers_needed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many test users?

        `testers_needed(rate, goal)` gives how many test users find at least the share `goal` of the problems of a design, when one user finds the share `rate`. `n` counts the users, and `share` is the share that `n` users find, by the formula of the worked example. The `while` loop adds a user, one at a time, and computes `share` again, as long as its test is true. Replace the `...` with the test.

        The check calls `testers_needed(0.31, 0.6)`, which should give `3`. Then `testers_needed(0.12, 0.5)`, which should give `6`, and `testers_needed(0.58, 0.95)`, which should give `4`. Then more cases, with the six goals of the picture among them.
        """),
        L.task("Keep adding users as long as they find less than the goal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_testers_needed():
    box_testers_needed = L.code_box("testers_needed", lines=8)
    box_testers_needed
    return (box_testers_needed,)


@app.cell(hide_code=True)
def check_testers_needed(box_testers_needed):
    result_testers_needed = L.check("testers_needed", box_testers_needed.value)
    result_testers_needed
    return (result_testers_needed,)


@app.cell(hide_code=True)
def hints_testers_needed():
    L.hints(
        "testers_needed",
        [
            "`share` is the share of the problems that the users so far find, and `goal` the share that you want. `<` asks whether the left side is smaller than the right side.",
            "Check by hand with `testers_needed(0.5, 0.75)`: one user finds `0.5`, and two users find `1 - (1 - 0.5) ** 2`, which is `0.75`, exactly the goal. So the check expects `2`.",
            "`    while ___:`",
        ],
        why="`share < goal` keeps the loop going until the users find at least the goal. With `share <= goal`, the loop adds one user too many when a number of users finds exactly the goal, as in `testers_needed(0.5, 0.75)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A voice assistant that does not exist yet

    Use what you read about the Wizard of Oz.
    """)
    return


@app.cell(hide_code=True)
def choice_which_oz():
    choice_which = L.choice(
        "which",
        question="A made-up team wants to build a voice assistant for a library, which answers questions about opening hours and loans. Its speech recognition will take a year to build. What can the team do now, to learn how people will talk to it?",
        options={
            "survey": "Send a questionnaire about voice assistants",
            "right": "Let a hidden person play the assistant, and tell the testers afterwards",
            "guess": "Let the team guess what people will say",
            "wait": "Wait until the assistant works, since a test without the real system says nothing about how people will use it",
        },
        correct="right",
        why={
            "right": "Right: this is a Wizard of Oz test, as Kelley ran one in 1984 for a program that would understand typed English. The team hears how people really talk to the assistant, before the speech recognition exists. Why should the testers hear afterwards that a person answered?",
            "survey": "A questionnaire tells what people think about voice assistants, not what they say when they use one. How could the team hear real questions now?",
            "guess": "The team knows its own plans too well, and its guesses miss what users really say. Who should talk to the assistant?",
            "wait": "Kelley built a language processor from what people typed to a hidden person, before the program could do it alone. What could the team learn now?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Designing a conversation: turns, repair and fallback](/course/open/hai-conversation-design?lang=en), you wrote out the paths of a conversation, and in [Describing data: mean, median and spread](/course/open/stats-describe?lang=en), you summed up a column of numbers. Here, you tested a design with people, and summed up what they said. By your `sus`, the six made-up testers got a mean score of 64.2 and a median of 68.75, and 3 of them scored above the average of 68. By your `testers_needed`, 80% of the problems takes 5 users, and 99% takes 13. In *AI as an aid: accessibility*, you design for users who see, hear or move differently.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_sus, result_testers_needed):
    L.wrap_up(result_sus, result_testers_needed, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
