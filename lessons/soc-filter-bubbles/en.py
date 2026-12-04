# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-filter-bubbles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-filter-bubbles", "en")
    C = L.checks   # next_share, shown and effect, the made-up user, feeds and scores, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en) and [Random numbers and seeds](/course/open/np-random?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bridging():
    quick_bridging = L.choice(
        "quick-bridging",
        question="With the simplified rule of community notes, a note is shown when at least 60% of the raters of each side find it helpful. All Blue raters find a note helpful, and no Red rater does; Blue has twice as many raters as Red. Is the note shown?",
        options={
            "average": "Yes, as the average is 50%",
            "majority": "Yes, since two thirds of all raters find it helpful",
            "right": "No, since its share among Red, 0%, is below 60%",
            "late": "Only after about 15 hours, since a note waits for the ratings of both sides and appears once enough Red raters have rated it, whatever they rate",
        },
        correct="right",
        why={
            "right": "Right: the rule asks each side, so the bigger side cannot decide alone. And what decides which posts people meet in the first place?",
            "average": "The rule does not average the two sides: each side on its own must reach the level. What is the share among Red? See [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en).",
            "majority": "A majority of all raters would show it, but the bridging rule asks each side, and Red gives it 0%. Is that at least 60%? See [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en).",
            "late": "The rule looks at the shares of helpful ratings, not at a waiting time. Which share does the note get among Red? See [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en).",
        },
    )
    quick_bridging
    return (quick_bridging,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="`rng = np.random.default_rng(7)`, then `a = rng.random(size=3)` and then `b = rng.random(size=3)`. What holds for `a` and `b`?",
        options={
            "same": "They are the same, since both come from seed 7",
            "ints": "Three whole numbers each",
            "right": "They differ, since the RNG goes on; a new RNG with seed 7 would give `a` again",
            "runs": "Both change each time you run the cell, since random numbers are new on every run unless you call `default_rng` again right before each line",
        },
        correct="right",
        why={
            "right": "Right: an RNG keeps going, and a new one with the same seed starts over. How could you give each day of a made-up feed its own random posts that anyone can repeat?",
            "same": "Both come from one RNG, and an RNG keeps going: each time you ask it, you get the next numbers. What does that mean for `b`? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "ints": "`rng.random(size=3)` gives three floats from 0 up to, but not including, 1. And how do `a` and `b` compare? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "runs": "With the seed 7, every run of the cell gives the same `a` and the same `b`. How does `b` compare with `a`? See [Random numbers and seeds](/course/open/np-random?lang=en).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en), notes and warnings helped the people who meet false posts. But what decides which posts people meet at all? Most feeds rank posts with a recommender system, which shows more of what you clicked before. Many people fear that this shuts each of us in a bubble of our own side and drives the sides apart. In this lesson, you see what research found: a simulation shows how such a loop narrows a feed, and large experiments in 2020 changed the feeds of real users. With a random number generator, as in [Random numbers and seeds](/course/open/np-random?lang=en), you make a random feed for each day of the loop.

    **An everyday example.** A music app plays a song you like, so you play more songs like it, and the app plays more songs like those. After a few weeks, your playlist sounds the same, though you never asked for that.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_feed = L.guess(
        "feed",
        question="In 2020, researchers cut the posts from like-minded sources by one third in the Facebook feeds of more than 23,000 people, for three months. What happened to how polarized these people were? Answer before you read on.",
        options={
            "half": "It dropped by about half",
            "third": "It dropped by about a third",
            "right": "No measurable change",
            "up": "It rose, since people looked for their own side elsewhere and found more extreme sources there",
        },
        reveal="**No measurable change.** In one study, \"they reduced posts from like-minded sources by one-third for a sample of more than 23,000 people.\" The changes moved what people saw, but \"they had no substantive effect on political polarization\". In the words of Neil Malhotra, one of the researchers: \"Attitudes are very sticky.\"",
    )
    guess_feed
    return (guess_feed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Filter bubble.** A **filter bubble** is what you get when a feed mostly shows what fits what you already liked, so that you see fewer other views. Eli Pariser, an internet activist, wrote about it in the book *The Filter Bubble* (2011). The worry is that each person ends up in a bubble of their own, without noticing it.

        **The loop.** A recommender system ranks posts by what you, and people like you, clicked before. If you click more posts from your own side, the next feed shows more of them, and you click even more of them: a feedback loop, in which what a system shows changes the data it learns from. Allison Chaney, Brandon Stewart and Barbara Engelhardt pointed out that such systems learn from users who already saw their recommendations, and "this creates a pernicious feedback loop." A simulation is a computer model that you run step by step, to see what follows from its rules; nobody pretends anything. In their words: "Using simulations, we demonstrate how using data confounded in this way homogenizes user behavior without increasing utility." The users came to behave more alike, without getting more of what they wanted.

        **Polarization.** **Polarization** means that groups drift apart: their views move to the edges, or they come to dislike the other side more. The second kind is called affective polarization: how much warmer people feel about their own side than about the other side. Many people fear that filter bubbles drive polarization: when you only see your own side, the other side starts to look strange.

        **What people choose.** The ranking is not the only filter. In "a new study of 10 million Facebook users" by Eytan Bakshy and others (2015), the ranking of the feed "produced just a one percentage point change in the proportion of news in a feed that challenged users". The users' "own choices resulted in a four percentage point decrease in the proportion of challenging content": what people clicked narrowed their news more than the ranking did.

        **The experiments of 2020.** During the election of 2020 in the United States, researchers worked with Meta, the company behind Facebook and Instagram, and "the team conducted three experiments with consenting participants during the 2020 election period". First, they found "significant ideological segregation in the political news people see on Facebook and Instagram": the median Facebook user got 50.4% of their content from politically like-minded sources, against 14.7% from sources of the other side. Then they changed the feeds of volunteers for three months. A chronological feed, with the newest posts first, "significantly increased content from moderate friends and sources with ideologically mixed audiences". Removing reshares cut the political content in the feeds by nearly 20%, and the content from untrustworthy sources by 30.6%. A third experiment cut the posts from like-minded sources by one third. Yet "None of these substantial changes resulted in significant effects on outcomes such as political polarization". The changes "had no measurable effects on attitudinal measures such as affective polarization, ideological extremity".

        **What it means.** A feed that shows more of what you click can narrow what you see, and a simulation shows how fast a loop can do that. But in the experiments of 2020, three months of a different feed changed what people saw, not what they thought. Much of what people see comes from whom they follow and what they click themselves, and views grow over years. One of the researchers, Neil Malhotra, said the role of social media in polarization "is potentially overstated". That does not mean that feeds never matter: the experiments lasted three months, came during one election in one country, and changed one platform at a time.

        **From research to code.** The course turns this into three functions. `next_share` gives the share of posts from the own side in tomorrow's feed, from today's share and how often the user clicks each side. `shown` makes the random feed of one day with a random number generator and counts the posts from the own side. And `effect` gives the difference between the mean score of a group with a changed feed and that of a control group: the people who kept the usual feed.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Each row is the feed of a made-up user on one day, 20 posts: a filled square for a post from the own side, an empty one for a post from the other side. On day 0, half of the posts come from the own side. The user clicks 60% of the posts from the own side and 40% of the others, and each day the feed shows the share of the clicks of the day before: 69% on day 2, 92% on day 6 and 99% on day 12. The user never asked for this: a small preference, fed back each day, fills the feed.

        **The data in code.** `C.START` is `0.5`, the share of the own side on day 0, and `C.LIKE_A` and `C.LIKE_B` are `0.6` and `0.4`: the chances that the user clicks a post from the own side and one from the other side. `C.SHARES` holds the share of the own side on each of the 13 days from day 0 to day 12, as the course works it out. `C.POSTS` is `50`, the posts of one feed, and `C.COUNTS` holds the posts from the own side in a random feed of each day, made with the seed `C.SEED` plus the day; `C.SEED` is `2020`. `C.CONTROL` holds the made-up scores of 20 people who kept the usual feed: how much warmer they feel about their own side than about the other side, from 0 to 100. `C.CHRONO`, `C.NO_RESHARES` and `C.FEWER` hold the scores of 20 people in each of the three made-up experiments, and the dict `C.EXPERIMENTS` holds all three by name.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **filter bubble** | FIL-ter BUH-bul | the situation in which a feed mostly shows what fits what you already liked, so that you see fewer other views | `next_share(share, like_a, like_b)` |
        | **polarization** | poh-luh-ruh-ZAY-shun | groups drifting apart in their views, or coming to dislike each other more | `effect(treated, control)` |
        | **np.mean** | EN-PEE MEEN | the mean of the numbers in a list or an array | `print(np.mean([1, 2, 6]))` shows `3.0` |
        """),
        L.watch_out("The user, the clicks of 60% and 40%, the feeds, the seeds and the scores in `C.CONTROL`, `C.CHRONO`, `C.NO_RESHARES` and `C.FEWER` are made up by the course. The real experiments measured polarization with surveys, on scales of their own."),
        L.watch_out("The loop of `next_share` is a simplification: a real recommender system weighs many signals, and real people change what they click. A simulation shows what follows from its rules, not what real people do."),
        L.watch_out("The experiments of 2020 lasted about three months, during one election in the United States, and changed one platform at a time; they say little about years of feeds, or about other countries."),
        L.watch_out("Little effect on polarization is not the same as no effect at all: removing reshares cut the content from untrustworthy sources by 30.6%. A feed can change what people see, even when their views stay the same."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a claim that a feed drives polarization:

        1. Name the loop: what the system shows, what people click, and what the system learns from those clicks.
        2. Simulate the loop with made-up numbers, to see what its rules alone can do.
        3. Check what people choose themselves, such as whom they follow and what they click.
        4. Change the feed for a random group, keep the usual feed for a control group, and compare the two.
        5. Compare the effect with how much people differ anyway, and measure for long enough.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What do the made-up user and the made-up scores look like? The cell prints the share of the own side on each day of `C.SHARES`, rounded to two digits. Then it makes the random feed of day 0 with the seed `C.SEED`, shows the first 8 of its `C.POSTS` draws, and compares those 8 with `C.START`. Last, the first number of `C.COUNTS`, and the mean, the lowest and the highest score of `C.CONTROL`. Run the cell.
    """)
    return


@app.cell
def example_data():
    import numpy as np

    print([round(s, 2) for s in C.SHARES])
    _rng = np.random.default_rng(C.SEED)
    _draws = _rng.random(size=C.POSTS)
    print(_draws[:8].round(2))
    print(_draws[:8] < C.START)
    print(C.COUNTS[0], np.mean(C.CONTROL), min(C.CONTROL), max(C.CONTROL))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The share grows from `0.5` on day 0 to `0.99` on day 12: the loop of the picture. Of the first 8 draws, 2 are below `0.5`, so 2 of the first 8 posts of day 0 come from the own side; of all 50, `18` do. The 20 people of the control group have a mean score of `40.0`, from `3` to `65`: people differ a lot. In Exercise 1, `next_share` works out one day of the loop; in Exercise 2, `shown` counts the posts from the own side in a random feed; in Exercise 3, `effect` compares a group with a changed feed with the control group.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_next_share():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One day of the loop

        `next_share(share, like_a, like_b)` gives the share of posts from the own side in tomorrow's feed. `share` is today's share, `like_a` the chance that the user clicks a post from the own side, and `like_b` the chance for a post from the other side. In the start code, `a` is the part of all posts that were clicked and came from the own side, and `b` the part that was clicked and came from the other side. Tomorrow's feed shows the share of all clicks that went to the own side. Replace the `...` after `return` with that share.

        The check calls `next_share(0.5, 0.6, 0.4)`, which should give `0.6`. Then `next_share(0.6, 0.6, 0.4)`, which should give `0.6923`. Then more cases, with a share of `0.0` and of `1.0` among them.
        """),
        L.task("Make `next_share` give the share of all clicks that went to the own side."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next_share():
    box_next_share = L.code_box("next_share", lines=5)
    box_next_share
    return (box_next_share,)


@app.cell(hide_code=True)
def check_next_share(box_next_share):
    result_next_share = L.check("next_share", box_next_share.value)
    result_next_share
    return (result_next_share,)


@app.cell(hide_code=True)
def hints_next_share():
    L.hints(
        "next_share",
        [
            "Of all posts, a part `a` was clicked and came from the own side, and a part `b` was clicked and came from the other side. Tomorrow's share is the clicks of the own side, divided by all clicks. Which sum gives all clicks?",
            "Check by hand: with `share` at `0.5`, `a` is `0.5 * 0.6`, which is `0.3`, and `b` is `0.5 * 0.4`, which is `0.2`; all clicks together are `0.5`, and `0.3` divided by `0.5` is `0.6`. A hidden case is `next_share(0.25, 0.6, 0.4)`: it should give `0.3333`.",
            "`    return a / (___)`",
        ],
        why="`a / (a + b)` divides the clicks of the own side by all clicks, so it gives the share of the clicks that went to the own side; tomorrow's feed shows that share.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shown():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A random feed

        `shown(seed, share, n)` makes a random feed of `n` posts for one day, and counts the posts from the own side. The start code begins with `import numpy as np`. `rng = np.random.default_rng(seed)` makes a random number generator with the seed of the day, and `draws = rng.random(size=n)` gives `n` floats from 0 up to, but not including, 1: one for each post. A post comes from the own side when its draw is below `share`, so with `share` at `0.6`, about 60% of the posts do. A comparison on an array gives `True` or `False` for each number, and `.sum()` of such an array counts the `True` values, since `True` counts as 1. Replace the `...` after `return` with the number of posts from the own side.

        The check calls `shown(2020, 0.5, 50)`, which should give `18`. Then `shown(2021, 0.6, 50)`, which should give `31`. Then more cases, with a share of `0.0` and of `1.0` among them.
        """),
        L.task("Make `shown` count the posts whose draw is below `share`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shown():
    box_shown = L.code_box("shown", lines=8)
    box_shown
    return (box_shown,)


@app.cell(hide_code=True)
def check_shown(box_shown):
    result_shown = L.check("shown", box_shown.value)
    result_shown
    return (result_shown,)


@app.cell(hide_code=True)
def hints_shown():
    L.hints(
        "shown",
        [
            "`draws` holds one float for each post. Comparing `draws` with `share` gives `True` for each post whose draw is below `share`, and `.sum()` counts the `True` values. Which comparison is it, and where do the brackets go?",
            "Check by hand: in the worked example, 2 of the first 8 draws of the seed `2020` are below `0.5`. A hidden case is `shown(7, 1.0, 20)`, where every draw is below `1.0`: it should give `20`.",
            "`    return (draws ___ share).sum()`",
        ],
        why="`(draws < share).sum()` compares each draw with `share` and counts the posts whose draw is below it: the posts from the own side in that random feed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effect():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The effect of a changed feed

        `effect(treated, control)` gives the effect of a changed feed: the mean score of the group with the changed feed, `treated`, minus the mean score of the control group, `control`, which kept the usual feed. Both are lists of scores, like `C.CHRONO` and `C.CONTROL`. The start code begins with `import numpy as np`, and `np.mean` gives the mean of the numbers in a list or an array, as `.mean()` does for an array. A negative effect means less polarization than in the control group. Replace the `...` after `return` with the effect.

        The check calls `effect(C.CHRONO, C.CONTROL)`, which should give `-0.6`. Then `effect(C.FEWER, C.CONTROL)`, which should give `-0.2`. Then more cases, with groups of other sizes among them.
        """),
        L.task("Make `effect` give the mean score of `treated` minus the mean score of `control`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect():
    box_effect = L.code_box("effect", lines=6)
    box_effect
    return (box_effect,)


@app.cell(hide_code=True)
def check_effect(box_effect):
    result_effect = L.check("effect", box_effect.value)
    result_effect
    return (result_effect,)


@app.cell(hide_code=True)
def hints_effect():
    L.hints(
        "effect",
        [
            "`np.mean` gives the mean of a list, whatever its length. Take the mean of `treated` and the mean of `control`. Which one comes after the minus sign, so that a lower score than in the control group gives a negative effect?",
            "Check by hand: the mean of `C.CHRONO` is `39.4` and the mean of `C.CONTROL` is `40.0`, so the effect is `39.4 - 40.0`, which is `-0.6`. A hidden case is `effect([50, 60], [40])`, with two people against one: it should give `15.0`.",
            "`    return np.mean(___) - np.mean(___)`",
        ],
        why="`np.mean(treated) - np.mean(control)` takes the mean score of each group, whatever its size, and subtracts the mean of the control group. The check first shows cases where each group has 20 people, so `sum(treated) / 20 - sum(control) / 20` gives the same there; but `effect([50, 60], [40])` should give `15.0`, not `3.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A video app shows a new user one video about a diet. The user watches it to the end, and the app shows more videos like it. After a month, nearly every video in the feed is about dieting, though the user never searched for it.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "polar": "Polarization, since the user now dislikes people with other views",
            "right": "A filter bubble: a feed that shows more of what was clicked narrows what someone sees",
            "bots": "An influence operation, since fake accounts posted the videos",
            "debunk": "Debunking, since the app answers a false claim about diets after the user met it, with a note under each video that raters of both sides found helpful",
        },
        correct="right",
        why={
            "right": "Right: each video watched made the feed show more of the same, until other topics were nearly gone, as in the loop of `next_share`. What could the app change to keep other topics in the feed?",
            "polar": "Polarization is about groups that drift apart in their views; here, the feed of one user narrows to one topic. What did the lesson call that?",
            "bots": "Nothing here says that fake accounts are behind the videos; the app picks them from what the user watched. What did the lesson call a feed that narrows like that?",
            "debunk": "Nobody answers a claim here: the app only shows more of what was watched. What is a feed called that narrows to what someone clicked?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Prebunking, community notes and debunking with AI](/course/open/soc-countermeasures?lang=en), notes helped once a false post reached people; here, you looked at what decides which posts people see at all. In [Random numbers and seeds](/course/open/np-random?lang=en), a seed made random numbers repeatable; here, a seed for each day made a random feed that anyone can repeat. By your `next_share`, a user who clicks 60% of the posts from the own side and 40% of the others gets a feed with more than 90% from the own side from day 6 on. By your `shown`, one random day differs from the average, with 18 posts from the own side on day 0 where the average is 25. And by your `effect`, the three made-up experiments moved the mean score by less than one point, as the real experiments of 2020 found little effect on polarization. Next on the route of this domain comes *Who holds the power? Compute, data, talent and data power*: why so few companies build the largest models.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_effect, result_next_share, result_shown):
    L.wrap_up(result_next_share, result_shown, result_effect, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
