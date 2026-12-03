# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-algorithmic-management. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-algorithmic-management", "en")
    C = L.checks   # flagged, window_mean and unlucky, the made-up couriers and their ratings, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en) and [Random numbers and seeds](/course/open/np-random?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_trial():
    quick_trial = L.choice(
        "quick-trial",
        question="Why does a randomized controlled trial let chance decide who works with AI?",
        options={
            "turn": "So that everyone gets a turn with AI",
            "right": "So that the groups differ only by chance, and the difference in outcome shows the effect of AI",
            "best": "So that the best workers get AI first",
            "cheap": "Because chance is cheaper than a plan, and the outcome does not depend on how the groups are made, as long as both groups are large enough to count",
        },
        correct="right",
        why={
            "right": "Right: chance makes the groups alike, except for AI, so a difference in outcome comes from AI. Could you test a rule that closes accounts in a similar way, with workers who are all equally good?",
            "turn": "Giving everyone a turn is not the point: the groups should differ only by chance. Why does that matter for the outcome? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
            "best": "If the best workers get AI first, you cannot tell whether the tool or the workers made the difference. What does chance prevent? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
            "cheap": "How the groups are made matters a lot: groups chosen by hand can differ in more than AI. What does chance make sure of? See [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en).",
        },
    )
    quick_trial
    return (quick_trial,)


