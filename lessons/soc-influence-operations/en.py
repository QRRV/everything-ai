# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-influence-operations. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-influence-operations", "en")
    C = L.checks   # span, accounts and coordinated, the made-up posts of an election day, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_deepfakes():
    quick_deepfakes = L.choice(
        "quick-deepfakes",
        question="A politician is caught on a real recording and says it is a deepfake. Some voters believe the denial. What did Bobby Chesney and Danielle Citron call the gain the politician makes here?",
        options={
            "label": "A missing label",
            "right": "The liar's dividend: since fakes exist, a real recording can be called fake",
            "prior": "The share of fakes",
            "fine": "A fine of the AI Act, since a politician who calls a real recording fake breaks Article 50, and the fine goes to the voters who were misled",
        },
        correct="right",
        why={
            "right": "Right: once people know that fakes exist, a denial costs little and can still convince. What would a liar gain if a recording could also be drowned out by many voices?",
            "label": "A label marks a deepfake; here the recording is real, and the politician calls it fake. What is the gain of that denial called? See [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en).",
            "prior": "The share of fakes is the prior of Bayes' rule for a recording; the more fakes go around, the bigger the gain of a denial. What is that gain called? See [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en).",
            "fine": "Article 50 asks the makers of deepfakes for a label; it says nothing about denials. What did Chesney and Citron call the gain of a denial? See [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en).",
        },
    )
    quick_deepfakes
    return (quick_deepfakes,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="`df` is a table of days, with the columns `sky` and `temp`. What does `df.groupby(\"sky\")[\"temp\"].max()` give?",
        options={
            "one": "One number: the highest temperature of all days",
            "rows": "The rows of the warmest day",
            "right": "For each kind of sky, the highest temperature",
            "count": "For each kind of sky, the number of days, since `max` counts the values of each group and keeps the largest of those counts",
        },
        correct="right",
        why={
            "right": "Right: `groupby` splits the days by their sky, `[\"temp\"]` takes their temperatures, and `.max()` gives one number per group. What would one number per group tell you about posts, grouped by their text?",
            "one": "Without `groupby`, `df[\"temp\"].max()` gives one number; `groupby(\"sky\")` first splits the days into groups. How many numbers do you get then? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "rows": "`.max()` after a column gives a number, not rows, and after `groupby` it gives one per group. Which number, for which groups? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "count": "Counting the values of each group is `.count()`; `.max()` takes the largest value of each group. What does it give per kind of sky? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en), the first round of an election in Romania was annulled after reports of a campaign of thousands of social media accounts. A few people with many accounts can make a view look popular, and people take what many others seem to think as a sign of what is true. In this lesson, you see how campaigns fake such support, how the people behind a campaign in South Korea were found, and whether messages made for each small group persuade more. Then you use [One number per group: groupby](/course/open/data-groupby?lang=en) on made-up posts of an election day, to find the texts that many accounts posted at the same moment.

    **An everyday example.** A new restaurant has two hundred glowing reviews within one week, many with the same phrases and all written on the same two evenings. Two hundred happy guests could write that, but the timing and the shared words make you wonder who wrote them.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_bots = L.guess(
        "bots",
        question="Researchers studied 702 accounts that the intelligence service of South Korea used in a secret campaign during the election of 2012. How many of them would a common test have flagged as highly automated, as bots? Answer before you read on.",
        options={
            "n600": "About 600: a campaign like this runs on bots",
            "n350": "About 350, half of them",
            "right": "About 94",
            "n10": "About 10",
        },
        reveal="**About 94.** Franziska Keller and others write: \"Of the 702 NIS accounts in our dataset, only 94 would thus be flagged as highly automated.\" Most of the accounts were run by people, employees who posted as ordinary citizens. A test that looks for bots one account at a time misses most of such a campaign.",
    )
    guess_bots
    return (guess_bots,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Many voices from a few hands.** An **influence operation** is a coordinated effort, often by a state, to sway public opinion with hidden or misleading means, such as fake accounts, bots and planted stories. What makes it work is that people judge a view by how many others seem to hold it. A campaign that looks like a hundred citizens persuades more than one that looks like one office.

        **Fake grassroots.** **Astroturfing** fakes a grassroots movement: it makes it look as if many ordinary people support something, while one organization is behind it. The word comes from AstroTurf, a brand of artificial grass. During the presidential election of 2012 in South Korea, the National Intelligence Service (NIS) ran such a campaign on Twitter, with accounts that posed as ordinary citizens. Franziska Keller, David Schoch, Sebastian Stier and JungHwan Yang studied it in 2020. They did not look at each account on its own, but at the "traces left by coordination among astroturfing agents, instead of the individual account characteristics". One trace was "two accounts posting the same tweet within a short time window": in their study, the same tweet by two accounts "within one minute". And "networks of human actors actually display more coordinated patterns than bots".

        **Bots.** A bot is an account that a program runs. In 2017, Onur Varol and others estimated "that between 9% and 15% of active Twitter accounts are bots". Many bots are harmless, such as accounts that post the weather. But a bot test that checks one account at a time misses what Keller and others found: most accounts of the NIS were run by people, who coordinated.

        **Coordinated inauthentic behavior.** Meta, the company behind Facebook and Instagram, removes networks of fake accounts under the name **coordinated inauthentic behavior**: "groups of accounts and Pages working together to mislead people about who they are and what they’re doing". In its threat report of February 2025, Meta describes it as "coordinated efforts to manipulate public debate for a strategic goal, in which fake accounts are central to the operation". Meta judges the behavior: "we focus on behavior, not content". In the last quarter of 2024, Meta took down three such networks, in Benin, Ghana and China; for the one in Ghana, "We removed 42 accounts on Facebook, one Page, and 33 accounts on Instagram".

        **Cheaper with AI.** Generative AI makes the many voices cheaper. In June 2025, OpenAI described an operation, likely from China, that used its models and "generated hundreds of short comments in both languages to simulate widespread engagement", in English and Chinese. "This behavior appeared designed to create a false impression of organic engagement." A model can also write each post in other words, so that no two posts are the same.

        **Microtargeting.** **Microtargeting** shows small groups of people political messages made for them, selected with data about their traits and behavior. In 2018, Facebook wrote that "the Facebook information of up to 87 million people" "may have been improperly shared with Cambridge Analytica", a firm that worked on political campaigns. Does it persuade more? In a study by Ben Tappin and others "with over 23,000 participants", an ad matched to one trait of the audience, such as party, "can be 70 percent more effective in swaying policy support", as MIT News reported it, than the one ad that works best for everyone; matching more traits "did not add any further benefit". Kobi Hackenburg and Helen Margetts let a large language model write messages in 2024: the messages were "broadly persuasive", but "in aggregate, the persuasive impact of microtargeted messages was not statistically different" from messages written for everyone. In the European Union, Regulation (EU) 2024/900 on political advertising applies from 10 October 2025: special categories of personal data, such as data revealing political opinions, "cannot be used for profiling", and other personal data only when people "have given explicit and separate consent for its use for political advertising".

        **Spotting coordination.** People who agree often post the same thing, but rarely the same words in the same minute. So a simple test looks, for each text, at two numbers: its **span**, the minutes from its first post to its last, and how many different accounts posted it. A text that many accounts post within a few minutes looks coordinated. The course uses a window of 5 minutes and at least 3 accounts.

        **What it means.** Many accounts alone prove nothing: a text about the polls can come from six people over a whole day. A short span alone proves nothing either: two people can write the same words in the same minute. Only the two together are a sign, and even then a reason to look closer, not proof. And the people behind an operation adapt: they spread their posts over time, or let a model vary the words.

        **From research to code.** The course turns this into three functions. `span` gives, for each text in a table of posts, the minutes from its first post to its last. `accounts` gives, for each text, the number of different accounts that posted it. And `coordinated` gives the texts with a span of at most a window and at least a least number of accounts.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** One made-up election day, from 8 in the morning to 8 in the evening, with a row for each text and a dot for each post. Ordinary people post a text now and then over the day. Two texts come from 6 and 5 accounts within a single minute: the frames mark them. Two people also post the weather text in the same minute; two accounts can be chance, so no frame.

        **The data in code.** `C.POSTS` is a table of 29 made-up posts with the columns `account`, `text` and `minute`: who posted, what, and how many minutes after 8 in the morning. The 16 accounts are named `a01` to `a16`, in the order of their first post. `C.EVENING` holds 6 more posts of the evening, in the order they came in. `C.SPANS` and `C.COUNTS` are dicts with the span and the number of accounts of each text of `C.POSTS`, and `C.WINDOW` and `C.LEAST` are `5` and `3`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **influence operation** | IN-floo-ens op-uh-RAY-shun | a coordinated effort, often by a state, to sway public opinion with hidden or misleading means | |
        | **astroturfing** | AS-troh-turf-ing | faking a grassroots movement: many seeming citizens, one organization behind them | |
        | **coordinated inauthentic behavior** | koh-OR-di-nay-tid in-aw-THEN-tik bi-HAYV-yer | Meta's name for networks of accounts that work together to mislead people about who they are | `coordinated(spans, counts, window, least)` |
        | **span** | SPAN | the minutes from the first post of a text to the last | `span(posts)` |
        | **nunique** | EN-yoo-neek | per group, how many different values a column has | `.nunique()` |
        """),
        L.watch_out("The posts in `C.POSTS` and `C.EVENING` are made up by the course, and so are the window of 5 minutes and the 3 accounts; the window of one minute is the one of Keller and others."),
        L.watch_out("The same words at the same time can be chance, or a real movement whose members copy a slogan. A flag is a reason to look closer, not proof."),
        L.watch_out("A network that lets a model write each post in other words slips past a test on the same text. Researchers then look at other traces, such as shared links or accounts made on the same day."),
        L.watch_out("The studies on microtargeting measured the effect of single messages in experiments; in a real campaign, with many messages and rivals, the effect can differ."),
        L.watch_out("The EU rules are described as they stood on 4 December 2026; this lesson does not give legal advice."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a wave of posts that all say the same, such as praise of a candidate just before a vote:

        1. Count who posts, not only what: how many different accounts post the same words?
        2. Look at when: posts within a minute or two of each other are a sign of coordination.
        3. Look at the accounts: made on the same day, posting about one topic only, at the same hours.
        4. Remember that a popular view spreads fast too: a flag is a reason to look closer, not proof.
        5. Before you share the posts or take them as public opinion, ask who gains if the view looks popular.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the first six rows of `C.POSTS`, then the number of posts and the number of different accounts, then the minute of the first post of each text, and then `C.WINDOW` and `C.LEAST`. `.nunique()` counts the different values of a column, each value once. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.POSTS.head(6))
    print(len(C.POSTS), C.POSTS["account"].nunique())
    print(C.POSTS.groupby("text")["minute"].min())
    print(C.WINDOW, C.LEAST)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The first rows show three posts of `"Polls are open"` by `a01`, `a03` and `a05`, at minutes `5`, `62` and `140`. The table has `29` posts by `16` different accounts. `C.POSTS.groupby("text")["minute"].min()` gives the first minute of each text, from `5` for `"Polls are open"` to `420` for `"Everyone I know votes Blue"`; `.max()` would give the last. In Exercise 1, `span` turns the first and the last minute into a span; in Exercise 2, `accounts` counts the different accounts of each text; in Exercise 3, `coordinated` finds the texts with a short span and many accounts.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_span():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. From the first post to the last

        `span(posts)` gives, for each text, the minutes from its first post to its last. `posts` is a table like `C.POSTS`. The line `times = posts.groupby("text")["minute"]` splits the minutes into groups, one per text. Replace the `...` after `return` with the last minute of each text minus the first one: one number per group.

        The check calls `span(C.POSTS)`, which should give, per text, `{"Bridge closed for repairs": 130, "Debate starts at eight": 670, "Everyone I know votes Blue": 1, "Nice weather today": 0, "Polls are open": 650, "Rain all afternoon": 390, "The mayor lied again": 1}`. Then `span(C.POSTS.head(12))`, which should give `{"Bridge closed for repairs": 2, "Debate starts at eight": 170, "Nice weather today": 0, "Polls are open": 228, "Rain all afternoon": 0, "The mayor lied again": 0}`. Then more cases, with the posts of the evening, in the order they came in, among them.
        """),
        L.task("Make `span` give the last minute of each text minus the first one."),
    ])
    return


