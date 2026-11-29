# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-people-and-machines. Route: course/route/lessen/mens.yaml. Checks, the course's table of uses, the bank and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-people-and-machines", "en")
    C = L.checks   # the course's table of uses, the bank and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en) and [Winning a game: minimax](/course/open/search-minimax?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="A speech recognizer is right for 94% of all test recordings. Speakers with a strong regional accent make up 5% of the recordings. What does the 94% say about them?",
        options={
            "same": "That they get about 94% too, since the score covers everyone in the test set",
            "right": "Little: a group of 5% hardly moves the total, so measure it apart",
            "lower": "That they get less than 94%, since accents are always harder",
            "none": "Nothing: an accent makes a recording useless for testing",
        },
        correct="right",
        why={
            "right": "An overall score weighs each group by its size: even 60% for the 5% would lower the total by less than two points. The AI Act, which you meet in this lesson, asks the makers of systems that decide about people to examine their data for possible biases.",
            "same": "The 94% is an average over all recordings, weighed by how many each group has. How much can a group of 5% change it? See [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).",
            "lower": "The 94% alone cannot tell: the group can score higher, the same or lower. How do you find out? See [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).",
            "none": "Recordings with an accent are just the ones to test on. What does the overall score hide about a small group? See [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_chess():
    quick_chess = L.choice(
        "quick-chess",
        question="Your minimax searched tic-tac-toe to the end of every game. Why can a chess program not do that?",
        options={
            "three": "Minimax only works for games with three in a row",
            "right": "Chess has far too many positions: it looks a few moves ahead and estimates",
            "draw": "Chess has no draws, so minimax gives no value",
            "opponent": "Minimax needs to know in advance which move the opponent will make, and in chess nobody knows",
        },
        correct="right",
        why={
            "right": "Tic-tac-toe took 549,946 calls; chess has more positions than any computer could ever visit. Yet programs that look ahead and estimate have beaten the world champion since 1997, while a robot still finds it hard to clear a table: this lesson is about that difference.",
            "three": "Minimax works for any game where two players take turns, with a value for each game that is over. What is the problem with chess? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
            "draw": "Chess does have draws, and minimax gives them 0, as in tic-tac-toe. What makes chess too big? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
            "opponent": "Minimax does not know the opponent's move: it takes the best move for each player in turn. What makes chess too big for that? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
        },
    )
    quick_chess
    return (quick_chess,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Winning a game: minimax](/course/open/search-minimax?lang=en), your function searched every game of tic-tac-toe in a few seconds, and chess programs have beaten the world champion since 1997. Yet a robot that clears the table after dinner in any house is still a research project in 2026. What is hard for people is often easy for a computer, and the other way round; knowing which is which tells you where AI is strong and where it is not. And AI acts on people: in [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en), a model that was right on average was wrong for a group that was missing from its data. So the EU made a law that sorts uses of AI by the harm they can do to people, and forbids a few of them outright. This lesson is a taste of the domain *People and society*: the history of AI, the mind, the law and society, with little code.

    **An everyday example.** A pocket calculator from the 1970s divides 7,346,912 by 4,817 in a second, which takes you minutes with pen and paper. A child of three finds a sock under the bed and puts it in the laundry basket, which no calculator will ever do, and which a robot in a house it does not know still finds hard.
    """)
    return


@app.cell(hide_code=True)
def predict_age():
    guess_age = L.guess(
        "age",
        question="The roboticist Hans Moravec compared how long evolution has worked on seeing and moving, about a billion years, with how long people have had abstract thought, such as arithmetic. How old is abstract thought, in Moravec's estimate?",
        options={
            "billion": "About a billion years: as old as seeing and moving",
            "million": "About 10 million years",
            "right": "Less than 100 thousand years",
            "writing": "About 5,000 years: as old as writing",
        },
        reveal="**Less than 100 thousand years.** Moravec, in *Mind Children* (1988): the sensory and motor parts of the brain hold \"a billion years of experience about the nature of the world and how to survive in it\", while abstract thought is \"a new trick, perhaps less than 100 thousand years old\". A billion years made seeing, grasping and walking so good that we do not notice how hard they are; arithmetic and chess are new to us, and feel hard.",
    )
    guess_age
    return (guess_age,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Moravec's paradox.** In 1988, Moravec wrote that "it is comparatively easy to make computers exhibit adult level performance on intelligence tests or playing checkers, and difficult or impossible to give them the skills of a one-year-old when it comes to perception and mobility". In 1994, the psychologist Steven Pinker put it shorter: "the hard problems are easy and the easy problems are hard". This is **Moravec's paradox**. Moravec explained it with evolution, as in the guess: what we do without thinking is old and well tuned, and we only notice the effort of what is new to us. Since then, computers have learned to see and to write texts that seemed out of reach; the paradox now shows most in the body. Folding laundry or making coffee in a house it has never seen is still hard for a robot in 2026.

        **The AI Act.** AI systems decide about people: who gets a loan, who is invited for a job interview, whose application for a benefit is checked. The EU made a law for them, the **AI Act**, Regulation (EU) 2024/1689. It entered into force on 1 August 2024, and its rules apply in steps. The Act looks at what a system is used for, not at how it works: the same kind of model can be harmless in one use and forbidden in another.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The risk pyramid.** The AI Act sorts uses of AI by the harm they can do to people, in four levels that are usually drawn as a pyramid, the **risk pyramid**. At the narrow top, **unacceptable risk**: a short list of practices that are forbidden. Below it, **high risk**: uses in areas such as hiring, credit, education, benefits, the police and the courts, which must meet strict requirements before they may be used, such as good data, records of how the system works, and people who check it and can stop it. Then **limited risk**: a chatbot has to tell people that they are talking to an AI, and a deepfake has to say that it was made. At the wide bottom, **minimal risk**: spam filters, route planners and the opponents in a video game, for which the Act adds no duties.

        **Prohibited practices.** Article 5 lists what nobody may put on the market or use in the EU since 2 February 2025, the **prohibited AI practices**: manipulating people in a way that causes significant harm; exploiting their age, a disability or a hard social or economic situation; social scoring, rating people on their behavior and treating them worse for it; predicting from a profile alone that someone will commit a crime; scraping face images from the internet or from cameras, without a target, to build a database for face recognition; inferring the emotions of people at work and in education, except for medical or safety reasons; sorting people by their face or body into race, political opinion, religion or sexual orientation; and recognizing people from a distance in real time in public places for the police, apart from a few narrow cases, such as the search for a missing child. A change to the Act in July 2026 adds two more from 2 December 2026: AI that makes realistic sexual pictures or videos of a real person without that person's consent, and AI that makes material of child sexual abuse. Breaking the ban can cost a company up to 35 million euros or 7% of its turnover in a year, whichever is higher.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **Moravec's paradox** | | what is hard for people, such as arithmetic or chess, is often easy for a computer, and what a small child does without thinking, such as seeing and grasping, is hard for a machine | |
        | **AI Act** | | the EU law on AI, Regulation (EU) 2024/1689: rules by level of risk, from no new duties to prohibited | |
        | **risk pyramid** | | the usual picture of the AI Act: four levels of risk, from prohibited at the narrow top to minimal at the wide bottom | `"unacceptable"`, `"high"`, `"limited"`, `"minimal"` |
        | **prohibited AI practice** | | a use of AI that the AI Act forbids outright, listed in its Article 5 | |
        """),
        L.watch_out("This lesson is not legal advice. Which level a real system has depends on exactly what it does and for whom: the course's table gives typical cases. The AI Act changes too: the lesson follows its text as it stood on 29 November 2026, so check the text that applies on the day you need it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Placing a use of AI on the risk pyramid:

    1. Say what the system is used for: what it decides, and about whom.
    2. Is the use on the list of prohibited practices? Then it is forbidden.
    3. Is it in an area of high risk, such as hiring, credit, education or benefits? Then strict requirements apply.
    4. Does it talk to people, or make pictures, sound or text that look real? Then it has to say so.
    5. Otherwise it has minimal risk, and no new duties.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell keeps four uses with their level in the dictionary `levels`, and the duty of each level in the dictionary `duties`. The loop looks up the level of each use, and then the duty of that level. Run the cell.
    """)
    return


@app.cell
def example_lookup():
    levels = {"spam filter": "minimal", "chatbot": "limited", "CV screening": "high",
              "social scoring": "unacceptable"}
    duties = {"minimal": "no new duties", "limited": "say that it is an AI",
              "high": "strict requirements", "unacceptable": "prohibited"}
    for use in levels:
        level = levels[use]
        print(use, "|", level, "|", duties[level])
    return duties, level, levels, use


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The cell prints four lines, from `spam filter | minimal | no new duties` to `social scoring | unacceptable | prohibited`. The loop goes through the keys of `levels` in the order they were written, and each line takes two lookups: the level of the use, and the duty of that level. A real check is harder than a lookup: whether a CV tool has high risk depends on what it does, and that takes someone who reads the text of the Act. The dictionary only holds the outcome.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_counts():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Counting per level

        A made-up bank lists the AI systems it uses or plans to use. `tier_counts(uses, tiers)` gets that list and a dictionary that gives each use its level, and gives back the dictionary `counts`, with how many of the uses there are at each level. `counts` starts at 0 for each of the four levels, the loop goes through the uses with `use`, and `level` is the level of that use, looked up in `tiers`. Replace the `...` with a line that adds 1 to the count of `level`.

        The check calls `tier_counts(C.BANK, C.TIERS)`: the seven uses of the bank, and the course's table of twelve uses. Then no uses at all, the chatbot twice, social scoring alone, all twelve uses of the table, and three uses with a made-up table of their own.
        """),
        mo.md(C.uses_table(L.lang)),
        L.task("Add 1 to the count of the level of each use."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counts():
    box_counts = L.code_box("counts", lines=7)
    box_counts
    return (box_counts,)


@app.cell(hide_code=True)
def check_counts(box_counts):
    result_counts = L.check("counts", box_counts.value)
    result_counts
    return (result_counts,)


@app.cell(hide_code=True)
def hints_counts():
    L.hints(
        "counts",
        [
            "Counting with a dictionary, as in [Dictionaries](/course/open/py-dicts?lang=en). `counts[level]` is the count so far at the level of this use, and the line gives `counts[level]` a new value: one more.",
            "With the bank's list, the chatbot comes first: `level` is `\"limited\"`, and `counts[\"limited\"]` goes from 0 to 1. On the right of the `=` comes the old count, and something more.",
            "`        counts[level] = ___`",
        ],
        why="`counts[level] = counts[level] + 1` reads the count of this level, adds 1, and puts the new count back under the same key. For the bank: 1 unacceptable, the emotions of staff; 2 high, credit scores and CV screening; 1 limited, the chatbot; and 3 minimal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fine():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The highest fine

        `max_fine(turnover)` gets the turnover of a company in a year, in euros, and gives back the highest fine for a prohibited practice: 35 million euros, or 7% of the turnover, whichever is higher. `fixed` is the 35 million, `share` is 7% of the turnover, and `max(fixed, share)` keeps the higher of the two. Replace the `...` with 7% of `turnover`.

        The check calls `max_fine(2000000000)`: a company with a turnover of 2 billion euros. Then a turnover of 100 million, of 500 million, of 0, of 10 billion and of 600 billion euros.
        """),
        L.task("Make `share` 7% of `turnover`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fine():
    box_fine = L.code_box("fine", lines=5)
    box_fine
    return (box_fine,)


@app.cell(hide_code=True)
def check_fine(box_fine):
    result_fine = L.check("fine", box_fine.value)
    result_fine
    return (result_fine,)


@app.cell(hide_code=True)
def hints_fine():
    L.hints(
        "fine",
        [
            "7% is 7 hundredths. `share` is that part of `turnover`: a number times `turnover`.",
            "1% of 2 billion euros is 20 million, so 7% is 140 million: more than the 35 million, so for this company the fine can go up to 140 million.",
            "`    share = ___ * turnover`",
        ],
        why="`share = 0.07 * turnover` takes 7 hundredths of the turnover: 140 million euros for 2 billion. Up to a turnover of 500 million, 7% is at most 35 million, and the fixed amount counts; above it, the share.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_moravec():
    mo.md(r"""
    ### Exercise 3. Hard for whom?

    Eight tasks. Put each in the column that fits it: hard for people and easy for a computer, or easy for people and hard for a robot.
    """)
    return


@app.cell(hide_code=True)
def sort_moravec_cell():
    sort_moravec = L.sort("moravec")
    sort_moravec
    return (sort_moravec,)


@app.cell(hide_code=True)
def check_moravec(sort_moravec):
    result_moravec = L.check("moravec", sort_moravec)
    result_moravec
    return (result_moravec,)


@app.cell(hide_code=True)
def hints_moravec():
    L.hints(
        "moravec",
        [
            "Moravec's paradox, and the guess: what is new to us, such as arithmetic and games with rules, is hard for us and easy for a computer. What every child learns, such as seeing, grasping and moving, is easy for us.",
            "Four tasks are about numbers, rules and memory; four are about hands and eyes in a world that is never twice the same.",
            "Hard for people: long division, chess, \\_\\_\\_ and \\_\\_\\_. Easy for people: coffee, laundry, \\_\\_\\_ and \\_\\_\\_.",
        ],
        why="**Hard for people, easy for a computer:** long division, chess, a thousand numbers and every game of tic-tac-toe: numbers, rules and memory, which a computer does without a slip. **Easy for people, hard for a robot:** coffee in a strange kitchen, laundry, shoelaces and clearing the table: seeing, grasping and moving among things that are never twice the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_banned():
    mo.md(r"""
    ### Exercise 4. Which one is forbidden?

    Four AI systems, each used in the EU.
    """)
    return


@app.cell(hide_code=True)
def choice_banned_cell():
    choice_banned = L.choice(
        "banned",
        question="Since 2 February 2025, which of these may nobody in the EU use?",
        options={
            "chatbot": "A chatbot on a city's website that answers questions about parking permits, and says that it is an AI",
            "cv": "A system that ranks job applicants by their CVs",
            "right": "A system that reads the emotions of staff in meetings",
            "spam": "A spam filter for the email of all staff",
        },
        correct="right",
        why={
            "right": "Article 5 forbids systems that infer the emotions of people at work and in education, except for medical or safety reasons. Ranking applicants is allowed, as a use with high risk and strict requirements; the chatbot only has to say that it is an AI, and the spam filter has no new duties.",
            "chatbot": "A chatbot is allowed: it has to tell people that they are talking to an AI, and this one does. Which of the four does Article 5 forbid?",
            "cv": "Ranking job applicants has high risk: it is allowed, with strict requirements before it may be used. Which use does the Act forbid outright?",
            "spam": "A spam filter has minimal risk: the Act adds no duties. Which of the four is on the list of prohibited practices?",
        },
    )
    choice_banned
    return (choice_banned,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Winning a game: minimax](/course/open/search-minimax?lang=en), you searched a game to the end, the kind of work that is easy for a computer; in [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en), you saw how a model can harm a group of people. This lesson put both side by side: Moravec's paradox, about what is hard for whom, and the AI Act, which sorts uses of AI by the harm they can do and forbids a short list outright. The domain *People and society* goes much further: the history and philosophy of AI, how people think and what the brain teaches AI, working with AI, and the law, governance and society. With *Show extra lessons* on, *Spam or not: naive Bayes* comes next, where counted words sort messages into spam and ok. In the next lesson, *What a paper, a preprint and peer review are*, you start reading research yourself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_banned, result_counts, result_fine, result_moravec):
    L.wrap_up(result_counts, result_fine, result_moravec, choice_banned)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