@app.cell(hide_code=True)
def quick_check_rng():
    quick_rng = L.choice(
        "quick-rng",
        question="`rng = np.random.default_rng(7)`, then `rng.random(size=(1000, 25))`. What do you get?",
        options={
            "right": "A matrix of 1000 rows and 25 columns of floats from 0 up to, but not including, 1",
            "turned": "A matrix of 25 rows and 1000 columns of floats from 0 to 1",
            "ints": "1000 whole numbers from 0 to 25",
            "range": "One float between 25 and 1000, since `size` gives the lowest and the highest value it may take, as the two numbers of `rng.integers` do",
        },
        correct="right",
        why={
            "right": "Right: `size=(rows, columns)` gives the shape, and `rng.random` gives floats from 0 up to 1. With seed 7 again, you get the same matrix. What could each row stand for in a simulation of couriers?",
            "turned": "The first number of `size` is the number of rows, the second the number of columns. Which comes first? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "ints": "`rng.random` gives floats from 0 up to 1, not whole numbers, and `size` gives the shape. What shape does `(1000, 25)` give? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "range": "`size` gives how many numbers, or their shape; it does not set their range. What range does `rng.random` use? See [Random numbers and seeds](/course/open/np-random?lang=en).",
        },
    )
    quick_rng
    return (quick_rng,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en), AI was a tool in the hands of a worker. On platforms for delivery and taxi rides, software is the boss: it hands out the work, sets the pay, rates the workers and can close their accounts. In this lesson, you see how such a boss works, what goes wrong when it decides on noisy numbers, and which rules now hold in the EU and in the Netherlands. With the random numbers of [Random numbers and seeds](/course/open/np-random?lang=en), you simulate couriers who are all equally good, and you count how many lose their account by chance.

    **An everyday example.** A teacher grades a student only on the last two quizzes: one bad day, and a good student looks weak. A grade over the whole year says more, and a teacher who talks with the student before deciding says more still.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_unlucky = L.guess(
        "unlucky",
        question="On a made-up delivery app, all couriers are equally good: each customer gives 1 star with a chance of 5 percent, and 5 stars otherwise, so a courier gets 4.8 on average. The app closes an account when the average of the last 25 ratings drops below 4.6. Of 1,000 such couriers, how many lose their account? Answer before you read on.",
        options={
            "none": "None: they are all good couriers",
            "right": "About 1 in 8, some 130 couriers",
            "half": "About half of them",
            "fifty": "Exactly 50, since 5 percent of all ratings are 1 star, and 5 percent of 1,000 couriers is 50",
        },
        reveal="**About 1 in 8.** In the course's simulation, 130 of 1,000 equally good couriers end up below 4.6, 13 percent: three ratings of 1 star among 25 are enough, and that happens by chance alone. In Exercise 3, `unlucky` runs this simulation for windows of different lengths.",
    )
    guess_unlucky
    return (guess_unlucky,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Algorithmic management.** On many platforms, software does the work of a manager. Min Kyung Lee and three colleagues at Carnegie Mellon University gave this a name in 2015, after interviews with 21 drivers of Uber and Lyft: they call "software algorithms that assume managerial functions" **algorithmic management**. The app hands out trips, sets prices that change with demand, and rates the drivers. Drivers who understood the app better found ways around it, such as switching it off to avoid trips they did not want.

        **Ratings as a boss.** After each trip or delivery, the customer gives a **rating**, here 1 to 5 stars. Alex Rosenblat and Luke Stark studied forums of Uber drivers from December 2014 to September 2015, and write that "passengers are empowered to act as middle managers over drivers". "Drivers need to maintain a rating of around 4.6/5 to remain active on the app", "although this requirement can vary by city". The average covered the last 500 rated trips, but "some drivers receive deactivation notices if their previous 25 or 50 trips receive low ratings". **Deactivation** means that the platform blocks or closes the account of a worker, who can then no longer work through it. In the interviews of Lee and colleagues, "a rating below 4.7 became a source of disappointment, frustration, and fear of losing their jobs".

        **Chance in a short window.** The average of the last 25 ratings jumps by chance. Take a courier for whom each customer gives 1 star with a chance of 5 percent, for a reason the courier does not control, such as rain or a late restaurant, and 5 stars otherwise. On average, that courier gets 4.8. But three ratings of 1 star among the last 25 bring the average to 4.52, below 4.6. The fewer ratings in the **window**, the more chance decides; and a rule in software that treats everyone the same is not fair for that reason alone.

        **Decided without a person.** In 2023, drivers from London, backed by their union, went to court in Amsterdam against Uber and Ola, under the GDPR, the European privacy law. Uber had closed the accounts of drivers on suspicion of fraud, without hearing them. On 4 April 2023, the Amsterdam Court of Appeal found that such decisions were taken fully automatically, without any human involvement, and that they affect the drivers significantly. Uber and Ola had to explain on which factors such decisions rest.

        **The Platform Work Directive.** On 23 October 2024, the EU adopted Directive (EU) 2024/2831: the **Platform Work Directive**. It gives people who work through a platform a right to **transparency**: the platform has to tell them which automated systems monitor them and take decisions about them. People have to oversee these systems, with "the right to override automated decisions". Decisions to restrict, suspend or close an account "should always be taken by a human being." A worker can ask for an explanation, and for a review of a decision, with a reply "in any event within two weeks of receipt of the request." Platforms may not process data on the emotional or psychological state of workers, or on their private conversations. These rules hold for employees and for self-employed people who work through a platform alike. The directive presumes an employment relationship when the platform directs and controls the work. Member states had until 2 December 2026 to put it into their own law.

        **Works councils in the Netherlands.** In the Netherlands, an employer with a **works council**, an *ondernemingsraad*, needs its consent for rules on systems "aimed at or suitable for monitoring or checking the attendance" or the performance of staff, by article 27 of the Works Councils Act. Suitable for: a system that can monitor staff needs consent, even when monitoring is not its purpose. A decision taken without that consent is invalid if the works council objects in writing within a month.

        **From research to code.** The course turns these ideas into three functions on made-up data. `flagged` applies a rule: the names of the couriers whose average is below a threshold. `window_mean` gives the mean of the last `n` ratings, the window of the rule. And `unlucky` simulates 1000 couriers who are all equally good, and counts how many fall below the threshold by chance.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Three steps of a boss made of code: customers rate each trip or delivery, the app averages the last ratings, and a rule closes the account below 4.6. Then two ways it can go: fully automatic, with no person looking and often no reasons, as in the cases before the Amsterdam court; or as the Platform Work Directive asks, with a person who decides, explains and reviews.

        **The data in code.** `C.AVERAGES` is a dict with 12 made-up couriers, from `"Ada"` to `"Lin"`, and the average of the last 25 ratings of each. All 12 are equally good: each rating was 1 star with a chance of 5 percent, and 5 stars otherwise. `C.STARS` is a list with the 500 made-up ratings of one such courier, oldest first, each 1 or 5. `C.P_ONE` is the chance of 1 star, `0.05`; `C.THRESHOLD` is the threshold of the made-up rule, `4.6`; `C.WINDOWS` lists the windows of the pictures, `[25, 50, 100, 500]`; and `C.SEED` is the seed of the simulation, `2026`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **algorithmic management** | al-guh-RITH-mik MAN-ij-ment | software that does the work of a manager: it hands out work, sets pay, rates workers and can dismiss them | `flagged` |
        | **rating** | RAY-ting | a score a customer gives after a trip or delivery, here 1 to 5 stars | `C.STARS` |
        | **deactivation** | dee-ak-tih-VAY-shun | a platform blocks or closes the account of a worker, who can then no longer work through it | |
        | **window** | WIN-doh | the most recent ratings an average looks at, such as the last 25 | `window_mean` |
        | **Platform Work Directive** | PLAT-form WURK dih-REK-tiv | the EU law of 2024 on work through platforms: transparency about automated systems, a person for decisions on an account, and a review on request | |
        | **works council** | WURKS KOWN-sul | the elected council of the staff of a company; in the Netherlands, its consent is needed for systems that can monitor staff | |
        """),
        L.watch_out("The couriers, their ratings, the rule and the chance of a 1-star rating are made up by the course: they show the ideas of the sources, not their measurements."),
        L.watch_out("The numbers 4.6 and 500 trips come from a study of Uber drivers in 2014 and 2015, and the threshold varied by city. Platforms change their rules: look at the date before you use a number."),
        L.watch_out("This lesson does not give legal advice. The rules are as of December 2026: member states had until 2 December 2026 to put the Platform Work Directive into their own law, so look up the law of your own country, and how it applies to you."),
        L.watch_out("A rule in software is not fair just because it treats everyone the same: with few ratings in the window, chance decides who falls below the threshold."),
        L.watch_out("A rating carries more than the work: a late restaurant or the weather can end up in it. Drivers in the study of Rosenblat and Stark could rarely get a rating they found unfair removed."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To check a rule that rates or dismisses workers:

        1. Write the rule down: which number, over which window of ratings, and below which threshold.
        2. Simulate workers who are all equally good, with a seed, so that anyone can repeat the run.
        3. Count how many of these good workers the rule hits by chance.
        4. Make the window longer, or let a person look before an account closes.
        5. Tell the workers the rule, the data it uses, and how they can ask for a review.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows how many ratings `C.STARS` holds, the first ten, and how many are 1 star, with `count`. Then the mean of all 500 with `np.mean`, and the averages of two couriers in `C.AVERAGES`. Last, an RNG with seed 2026 makes a matrix of 2 rows and 4 columns of random numbers, and `< 0.5` turns each into `True` or `False`. Run the cell.
    """)
    return