@app.cell(hide_code=True)
def exercise_span():
    box_span = L.code_box("span", lines=4)
    box_span
    return (box_span,)


@app.cell(hide_code=True)
def check_span(box_span):
    result_span = L.check("span", box_span.value)
    result_span
    return (result_span,)


@app.cell(hide_code=True)
def hints_span():
    L.hints(
        "span",
        [
            "`times` holds the minutes of each text, in groups. `times.max()` gives the last minute of each text, and `times.min()` the first. How does the line after `return` read?",
            "Check by hand: in `C.POSTS`, `\"Bridge closed for repairs\"` comes at minutes 250, 252 and 380, so its span is 130. A hidden case is `span(C.EVENING)`, where the posts of `\"Count starts now\"` came in out of order: its span should be `12`.",
            "`    return times.___() - times.___()`",
        ],
        why="`times.max() - times.min()` takes the smallest minute of each text off the largest, whatever the order of the rows. The check first shows cases where the posts come in the order of the minute, so `times.last() - times.first()` gives the same there; but `span(C.EVENING)` should give `12` for `\"Count starts now\"`, not `-12`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_accounts():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many accounts

        `accounts(posts)` gives, for each text, the number of different accounts that posted it. The line `by_text = posts.groupby("text")["account"]` splits the accounts into groups, one per text. Replace the `...` after `return` with the number of different accounts in each group, each account counted once.

        The check calls `accounts(C.POSTS)`, which should give, per text, `{"Bridge closed for repairs": 3, "Debate starts at eight": 4, "Everyone I know votes Blue": 5, "Nice weather today": 2, "Polls are open": 6, "Rain all afternoon": 3, "The mayor lied again": 6}`. Then `accounts(C.POSTS.head(12))`, which should give `{"Bridge closed for repairs": 2, "Debate starts at eight": 2, "Nice weather today": 2, "Polls are open": 4, "Rain all afternoon": 1, "The mayor lied again": 1}`. Then more cases, with an account that posts the same text more than once among them.
        """),
        L.task("Make `accounts` count the different accounts of each text."),
    ])
    return


@app.cell(hide_code=True)
def exercise_accounts():
    box_accounts = L.code_box("accounts", lines=4)
    box_accounts
    return (box_accounts,)


@app.cell(hide_code=True)
def check_accounts(box_accounts):
    result_accounts = L.check("accounts", box_accounts.value)
    result_accounts
    return (result_accounts,)


@app.cell(hide_code=True)
def hints_accounts():
    L.hints(
        "accounts",
        [
            "`by_text` holds the accounts of each text, in groups. In the worked example, `.nunique()` counted the different accounts of the whole table. How do you count them in each group of `by_text`?",
            "Check by hand: in `C.POSTS`, `\"Debate starts at eight\"` comes from 4 accounts. A hidden case is `accounts(C.EVENING)`, where one account posts `\"Polls close soon\"` three times: the text comes from `2` accounts, not 4.",
            "`    return by_text.___()`",
        ],
        why="`by_text.nunique()` counts each account once per text. The check first shows cases where no account posts a text twice, so `by_text.count()` gives the same there; but `accounts(C.EVENING)` should give `2` for `\"Polls close soon\"`, not `4`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_coordinated():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Short and many

        `coordinated(spans, counts, window, least)` gives the list of texts that look coordinated: a span of at most `window` minutes, and at least `least` different accounts. `spans` and `counts` are dicts like `C.SPANS` and `C.COUNTS`, with the span and the number of accounts of each text. The list `found` starts empty; the loop goes through each `text` of `spans`, and `found.append(text)` adds a text to `found`. In Python, `<=` asks whether the left side is at most the right side, `>=` whether it is at least, and `and` holds when the conditions on both sides hold. Replace the `...` after `if` with the condition.

        The check calls `coordinated(C.SPANS, C.COUNTS, 5, 3)`, which should give `["Everyone I know votes Blue", "The mayor lied again"]`. Then `coordinated(C.SPANS, C.COUNTS, 5, 2)`, which should give `["Everyone I know votes Blue", "Nice weather today", "The mayor lied again"]`. Then more cases, with other windows among them.
        """),
        L.task("Make the `if` hold for a span of at most `window` and at least `least` accounts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_coordinated():
    box_coordinated = L.code_box("coordinated", lines=7)
    box_coordinated
    return (box_coordinated,)


@app.cell(hide_code=True)
def check_coordinated(box_coordinated):
    result_coordinated = L.check("coordinated", box_coordinated.value)
    result_coordinated
    return (result_coordinated,)


@app.cell(hide_code=True)
def hints_coordinated():
    L.hints(
        "coordinated",
        [
            "The span of a text is `spans[text]`, and its number of accounts `counts[text]`. The text counts when the span is at most `window` and the number is at least `least`; `and` asks for both. How does the `if` read?",
            "Check by hand for `C.SPANS` and `C.COUNTS`: `\"Nice weather today\"` has a span of 0 and 2 accounts, so it counts with a least number of 2, not of 3. A hidden case is `coordinated(C.SPANS, C.COUNTS, 1, 3)`, where two spans are exactly 1 minute: it should give both texts.",
            "`        if spans[text] ___ window ___ counts[text] >= least:`",
        ],
        why="`spans[text] <= window and counts[text] >= least` keeps a span of exactly `window` minutes. The check first shows cases where no span is exactly the window, so `spans[text] < window and counts[text] >= least` gives the same there; but `coordinated(C.SPANS, C.COUNTS, 1, 3)` should give `[\"Everyone I know votes Blue\", \"The mayor lied again\"]`, not `[]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In the weeks before a vote, three hundred accounts post the same praise of a candidate, each time within a few minutes of each other. The accounts were all made in the same week, call themselves ordinary voters, and are run by twenty employees of a firm that the campaign pays.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "bots": "Bots, since only programs can post that fast",
            "right": "Astroturfing: a paid campaign that poses as many ordinary voters, which Meta would remove as coordinated inauthentic behavior",
            "micro": "Microtargeting, since the praise is aimed at voters",
            "free": "Ordinary campaigning, since a candidate may pay for support, and posts that praise a candidate are political speech that platforms leave alone however they are made and whoever is behind them",
        },
        correct="right",
        why={
            "right": "Right: one firm poses as three hundred citizens, and the same words in the same minutes give the network away. Which two numbers of your functions would flag the praise?",
            "bots": "Twenty people can post fast with three hundred accounts; Keller and others found that people coordinate more than bots. What is it called when a campaign poses as many citizens?",
            "micro": "Microtargeting sends each small group its own message, chosen with data about the people in it; here, many fake voices post the same praise. What is that called?",
            "free": "A campaign may pay for ads that say who paid; here, the accounts hide who is behind them, and Meta removes such networks. What did the lesson call faking a grassroots movement?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Deepfakes, elections and the liar's dividend](/course/open/soc-deepfakes?lang=en), fakes made a single recording doubtful; here, fake accounts make a single view look popular, as in the campaign of thousands of accounts in Romania. [One number per group: groupby](/course/open/data-groupby?lang=en) gave one number per group, and here the groups are the texts. By your `span`, three texts came out within a minute, and the other four were spread over 130 to 670 minutes. By your `accounts`, two texts come from 6 accounts each, but one of them is the polls text, posted over the whole day. And by your `coordinated`, a window of 5 minutes and at least 3 accounts flag two texts, posted by the same 6 accounts; with at least 2 accounts, the weather text of two people joins them. Next on the route of this domain comes *Prebunking, community notes and debunking with AI*: what helps people and platforms against such campaigns.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_accounts, result_coordinated, result_span):
    L.wrap_up(result_span, result_accounts, result_coordinated, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
