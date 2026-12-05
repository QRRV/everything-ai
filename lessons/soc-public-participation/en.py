# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-public-participation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-public-participation", "en")
    C = L.checks   # share, common and preferred, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="In a survey in 47 countries, 66% of people said they use AI on purpose on a regular basis, and 46% said they are willing to trust AI systems. What do the two numbers say together?",
        options={
            "same": "Everyone who uses AI trusts it",
            "right": "Many people use AI without being willing to trust it",
            "few": "Few people use AI",
            "large": "Trust is higher than use, as people who trust AI often wait before they use it, until a tool has proved itself in daily life",
        },
        correct="right",
        why={
            "right": "Right: use and trust run apart, so a survey has to ask about both. Would people who do not trust a tool want a say in how it is used?",
            "same": "Then trust would be at least as high as use, 66% or more. Which of the two numbers is higher? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
            "few": "Two thirds of the people use AI on a regular basis: that is most of them. What does the lower number measure? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
            "large": "46% is less than 66%: trust is lower than use. What does it mean when people use a tool more than they trust it? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def quick_check_label():
    quick_label = L.choice(
        "quick-label",
        question="`label(expected, measured, margin)` gives `\"over\"` when the expectation lies more than `margin` above the test, `\"under\"` when it lies more than `margin` below it, and `\"fair\"` otherwise. What does `label(84, 80, 10)` give?",
        options={
            "over": "`\"over\"`: 84 lies above 80",
            "right": "`\"fair\"`: 84 lies within 10 of 80",
            "under": "`\"under\"`",
            "error": "An error, as `label` only works when the expectation and the test lie exactly the margin apart, and 84 and 80 lie 4 apart",
        },
        correct="right",
        why={
            "right": "Right: 84 lies 4 above 80, less than the margin of 10. What would `label(95, 80, 10)` give?",
            "over": "84 lies above 80, but not more than 10 above it. How far above the test does `\"over\"` start? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
            "under": "`\"under\"` needs an expectation more than 10 below the test, under 70. Where does 84 lie? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
            "error": "`label` compares with `<` and `>`, so it works for any two numbers. Which of its three answers fits 84 against 80? See [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en).",
        },
    )
    quick_label
    return (quick_label,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en), you saw that people use AI more than they trust it, and that the aim is trust that fits what a tool does. This lesson asks how citizens can help decide about AI themselves: in a citizens' assembly drawn by lot, in an online conversation with Polis, and with an AI that drafts what a group agrees on, the Habermas machine. You work it out yourself: the share of agree on a statement, the statements that every opinion group supports, and how often people rated the statement of the machine higher than the one of a human mediator.

    **An everyday example.** Five friends pick a place to eat. Three want a steakhouse, and two eat no meat. A vote gives the steakhouse; a search for a place where all five find something gives, say, a restaurant with pizza and salads. Which of the two would you call a decision of the group?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_statements = L.guess(
        "polis",
        question="In an online conversation with Polis about rules for a chatbot, about 1,000 Americans wrote statements and voted on the statements of the others. How many statements did they write? Answer before you read on.",
        options={
            "few": "About 50, one for every 20 people",
            "hundred": "About 300",
            "right": "More than a thousand",
            "none": "None, as Polis gives every participant a fixed list of statements that the organizers wrote, and the participants only vote on that list",
        },
        reveal="**1,127.** Anthropic and the Collective Intelligence Project write: \"participants contributed 1,127 statements to the Polis, and cast 38,252 votes (an average of 34 votes per person)\". After moderation, 275 statements remained, far more than the 58 principles the company had written itself. Below, you see how Polis finds the statements that people from different groups agree on, and what a citizens' assembly and the Habermas machine do.",
    )
    guess_statements
    return (guess_statements,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who gets a say.** Decisions about AI touch everyone, yet few people feel heard. According to news of the University of Edinburgh of June 2026, "60 per cent of UK adults do not feel they have meaningful input on government decisions about AI". This lesson looks at three ways to give people a say: a citizens' assembly, an online conversation with Polis, and an AI that helps a group find common ground.

        **A citizens' assembly.** A **citizens' assembly** is a group of residents who study a policy question, deliberate together and give recommendations. Its members are "selected through a process of random sampling designed to reflect the demographic makeup of the wider population": a lot, not a list of volunteers. In November 2025, the EPFL AI Center, with the University of Geneva and Demoscan, organized one about AI in French-speaking Switzerland, with "the reflections of 40 randomly selected citizens of Romandie representing the diversity of the population". The members met for four days, spread across two weekends, and started from "a survey of 734 residents of French-speaking Switzerland". They approved 20 proposals by vote, "centered on privacy protection, transparency, and meaningful human control", such as "Create a new federal office for AI and new technologies to define and implement a political strategy" and "Allow the author to refuse the use and modification of their work by AI." In Edinburgh, a day-long stakeholder assembly of 99 participants recommended a standing citizens' assembly on AI and society: "The report argues this should be a permanent, properly resourced mechanism".

        **Polis.** **Polis** is software for online conversations, made by The Computational Democracy Project, a nonprofit: "Polis is open source software released under the AGPL3 license". Participants write short statements of less than 140 characters, and the others vote on each statement "by clicking agree, disagree or pass." From the votes, "a behind-the-scenes algorithm sorts participants into diverse clusters of like-minded responders.": the opinion groups. Polis then looks for "points of common ground", statements that every group supports, and not only the largest group. "Polis has been used with populations ranging from 40 to 40,000 people." In Taiwan, the vTaiwan process used it in August 2015, "on how to regulate the ride sharing service Uber.", and "today vTaiwan contains the longest running, national-scale implementation of Polis."; staff of the agencies that can change the policy take part in it. In 2023, Anthropic and the Collective Intelligence Project let about 1,000 Americans write rules for a chatbot with Polis. Polis found two opinion groups, and the rules of the public and the company's own showed "roughly 50% overlap in concepts and values".

        **The Habermas machine.** Researchers of Google DeepMind published an AI mediator in Science on 18 October 2024. They start from a problem: "Collective deliberation can be slow, difficult to scale, and unequally attentive to different voices." Each member of a small group writes an opinion, and "the AI mediator iteratively generates and refines statements that express common ground among the group": it drafts a statement, the members critique it, and it revises the draft. In experiments with 5,734 participants, people "preferred AI-generated statements to those written by human mediators", "rating them as more informative, clear, and unbiased". The system is known as the **Habermas machine**, "Named after political theorist Jürgen Habermas". A later article of the researchers adds what it does well and less well: "the HM performed this task in seconds, in contrast to human mediators, who required several minutes", and "The AI-mediated deliberation also left groups less divided on the issue than they were prior to deliberation". Yet "after processing the critiques, the HM tended to over-weight minority viewpoints", and one large sample "was not specifically designed to be representative of the UK population." The findings did hold in a virtual citizens' assembly with a sample that reflected the population of the United Kingdom.

        **What it means.** Each way has its own questions. Who takes part: people drawn by lot, whoever finds a website, or a panel of a research platform? Who sets the question, and who decides what happens with the answer? A majority shows what most people want; common ground shows what people from different groups can live with, and a statement that only the largest group supports can hide a group that rejects it. An AI that drafts the common statement saves time, but it can smooth over a real disagreement, or weigh a view too much or too little. In each case, the people should be able to see, change and vote on what is said in their name.

        **From data to code.** `share(votes)` gives the share of `"agree"` among the votes on a statement that are not `"pass"`. `common(shares, bar)` gives the statements that every opinion group agrees with, at least as much as `bar`. `preferred(pairs)` gives the share of the people who rated the statement of the machine higher than the one of a human mediator.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the citizens' assembly of Romandie: 40 citizens drawn by lot, 4 days over 2 weekends, and 20 proposals approved by vote. In the middle, the steps of Polis, with the numbers of the public rules for a chatbot. At the bottom, the steps of the Habermas machine, with the number of people in its experiments.

        **The data in code.** `C.STATEMENT_VOTES` holds four made-up statements, `"S1"` to `"S4"`, each with a list of eight votes: `"agree"`, `"disagree"` or `"pass"`. `C.SHARES` holds six made-up statements, `"S1"` to `"S6"`, each with a dict of the share of agree in three made-up opinion groups, `"A"`, `"B"` and `"C"`, and `C.BAR` holds the bar, `0.7`. `C.RATINGS` holds three made-up groups of six people, `"1"` to `"3"`, each as a list of pairs: the rating of the statement of the machine and the rating of the statement of a human mediator, from 1 to 7. `C.share`, `C.common` and `C.preferred` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **citizens' assembly** | SIT-i-zenz uh-SEM-blee | a group of residents drawn by lot who study a policy question, deliberate together and give recommendations | `C.ASSEMBLY` |
        | **Polis** | POH-lis | open source software in which people write short statements and vote agree, disagree or pass, and which finds opinion groups and the common ground between them | `C.share`, `C.common` |
        | **Habermas machine** | HAH-ber-mahs muh-SHEEN | an AI mediator of Google DeepMind that drafts a statement of common ground for a small group, and revises it after the critiques of the group | `C.preferred` |
        """),
        L.watch_out("A citizens' assembly is drawn by lot to reflect the population; an open website reaches the people who come to it."),
        L.watch_out("A majority is not common ground: a statement that most people support can still hide a group that rejects it."),
        L.watch_out("A pass says neither yes nor no: count it as a vote against, and a statement looks weaker than it is."),
        L.watch_out("In the experiments, the Habermas machine at times gave minority views too much weight: people still check a statement of common ground."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To set up or judge a way for citizens to decide together about AI:

        1. Ask who takes part: people drawn by lot to reflect the population, or whoever comes.
        2. Ask who sets the question, and what happens with the answer.
        3. Count the votes on each statement without the passes, and look at each opinion group, not only at the total.
        4. Look for common ground: statements that every group supports, at least up to a bar.
        5. When an AI drafts a statement, let the people check, change and vote on it, and keep the views of minorities visible.
        6. Say in public what the AI did, and what the people decided.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is the share of agree on statement S1? Which of the six statements are common ground at a bar of 0.7? And what share of group 1 rated the statement of the machine higher? The cell shows `C.share(C.STATEMENT_VOTES["S1"])`, `C.common(C.SHARES, 0.7)` and `C.preferred(C.RATINGS["1"])`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.share(C.STATEMENT_VOTES["S1"]))
    print(C.common(C.SHARES, 0.7))
    print(C.preferred(C.RATINGS["1"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.8`: S1 has four votes that agree, one that disagrees and three passes, so 4 of 5. `['S1', 'S3']`: only S1 and S3 reach 0.7 in all three groups. `0.67`: in group 1, 4 of 6 people rated the statement of the machine higher. In Exercise 1, you write `share`; in Exercise 2, `common`; and in Exercise 3, `preferred`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Agree, disagree or pass

        `share(votes)` gives the share of `"agree"` among the votes on a statement, without the passes: in Polis, a pass says neither yes nor no. `votes` is a list of votes, each `"agree"`, `"disagree"` or `"pass"`. Replace the `...` with a list comprehension that keeps every vote of `votes` that is not `"pass"`, so that `counted` holds those votes. Then `agree` counts the votes `"agree"` in `counted` with `.count("agree")`, and the last line divides `agree` by the length of `counted`, `len(counted)`, and rounds to two decimals with `round`.

        The check calls `share(["agree", "pass", "agree", "disagree", "agree"])`, which should give `0.75`, then `share(["disagree", "pass", "pass", "agree"])`, which should give `0.5`. Then more lists, with a single vote such as `share(["agree"])` among them.
        """),
        L.task("Make `counted` the votes of `votes` that are not `\"pass\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=5)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`counted` should keep the votes of `votes` that are not `\"pass\"`. A list comprehension keeps some items of a list: `[v for v in votes if ...]`, with a test of `v` after the `if`. Which test holds for every vote except a pass?",
            "Check by hand: `[\"agree\", \"pass\", \"agree\", \"disagree\", \"agree\"]` without the pass holds four votes, three of them `\"agree\"`, so `0.75`. A hidden case is `share([\"agree\"])`: one vote, and it agrees, so `1.0`.",
            "`    counted = [v for v in votes if v != ___]`",
        ],
        why="`[v for v in votes if v != \"pass\"]` keeps every vote that is not a pass: only the votes for and against count in the share.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_common():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Common ground

        `common(shares, bar)` gives the statements that every opinion group agrees with, at least as much as `bar`. `shares` is a dict with a dict for each statement: the share of agree in each opinion group, such as `{"A": 0.9, "B": 0.8, "C": 0.85}`. The loop goes over each `statement` with its `by_group`, through `.items()`, and adds the statement to `found` with `.append` when the test holds. Replace the `...` with the test that every group agrees at least as much as `bar`: then the group that agrees least does too.

        The check calls `common(C.SHARES, 0.7)`, which should give `["S1", "S3"]`, then `common(C.SHARES, 0.5)`, which should give `["S1", "S3", "S5"]`. Then more cases, with a share right at the bar such as `common(C.SHARES, 0.72)` among them.
        """),
        L.task("Make the test hold when every group agrees at least as much as `bar`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_common():
    box_common = L.code_box("common", lines=7)
    box_common
    return (box_common,)


@app.cell(hide_code=True)
def check_common(box_common):
    result_common = L.check("common", box_common.value)
    result_common
    return (result_common,)


@app.cell(hide_code=True)
def hints_common():
    L.hints(
        "common",
        [
            "The lowest share decides: when the group that agrees least reaches `bar`, every group does. `min` gives the lowest of a list of numbers, and `by_group.values()` gives the shares of the groups. How do you compare that lowest share with `bar`, so that a share right at the bar counts?",
            "Check by hand: S2 has the shares 0.95, 0.3 and 0.95; the lowest, 0.3, lies below 0.7, so S2 is not common ground, even though two groups agree strongly. A hidden case is `common(C.SHARES, 0.72)`: the lowest share of S3 is exactly 0.72, and at least as much means that S3 counts.",
            "`        if min(by_group.values()) >= ___:`",
        ],
        why="`min(by_group.values()) >= bar` holds when the group that agrees least still reaches the bar: then every group does, and the statement is common ground.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_preferred():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Machine or mediator?

        `preferred(pairs)` gives the share of the people who rated the statement of the machine higher than the one of a human mediator. `pairs` is a list with a pair for each person: the rating of the statement of the machine and the rating of the statement of the mediator, each from 1 to 7, such as `(6, 4)`. The loop takes each pair apart into `machine` and `mediator`, and adds 1 to `wins` when the test holds. Replace the `...` with the test that the person rated the statement of the machine higher; a tie is not a win. The last line divides `wins` by the number of people, `len(pairs)`, and rounds to two decimals with `round`.

        The check calls `preferred([(6, 4), (3, 5), (7, 6), (4, 5), (5, 2)])`, which should give `0.6`, then `preferred([(2, 6), (5, 6), (6, 3)])`, which should give `0.33`. Then more lists, with ties such as `preferred([(5, 5), (6, 4)])` among them.
        """),
        L.task("Make the test hold when `machine` is higher than `mediator`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_preferred():
    box_preferred = L.code_box("preferred", lines=7)
    box_preferred
    return (box_preferred,)


@app.cell(hide_code=True)
def check_preferred(box_preferred):
    result_preferred = L.check("preferred", box_preferred.value)
    result_preferred
    return (result_preferred,)


@app.cell(hide_code=True)
def hints_preferred():
    L.hints(
        "preferred",
        [
            "Compare the two ratings of one person: `machine` holds the rating of the statement of the machine, and `mediator` the rating of the statement of the mediator. Which comparison holds only when the first number is larger, and not when the two are the same?",
            "Check by hand: in `[(2, 6), (5, 6), (6, 3)]`, only the last person rated the statement of the machine higher, so 1 of 3, `0.33`. A hidden case is `preferred([(4, 4)])`: a tie, so `0.0`.",
            "`        if machine > ___:`",
        ],
        why="`machine > mediator` holds only when the person rated the statement of the machine higher; a tie counts for neither of the two.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. An AI at the table

    A city sets up a citizens' assembly about cameras in public space, with members drawn by lot. To save time, the city wants an AI to draft the common statement of the assembly.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What should the city do?",
        options={
            "write": "Let the AI write the final recommendations, as it is faster than the members",
            "right": "Let the members check, change and vote on the draft, say in public what the AI did, and keep minority views visible",
            "simulate": "Replace the lot with an AI that simulates what the citizens think",
            "liked": "Publish only the statement that most members liked, as the most popular statement shows best what the assembly wants and keeps the report short for the city council",
        },
        correct="right",
        why={
            "right": "Right: the AI saves time on the draft, and the people keep the decision. Who should see which parts of the statement came from the AI?",
            "write": "The members were drawn by lot to decide; an AI that writes the final text takes the decision away from them. To whom should the city answer for the recommendations?",
            "simulate": "A lot gives real residents a say; a simulation guesses what they would say, and nobody can ask it why. What would residents think of a decision based on a simulation?",
            "liked": "The most popular statement can hide a group that rejects it: common ground asks what every group can support. What happens to the views of a minority?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Trust, hype and public understanding](/course/open/soc-trust-and-hype?lang=en), you saw that people use AI more than they trust it, and that trust should fit what a tool does. Here, you saw three ways to let people decide about AI themselves: a citizens' assembly drawn by lot, an online conversation with Polis that looks for common ground, and the Habermas machine, an AI that drafts what a group agrees on. Your `share` gave 0.8 for S1 and 0.17 for S4, without the passes. Your `common` found two statements of six that every group supports at 0.7, where the mean of the groups would have counted four. And your `preferred` showed that the machine won with 4 of 6 people in group 1, and with fewer in the other two groups. This is the last lesson of the basis of people and society: from the history of AI, through how people think, the brain and how people and AI work together, to law, governance and AI in society. Beyond the basis, each of these topics goes deeper.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_common, result_preferred, result_share):
    L.wrap_up(result_share, result_common, result_preferred, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
