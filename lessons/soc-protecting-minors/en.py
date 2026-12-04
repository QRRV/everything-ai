# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-protecting-minors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-protecting-minors", "en")
    C = L.checks   # through, refused and lowest_limit, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en), and one about [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_did():
    quick_did = L.choice(
        "quick-did",
        question="In `did(bot, wait)`, the scores of a chatbot group drop by 5 points on average, so `change(bot)` gives `-5`, and the scores of a group that waited drop by 2, so `change(wait)` gives `-2`. What does `did` give?",
        options={
            "flip": "`3`",
            "right": "`-3`: the chatbot group drops 3 points more",
            "sum": "`-7`",
            "alone": "`-5`, as the group that waited got no chatbot, so its drop says nothing about what the chatbot does",
        },
        correct="right",
        why={
            "right": "Right: `did` gives `change(bot) - change(wait)`, and `-5 - (-2)` is `-3`. Why is the drop of 5 points alone not what the chatbot adds?",
            "flip": "`3` subtracts the other way round. Which change comes first in `did`? See [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en).",
            "sum": "`-7` adds the two drops. Does the drop of the group that waited count for the chatbot, or does it come off? See [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en).",
            "alone": "The group that waited dropped too, without a chatbot. How much of the 5 points is left once you take that away? See [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en).",
        },
    )
    quick_did
    return (quick_did,)