@app.cell
def example_ratings():
    import numpy as np

    print(len(C.STARS), C.STARS[:10], C.STARS.count(1))
    print(round(np.mean(C.STARS), 2))
    print(C.AVERAGES["Fay"], C.AVERAGES["Kai"])

    rng = np.random.default_rng(2026)
    print(rng.random(size=(2, 4)) < 0.5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.STARS` holds `500` ratings; the first ten are all `5`, and `25` of the 500 are 1 star. Their mean is `4.8`. Fay has an average of `4.52`, and Kai `4.36`: both are below 4.6, while all 12 couriers are equally good. The matrix holds `True` where a random number is below 0.5, here 5 of the 8: each row could be one courier, and each column one rating. In Exercise 1, `flagged` applies the rule; in Exercise 2, `window_mean` takes the mean of the last `n` ratings; in Exercise 3, `unlucky` makes such a matrix for 1000 couriers.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_flagged():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who loses the account?

        `flagged(averages, threshold)` gives the names of the couriers whose average is below `threshold`, in the order of the dict. `averages` is a dict like `C.AVERAGES`, with a name and an average for each courier, and `threshold` is a number like `4.6`. The loop goes through `averages.items()`: `name` is the name of a courier, and `average` its average. For each courier whose comparison is `True`, `names.append(name)` adds the name to the list `names`. A courier exactly at the threshold keeps the account. Replace the `...` with a comparison that is `True` when `average` is below `threshold`.

        The check calls `flagged(C.AVERAGES, 4.6)`, which should give `["Fay", "Kai"]`. Then `flagged(C.AVERAGES, 4.7)`, which should give `["Dana", "Fay", "Hira", "Kai"]`. Then more cases, with a courier exactly at the threshold among them.
        """),
        L.task("Make the `if` line `True` when `average` is below `threshold`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flagged():
    box_flagged = L.code_box("flagged", lines=7)
    box_flagged
    return (box_flagged,)


@app.cell(hide_code=True)
def check_flagged(box_flagged):
    result_flagged = L.check("flagged", box_flagged.value)
    result_flagged
    return (result_flagged,)


@app.cell(hide_code=True)
def hints_flagged():
    L.hints(
        "flagged",
        [
            "`average` is the average of one courier, `threshold` is the threshold of the rule, and the `if` line needs a comparison of the two. Which sign is `True` when the number on the left is smaller than the number on the right?",
            "Check by hand at 4.7: Dana and Hira have 4.68, Fay 4.52 and Kai 4.36, all below 4.7, so the list holds four names. A hidden case has a courier at exactly 4.6, with the threshold 4.6: that courier is not below the threshold, so the name does not belong in the list.",
            "`        if average ___ threshold:`",
        ],
        why="`average < threshold` is `True` only below the threshold, so a courier exactly at it keeps the account. The check first shows thresholds where no courier sits exactly at the threshold, so `<=` gives the same there; but `flagged({\"Ana\": 4.6, \"Ben\": 4.59, \"Cas\": 4.61}, 4.6)` should give `[\"Ben\"]`, not `[\"Ana\", \"Ben\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_window_mean():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The last n ratings

        `window_mean(ratings, n)` gives the mean of the last `n` ratings of `ratings`, rounded to 2 decimals. `ratings` is a list like `C.STARS`, oldest first, so the newest ratings are at the end; `n` is the size of the window, such as `25`. The first line imports `numpy` as `np`. `window` should hold the last `n` ratings; the `return` line takes their mean with `np.mean` and rounds it. Replace the `...` with the last `n` ratings of `ratings`.

        The check calls `window_mean(C.STARS, 25)`, which should give `4.52`. Then `window_mean(C.STARS, 500)`, which should give `4.8`. Then more cases, with other windows and a courier with more ratings among them.
        """),
        L.task("Make `window` the last `n` ratings of `ratings`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_window_mean():
    box_window_mean = L.code_box("window_mean", lines=7)
    box_window_mean
    return (box_window_mean,)


@app.cell(hide_code=True)
def check_window_mean(box_window_mean):
    result_window_mean = L.check("window_mean", box_window_mean.value)
    result_window_mean
    return (result_window_mean,)


@app.cell(hide_code=True)
def hints_window_mean():
    L.hints(
        "window_mean",
        [
            "`ratings` is a list, `n` is the size of the window, and `window` holds a slice of the list. A negative number between square brackets counts from the end: `ratings[-1]` is the newest rating. Which slice starts `n` places from the end and runs to the end?",
            "Check by hand: the last 25 ratings of `C.STARS` hold three ratings of 1 star and 22 of 5 stars, together 113 stars, and 113 divided by 25 is 4.52. A hidden case adds three ratings of 1 star at the end, `C.STARS + [1, 1, 1]`: then the last 25 ratings hold four of 1 star, and `window_mean` should give `4.36`.",
            "`    window = ratings[___:]`",
        ],
        why="`ratings[-n:]` counts from the end of the list, however long the list is. The check first shows a courier with 500 ratings, so `ratings[500 - n:]` gives the same there; but `window_mean(C.STARS + [1, 1, 1], 25)` should give `4.36`, not `4.14`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_unlucky():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Unlucky by chance

        `unlucky(seed, n, threshold)` simulates 1000 made-up couriers who are all equally good, each with `n` ratings, and gives the share in percent whose mean is below `threshold`, rounded to 1 decimal. The first line imports `numpy` as `np`, and `P_ONE` is the chance of 1 star, `0.05`. `rng` is a random number generator with the seed `seed`, from `np.random.default_rng`. `one_star` should be a matrix of 1000 rows, one for each courier, and `n` columns, one for each rating, with `True` where a customer gives 1 star: where a random number from `rng` is below `P_ONE`. Then `stars` turns `True` into 1 star and `False` into 5 stars, since `True` counts as 1 and `False` as 0: 5 minus 4 times 1 is 1. `stars.mean(axis=1)` gives the mean of each row, so the mean of each courier, in `means`; the `return` line gives the share below `threshold` in percent. Replace the `...` with a matrix of 1000 rows and `n` columns, with `True` where a random number from `rng` is below `P_ONE`.

        The check calls `unlucky(2026, 25, 4.6)`, which should give `13.0`. Then `unlucky(2026, 25, 4.7)`, which should give `34.7`. Then more cases, with other windows and another seed among them.
        """),
        L.task("Make `one_star` a matrix of 1000 rows and `n` columns, with `True` where a random number from `rng` is below `P_ONE`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_unlucky():
    box_unlucky = L.code_box("unlucky", lines=12)
    box_unlucky
    return (box_unlucky,)


@app.cell(hide_code=True)
def check_unlucky(box_unlucky):
    result_unlucky = L.check("unlucky", box_unlucky.value)
    result_unlucky
    return (result_unlucky,)


@app.cell(hide_code=True)
def hints_unlucky():
    L.hints(
        "unlucky",
        [
            "`rng.random(size=(rows, columns))` gives a matrix of random numbers from 0 up to 1, and `<` with `P_ONE` turns each number into `True` or `False`. `one_star` holds that matrix, `rng` is the generator, `n` is the number of ratings, and each courier is one row. Which numbers go in `size`, and in which order?",
            "Check by hand for one rating: a random number from 0 to 1 is below 0.05 in 5 of 100 cases, so about 5 percent of the ratings become 1 star. A courier needs three ratings of 1 star among 25 to fall below 4.6: 22 times 5 plus 3 is 113, and 113 divided by 25 is 4.52. A hidden case has 50 ratings per courier: then `unlucky(2026, 50, 4.6)` should give `4.5`.",
            "`    one_star = rng.random(size=(___, ___)) < ___`",
        ],
        why="`rng.random(size=(1000, n)) < P_ONE` gives each of 1000 couriers `n` ratings, each 1 star with a chance of 5 percent. The check first shows 25 ratings per courier, so `size=(1000, 25)` gives the same there; but `unlucky(2026, 50, 4.6)` should give `4.5`, not `13.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up delivery platform in the Netherlands wants to block couriers automatically when the average of their last 25 ratings drops below 4.6. The software would send the courier a message and close the account that same night, without a person looking at it.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What fits the lesson and the rules best?",
        options={
            "keep": "Go ahead: a rule in software treats every courier the same, so it is fair",
            "right": "Let a person take each decision to close an account, give the courier the reasons, and use more than 25 ratings",
            "secret": "Keep the rule secret, so that couriers cannot work around it",
            "lower": "Lower the threshold to 4.0 and keep closing accounts automatically at night, since with that threshold a good courier can never fall below it by chance, so no person needs to look",
        },
        correct="right",
        why={
            "right": "Right: under the Platform Work Directive, a person takes decisions to close an account, and the courier gets the reasons and can ask for a review; a longer window lets chance decide less. What else should the couriers be told about the rule?",
            "keep": "Treating everyone the same is not enough: with 25 ratings, about 1 in 8 good couriers falls below 4.6 by chance. Who should look before an account closes?",
            "secret": "The Platform Work Directive asks for the opposite: platforms have to tell workers how their automated systems work. What should the couriers be told?",
            "lower": "A good courier can still fall below 4.0 by chance, if rarely, and the directive asks for a person to take decisions to close an account, whatever the threshold. Who takes the decision?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Does AI make work faster? Productivity studies](/course/open/soc-productivity-studies?lang=en), you compared groups with and without AI; here, software did the managing itself, and you used the random numbers of [Random numbers and seeds](/course/open/np-random?lang=en) to test its rule. By your `flagged`, 2 of 12 equally good couriers lose their account at 4.6, and 4 at 4.7. By your `window_mean`, a courier with a mean of 4.8 over 500 ratings has 4.52 over the last 25. By your `unlucky`, 13 percent of good couriers fall below 4.6 by chance with 25 ratings, and none with 500. The Platform Work Directive asks for a person to take decisions to close an account, for reasons, and for a review on request. Next on the route of this domain comes *So-so automation and the Turing trap*: what AI adds to the economy as a whole, and who gains.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_flagged, result_unlucky, result_window_mean):
    L.wrap_up(result_flagged, result_window_mean, result_unlucky, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