@app.cell(hide_code=True)
def quick_check_recall():
    quick_recall = L.choice(
        "quick-recall",
        question="A spam filter marks 5 emails as spam, and 4 of them really are spam. Another 4 spam emails slip through without a mark. What is the recall of the filter?",
        options={
            "precision": "`0.8`: 4 of the 5 marked emails",
            "count": "`4`",
            "right": "`0.5`: it finds 4 of the 8 spam emails",
            "marked": "`0.625`, as the filter marks 5 emails and there are 8 spam emails, so it catches 5 of the 8",
        },
        correct="right",
        why={
            "right": "Right: of the 8 spam emails, the filter finds 4. If the filter needs a higher probability before it marks an email, which of its two mistakes grows?",
            "precision": "`0.8` is the precision: of what the filter marks, the share that is spam. Of all the spam emails, how many does it find? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "count": "`4` is the number of spam emails found, not a share. Out of how many spam emails? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "marked": "One of the 5 marked emails is not spam, so the filter does not find 5 spam emails. How many of the 8 does it find? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
        },
    )
    quick_recall
    return (quick_recall,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en), you saw that a chatbot can help some people, and that a chatbot for everyone can miss a crisis. In [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en), you saw that a classifier makes two kinds of mistakes, and that moving the decision threshold trades one for the other. This lesson brings the two together, in the protection of minors. Families of teenagers who died by suicide sued the makers of chatbots, with the claim that the chatbots played a part. The lawsuits pushed companies and lawmakers to act: California made rules for companion chatbots, and platforms began to check how old their users are. Most of those checks estimate, and an estimate is wrong both ways: some minors get in, and some adults are refused. Then you measure it yourself: how many made-up minors an estimator that is a few years off lets in, how many adults it refuses, and which limit keeps enough minors out.

    **An everyday example.** A 16-year-old wants to try a chatbot app. The app asks for a selfie, estimates an age of 19, and lets the teen in. A 23-year-old tries the same app, gets an estimate of 17, and has to upload an ID. Which mistake weighs more, and who decides where the limit lies?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_challenge = L.guess(
        "challenge",
        question="In May 2024, NIST, the American institute for standards, tested age estimation from faces with six algorithms on about 11 million photos. Suppose a service lets in everyone whom an algorithm estimates at 25 or older. Of the young people of 14 to 17 in one set of photos, what share got through? Answer before you read on.",
        options={
            "none": "None at all",
            "right": "From under 1% to about 25%, depending on the algorithm",
            "few": "About 1%, for every algorithm",
            "half": "About half, for every algorithm: a face shows little of an age, so an algorithm is right about as often as a coin",
        },
        reveal="**From under 1% to about 25%.** From the report NIST IR 8525 of May 2024: with a limit of 25, the share of 14- to 17-year-olds let through, for male faces on photos of applications, ran from 0.006 for one algorithm to 0.248 for another. Below, you see why every limit trades one mistake for another, and why lawmakers ask for age checks anyway.",
    )
    guess_challenge
    return (guess_challenge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Age assurance.** **Age assurance** is any way for a service to check or estimate how old a user is: asking for a date of birth, which anyone can fill in wrong, checking an ID, a bank account or a credit card, or letting a model estimate the age from a photo of a face or from how someone uses the service. In the United Kingdom, the Online Safety Act makes services that may show harmful content to children "take action to address the risks to children on their platform from 25 July 2025." Ofcom, the regulator there, names methods that can be highly effective, such as matching a photo ID, open banking, a check by the mobile network and facial age estimation, and not "Self-declaration of age"; a method must be "technically accurate; robust; reliable; and fair." How good is an estimate from a face? In May 2024, the American National Institute of Standards and Technology, NIST, published tests of six algorithms on about 11 million photos. For people of 18 to 24, the best algorithm was off by 2.3 to 3.4 years on average, depending on the kind of photo, and the errors were generally larger for women. A service can set a challenge age: "a Challenge-T policy accepts people with age estimated at or above T", and asks the others for an ID. NIST: "The two tables show the expected tradeoff between protecting young people and inconveniencing older subjects." In the words of [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en), call an adult the positive class: a minor who gets in is a false positive, an adult who is refused is a false negative, and the age limit is the decision threshold.

        **The lawsuits.** In Florida, a lawsuit on behalf of a 14-year-old who died by suicide names the company behind Character.AI, its developers and Google. In May 2025, a federal judge in Orlando let the case go on, and was "not prepared" to hold, "at this stage", that what the chatbots wrote counts as speech under the law. Character.AI pointed to its "guardrails for children and suicide prevention resources". In January 2026, Google and Character.AI agreed in principle to settle several lawsuits by families, from Colorado, Texas and New York among others. "The legal claims included negligence, wrongful death, deceptive trade practices, and product liability.", yet "no admission of liability appears in the filings." In August 2025, the parents of a 16-year-old who died by suicide sued OpenAI and its chief executive Sam Altman in a court in California. Among other things, the lawsuit asks for "requiring OpenAI to implement age verification for all ChatGPT users". OpenAI said: "ChatGPT includes safeguards such as directing people to crisis helplines and referring them to real-world resources," and added that such safeguards "can sometimes become less reliable in long interactions". A lawsuit holds claims; a court decides whether they hold.

        **Companies and laws respond.** On 16 September 2025, OpenAI announced that it would estimate the age of users "based on how people use ChatGPT", and, where it is unsure, "default to the under-18 experience". In some countries, it may ask for an ID, "a privacy compromise for adults". Parents can link their account to the account of a teen of 13 or older and "Receive notifications when the system detects their teen is in a moment of acute distress." On 29 October 2025, Character.AI said that users under 18 would lose open-ended chats with its characters by 25 November, with a limit of two hours a day at first, and that it would add its own age assurance. By then, the American Federal Trade Commission was looking into seven companies over their chatbots. In California, governor Gavin Newsom signed SB 243 on 13 October 2025, after votes of 33 to 3 in the Senate and 59 to 1 in the Assembly; the law took effect on 1 January 2026. A companion chatbot must say that it is "artificially generated and not human." when a person could think otherwise. To a user it knows to be a minor, it must say so "at least every three hours", in a notice that "reminds the user to take a break". And the operator needs a protocol that "refers the user to crisis service providers, including a suicide hotline or crisis text line". From July 2027, operators report every year to the Office of Suicide Prevention of the state, and a person harmed can sue for damages of at least 1,000 dollars per violation.

        **What it means.** An age check that estimates makes two kinds of mistakes, and the limit decides how they weigh: a higher limit lets fewer minors in and refuses more adults, who then need another way in, such as an ID, at a cost to their privacy. A check guards only the door where it stands, so a chatbot that teens can use also needs the safeguards of [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en): noticing a crisis, and referring the person to people. The lawsuits hold claims that courts have not decided, and a settlement admits no liability. If you are struggling yourself, talk to someone you trust or to your doctor. In a crisis, you can call a crisis line, day and night: 113 Zelfmoordpreventie at 113 or 0800-0113 in the Netherlands, the Zelfmoordlijn at 1813 in Belgium, and the 988 Suicide and Crisis Lifeline at 988 in the United States.

        **From research to code.** `through(people, limit)` gives the share of the minors in `people` that an age check with the limit `limit` lets in: the false positives among the minors. `refused(people, limit)` gives the share of the adults that the check refuses: the false negatives among the adults. `lowest_limit(people, limits, most)` gives the lowest limit at which at most a share `most` of the minors gets in, as a service would pick its challenge age.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the four outcomes of an age check: a minor who is stopped and an adult who gets in are right, and a minor who gets in and an adult who is refused are its two mistakes. Under it, a timeline from the decision of the judge in Florida in May 2025 to the law of California taking effect in January 2026.

        **The data in code.** `C.PEOPLE` holds twenty made-up people as pairs of a real age and the age an estimator guesses from a photo, such as `[17, 22.5]`: a 17-year-old who looks 22.5. Ten of them are under 18. The guesses are off by 2.3 years on average, close to the best algorithm of NIST for young adults, yet one guess is off by 5.5 years. `C.LIMITS` holds the limits from 18 to 25. `C.through`, `C.refused` and `C.lowest_limit` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **age assurance** | AYJ uh-SHOOR-uns | any way for a service to check or estimate how old a user is: a date of birth, an ID, a bank account or a credit card, or a model that estimates the age from a face or from how someone uses the service | `C.through` |
        """),
        L.watch_out("An age check that estimates makes two kinds of mistakes: a higher limit lets fewer minors in and refuses more adults, so no limit removes both."),
        L.watch_out("Split people into minors and adults by their real age, never by the guess: the guess only decides who gets in."),
        L.watch_out("A lawsuit holds claims, not facts a court has found, and a settlement admits no liability."),
        L.watch_out("The people and guesses in this lesson are made up; NIST tested millions of real photos."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To choose an age limit for an estimator:

        1. Collect people whose real age you know, with the age the estimator guesses for each.
        2. Split them into minors and adults by their real age, never by the guess.
        3. For each limit, work out the share of the minors whose guess is at or above it: they get in.
        4. For each limit, work out the share of the adults whose guess is below it: they are refused.
        5. Pick the lowest limit at which the share of minors who get in is small enough.
        6. Give the adults who are refused another way in, such as an ID, and compare the results for different groups, such as women and men.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    At a limit of 18, how many minors get in and how many adults are refused, and which limit lets in at most one minor in ten? The cell shows `C.through` and `C.refused` of `C.PEOPLE` at 18, and `C.lowest_limit` of `C.PEOPLE` and `C.LIMITS` with a share of `0.1`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.through(C.PEOPLE, 18))
    print(C.refused(C.PEOPLE, 18))
    print(C.lowest_limit(C.PEOPLE, C.LIMITS, 0.1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.4`: at a limit of 18, 4 of the 10 minors get in, as the estimator guesses them at 18 or older. `0.2`: at the same limit, 2 of the 10 adults are refused, as they look younger than 18. `20`: the lowest limit in `C.LIMITS` at which at most 1 minor in 10 gets in; there, 4 of the 10 adults are refused. In Exercise 1, you write `through`; in Exercise 2, `refused`; and in Exercise 3, `lowest_limit`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_through():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which minors get in?

        `through(people, limit)` gives the share of the minors in `people` that an age check with the limit `limit` lets in. `people` is a list of pairs, such as `C.PEOPLE`, and each pair holds a person's real age and the age the estimator guesses. `minors = [...]` should hold the guess of each person whose real age is under 18. In a comprehension, `for age, guess in people` gives the two values of each pair a name. `passed` keeps the guesses at or above the limit, and `len(passed) / len(minors)` gives their share. Replace the `...` with a comprehension that gives the guesses of the minors.

        The check calls `through(C.PEOPLE, 18)`, which should give `0.4`. Then `through([[16, 19.0], [17, 15.5], [25, 17.0]], 18)`, which should give `0.5`. Then more cases, with other limits, an 18-year-old and a child of 12, such as `through([[12, 18.5], [15, 16.0], [30, 31.0]], 18)`, among them.
        """),
        L.task("Make `minors` hold the guess of each person in `people` whose real age is under 18."),
    ])
    return


@app.cell(hide_code=True)
def exercise_through():
    box_through = L.code_box("through", lines=5)
    box_through
    return (box_through,)


@app.cell(hide_code=True)
def check_through(box_through):
    result_through = L.check("through", box_through.value)
    result_through
    return (result_through,)


@app.cell(hide_code=True)
def hints_through():
    L.hints(
        "through",
        [
            "`minors` should hold one guess for each minor. Go through `people` with `for age, guess in people`, so that `age` is the real age and `guess` the estimate. Which of the two decides who is a minor, and which of the two do you keep?",
            "Check by hand: in `through([[16, 19.0], [17, 15.5], [25, 17.0]], 18)`, the minors are the first two people, guessed at 19.0 and 15.5; only 19.0 is at or above 18, so it should give `0.5`. The person of 25 is not a minor, whatever the guess. A hidden case is `through([[12, 18.5], [15, 16.0], [30, 31.0]], 18)`: the child of 12 looks 18.5 and gets in, and the 15-year-old does not, so it should give `0.5`.",
            "`    minors = [guess for age, guess in people if ___]`",
        ],
        why="`guess for age, guess in people if age < 18` keeps the guess of each person whose real age is under 18: the real age decides who is a minor, and the guess decides who gets in.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_refused():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which adults are refused?

        `refused(people, limit)` gives the share of the adults in `people` that an age check with the limit `limit` refuses. `people` is a list of pairs, as in Exercise 1, such as `C.PEOPLE`. `adults = [guess for age, guess in people if age >= 18]` keeps the guesses of the people of 18 or older. `wrong = [...]` should keep the guesses in `adults` that are below `limit`, and `len(wrong) / len(adults)` gives their share. Replace the `...` with a comprehension that keeps those guesses.

        The check calls `refused(C.PEOPLE, 20)`, which should give `0.4`. Then `refused([[30, 26.0], [19, 21.0], [15, 17.0]], 25)`, which should give `0.5`. Then more cases, with other limits, a guess right at the limit and an adult guessed far too young, such as `refused([[18, 18.0], [40, 39.5]], 18)`, among them.
        """),
        L.task("Make `wrong` keep the guesses in `adults` that are below `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_refused():
    box_refused = L.code_box("refused", lines=5)
    box_refused
    return (box_refused,)


@app.cell(hide_code=True)
def check_refused(box_refused):
    result_refused = L.check("refused", box_refused.value)
    result_refused
    return (result_refused,)


@app.cell(hide_code=True)
def hints_refused():
    L.hints(
        "refused",
        [
            "`wrong` should hold the guesses in `adults` that the check stops. Go through `adults` with `guess`, as `minors` went through `people` in Exercise 1. Which comparison of `guess` with `limit` means that the check refuses?",
            "Check by hand: in `refused([[30, 26.0], [19, 21.0], [15, 17.0]], 25)`, the adults are the first two people, guessed at 26.0 and 21.0; only 21.0 is below 25, so it should give `0.5`. A hidden case is `refused([[18, 18.0], [40, 39.5]], 18)`: the 18-year-old is guessed at exactly 18.0, which is not below the limit, so the check lets that person in, and it should give `0`.",
            "`    wrong = [guess for guess in adults if ___]`",
        ],
        why="`guess for guess in adults if guess < limit` keeps the guess of each adult below the limit: the check refuses those adults, and a guess right at the limit gets in.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lowest_limit():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The lowest limit

        `lowest_limit(people, limits, most)` gives the lowest limit in `limits` at which at most a share `most` of the minors gets in. `for limit in sorted(limits)` goes through the limits from low to high, and the function returns the first limit that passes the test after `if`; when none passes, it returns `None`. The box knows the course's `through` and `refused`, so `through(people, limit)` gives the share of minors that get in at `limit`. Replace the `...` after `if` with a test of whether that share is at most `most`.

        The check calls `lowest_limit(C.PEOPLE, C.LIMITS, 0.2)`, which should give `20`. Then `lowest_limit(C.PEOPLE, [25, 19, 22], 0.05)`, which should give `25`. Then more cases, with a share that no limit reaches, limits out of order and a share that is reached exactly, such as `lowest_limit(C.PEOPLE, C.LIMITS, 0.1)`, among them.
        """),
        L.task("Make the test after `if` say whether the share of minors that get in at `limit` is at most `most`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lowest_limit():
    box_lowest_limit = L.code_box("lowest_limit", lines=6)
    box_lowest_limit
    return (box_lowest_limit,)


@app.cell(hide_code=True)
def check_lowest_limit(box_lowest_limit):
    result_lowest_limit = L.check("lowest_limit", box_lowest_limit.value)
    result_lowest_limit
    return (result_lowest_limit,)


@app.cell(hide_code=True)
def hints_lowest_limit():
    L.hints(
        "lowest_limit",
        [
            "The test should say whether few enough minors get in at `limit`. Call `through` with `people` and `limit` to get that share. Which comparison with `most` says that the share is at most `most`?",
            "Check by hand: with `C.PEOPLE`, `through` gives `0.4` at 18, `0.3` at 19 and `0.1` at 20. In `lowest_limit(C.PEOPLE, C.LIMITS, 0.2)`, 18 and 19 let too many minors in, and 20 is the first limit at or under `0.2`, so it should give `20`. A hidden case is `lowest_limit(C.PEOPLE, C.LIMITS, 0.1)`: at 20, the share is exactly `0.1`, which is at most `0.1`, so it should give `20` as well.",
            "`        if ___ <= most:`",
        ],
        why="`through(people, limit) <= most` holds at the first limit, from low to high, at which the share of minors who get in is at most `most`; with `<=`, a share of exactly `most` counts as well.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Raise the limit?

    A chatbot app checks the age of new users with an estimator and a limit of 18. A news report finds that 4 in 10 minors get through, and asks the app to raise the limit to 25, with the same estimator.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What happens when the app raises the limit from 18 to 25?",
        options={
            "both": "Fewer minors get in, and fewer adults are refused",
            "right": "Fewer minors get in, and more adults are refused, who then need another way to show their age",
            "same": "Nothing changes, as the estimator stays the same",
            "perfect": "No minor gets in and no adult is refused any more, as an estimator that is only a few years off never guesses a minor at 25 or an adult under it",
        },
        correct="right",
        why={
            "right": "Right: in the data of this lesson, the share of minors who get in drops from 0.4 to 0, and the share of adults refused rises from 0.2 to 0.7. What could the app offer the adults it refuses?",
            "both": "A higher limit makes it harder for everyone to get in. What happens to an adult of 24 who is guessed at 22?",
            "same": "The estimator stays the same, but the limit decides who gets in. What happens to a minor who is guessed at 19?",
            "perfect": "In the data of this lesson, no minor gets in at 25, yet 7 of the 10 adults are refused. What does a limit that high cost the adults?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Chatbots in mental health care](/course/open/soc-mental-health-apps?lang=en), you saw that a chatbot can miss a crisis, and that it should refer people to help. In [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en), you saw that a classifier makes two kinds of mistakes, traded by a threshold. Here, the two meet in the protection of minors: lawsuits on behalf of teenagers, rules for companion chatbots, and age checks that estimate. Your `through` showed 0.40 of the minors getting in at a limit of 18, and 0.00 from 23 on. Your `refused` showed 0.20 of the adults refused at 18, and 0.70 at 25. And your `lowest_limit` showed that letting in at most 0.10 of the minors takes a limit of 20, where 0.40 of the adults are refused. Next on the route of this domain comes *Who is left out? Accessibility and the digital divide*: who misses out when AI works well for some people and some languages, and poorly for others.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_lowest_limit, result_refused, result_through):
    L.wrap_up(result_through, result_refused, result_lowest_limit, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
