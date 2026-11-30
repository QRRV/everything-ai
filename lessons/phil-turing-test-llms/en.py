# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-turing-test-llms. Route: course/route/lessen/mens.yaml. Checks, the study's numbers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai.lesson import lesson

    L = lesson("phil-turing-test-llms", "en")
    C = L.checks   # the study's numbers, the seed and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en), and one about [Random numbers and seeds](/course/open/np-random?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_blockhead():
    quick_blockhead = L.choice(
        "quick-blockhead",
        question="Ned Block's Blockhead would pass a Turing test of an hour by looking up stored replies. What did Block conclude from it?",
        options={
            "pass": "That such a machine is intelligent, since it passes",
            "right": "That good answers alone do not show intelligence: how they come about counts too",
            "build": "That such a machine will be built once computers are fast enough",
            "table": "That a judge would notice the table within the hour, by asking the right questions",
        },
        correct="right",
        why={
            "right": "Block concluded that the capacity to give sensible replies is not enough for intelligence: whether behavior is intelligent depends in part on how it is produced. In this lesson, language models pass a Turing test, and the same question comes back.",
            "pass": "Block argued that the machine has the intelligence of a toaster, however well it does in the test. What did that show about good answers? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
            "build": "The table would be far too large to build, and Block knew it: the argument is a thought experiment. What did it show about good answers? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
            "table": "Block's machine has a sensible reply stored for every conversation, so no question gives it away. What did Block conclude about good answers? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
        },
    )
    quick_blockhead
    return (quick_blockhead,)


@app.cell(hide_code=True)
def quick_check_random():
    quick_random = L.choice(
        "quick-random",
        question="Why do the simulations in this lesson give `np.random.default_rng` a seed, such as 2025?",
        options={
            "better": "Because numbers from a seed are more random than numbers without one",
            "fast": "Because a generator without a seed runs much more slowly",
            "right": "So that every run gives the same random numbers, and results can be repeated",
            "needed": "Because `default_rng` stops with an error as soon as it is called without any seed",
        },
        correct="right",
        why={
            "right": "With the same seed, the generator gives the same numbers every run, so anyone who runs the lesson gets the same simulated studies. In this lesson, the seed 2025 makes the checks and the pictures the same for everyone.",
            "better": "A seed does not make numbers more or less random: it fixes where the generator starts. What does that give you? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "fast": "A seed changes nothing about the speed: it only fixes where the generator starts. What does that give you? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "needed": "`np.random.default_rng()` works without a seed too, and gives other numbers every run. What does a seed add? See [Random numbers and seeds](/course/open/np-random?lang=en).",
        },
    )
    quick_random
    return (quick_random,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Turing proposed the imitation game in 1950. Today's chatbots write fluent text on any subject, so the question whether a machine passes the test has become concrete. In 2025, a study answered it with a yes, in the form of the game that Turing described. In this lesson, you read its numbers, and you check with a simulation whether they could be luck.

    **An everyday example.** Someone claims to taste the difference between two brands of cola, and gets 6 of 10 tastings right. That sounds good, but a person who guesses also gets 6 or more right in about 38 of 100 tries. Only many more tastings, or a much higher score, show that the difference can really be tasted.
    """)
    return


@app.cell(hide_code=True)
def predict_persona():
    guess_persona = L.guess(
        "persona",
        question="In a study from 2025, judges chatted for five minutes with a person and a machine at the same time, and then picked the one they thought was the person. GPT-4.5 had been told to act as a young, introverted person who knows internet culture and uses slang. How often did the judges pick GPT-4.5 as the person?",
        options={
            "rare": "About 1 game in 5, like a chatbot from 1966",
            "half": "About half the games, as if the judges were only guessing",
            "right": "In 73% of the games: more often than the real people",
            "always": "Nearly always, since judges trust fluent writing",
        },
        reveal="**In 73% of the games: more often than the real people.** In every game, one of the two witnesses was a person, so the people were picked in the other 27%. Without the instruction to act as such a person, GPT-4.5 was picked in 36% of the games, and ELIZA, a chatbot from 1966, in 23%.",
    )
    guess_persona
    return (guess_persona,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three parties.** In Turing's own game, an interrogator chats at the same time with two witnesses, a person and a machine, and then says which one is the person. In 2025, Cameron Jones and Benjamin Bergen of UC San Diego played this game with language models, and posted the results as "Large Language Models Pass the Turing Test". 284 people took part: 126 undergraduates of UC San Diego and 158 people paid through Prolific, a website for online studies. Each played 8 rounds of at most 5 minutes, 4 as the interrogator and 4 as the human witness. After leaving out games that did not count, the authors analyzed 1,023 games.

        **The witnesses.** The machines were GPT-4.5, LLaMa-3.1-405B, GPT-4o and ELIZA, a chatbot from 1966. Every language model got a prompt with the rules of the game, which said: "You are about to participate in a Turing test. Your goal is to convince the interrogator that you are a human." With the persona prompt, GPT-4.5 and LLaMa were also told to act as "a young person who is introverted, knowledgeable about internet culture, and uses slang".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Witness | Picked as the person |
        |---|---|
        | GPT-4.5 with the persona | 73% (undergraduates 69%, Prolific 76%) |
        | LLaMa with the persona | 56% (undergraduates 45%, Prolific 65%) |
        | LLaMa without the persona | 38% |
        | GPT-4.5 without the persona | 36% |
        | ELIZA | 23% |
        | GPT-4o without the persona | 21% |

        In every game, one of the two witnesses is a person, so a person is picked exactly when the machine is not: next to GPT-4.5 with the persona, the people were picked in 27% of the games. A judge who guesses picks each witness half the time, so 50% is chance. The authors write that the results are "the first empirical evidence that any artificial system passes a standard three-party Turing test."

        **Above chance?** A share above 50% can still be luck: judges who only guess also pick the machine in more than half of the games in some studies. So the authors tested each result against 50%. LLaMa with the persona was above chance with Prolific, picked in 90 of 139 games, but not with the undergraduates, picked in 49 of 108. In this lesson, you check this yourself: you let the computer play 10,000 studies with judges who guess, and count how often guessing does as well as the machine did.

        **What does passing show?** The authors write: "Fundamentally, the Turing test is not a direct test of intelligence, but a test of humanlikeness." The judges mostly made small talk, in 61% of the games, or asked about feelings and experiences, in 50%. "Only 12% of participants quizzed witnesses on knowledge and reasoning questions of the kind Turing envisioned." As their reason, judges most often named the way a witness wrote (27%) or how the conversation went (23%). Judges were right most often when they "said something strange to see how the witness would react".

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **three-party Turing test** | three-PAR-tee TUR-ing test | Turing's own form of the game: an interrogator chats at the same time with a person and a machine, and says which one is the person; a judge who guesses is right half the time | `C.guessing(C.SEED, 147, 5)` |
        """),
        L.watch_out("Passing a Turing test says that judges could not tell a machine from a person in chats of five minutes. It does not say that the machine thinks or understands: Searle's room and Block's machine were about exactly this difference."),
        L.watch_out("The numbers in this lesson come from the version of the paper posted in March 2025. The authors worked out the chances of guessing with a formula instead of a simulation; with 10,000 studies, the simulation comes close."),
        L.watch_out("The judges were undergraduates and people paid through a website, in chats of five minutes; the study does not say how other judges, or longer chats, would do."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Check whether a result could be luck:

    1. Take the result: how often the machine was picked, in how many games.
    2. Let the computer play many studies with as many games, with a judge who picks at random in every game.
    3. Count in how many of these studies the machine was picked at least as often as in the real study.
    4. A tiny share means that guessing hardly ever does that well: the result is above chance. A large share means that it could be luck.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    One study of 10 games, with a judge who guesses. `np.random.default_rng(C.SEED)` makes a random number generator with the course's seed, 2025, and `integers(0, 2, size=10)` gives a 0 or a 1 for each game: 1 means that the judge picked the machine. Run the cell.
    """)
    return


@app.cell
def example_one_study():
    _rng = np.random.default_rng(C.SEED)
    _picks = _rng.integers(0, 2, size=10)
    print(_picks)
    print(_picks.sum(), "of", len(_picks))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In this study, the judge who guesses picked the machine 8 times of 10, as if the machine passed with 80%. With so few games, guessing can easily look like a result. With another seed, the count changes: sometimes more than half, sometimes less. In Exercise 1, you play 10,000 studies of 147 games at once; in Exercise 2, you count how often they reach a machine's real score.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_guessing():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Judges who guess

        `guessing(seed, games, studies)` plays `studies` studies of `games` games each, with judges who guess. With `import numpy as np` at the top, `rng` is a random number generator made with `np.random.default_rng(seed)`. `picks = rng.integers(0, 2, size=(studies, games))` gives a 0 or a 1 for each game of each study: 1 means that the judge picked the machine. So `picks` has a row for each study and a column for each game. Replace the `...` so that the function gives back, for each study, how many times the machine was picked.

        The check calls `guessing(7, 10, 3)`, which should give `array([7, 4, 4])`, and `guessing(2025, 147, 5)`, five studies of 147 games, as many games as GPT-4.5 with the persona played with Prolific, which should give `array([68, 73, 69, 64, 68])`. Then other studies. The picture shows your 10,000 studies of 147 games next to the 111 times that GPT-4.5 was really picked.
        """),
        L.task("Count the picks of each study."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guessing():
    box_guessing = L.code_box("guessing", lines=8)
    box_guessing
    return (box_guessing,)


@app.cell(hide_code=True)
def check_guessing(box_guessing):
    result_guessing = L.check("guessing", box_guessing.value)
    result_guessing
    return (result_guessing,)


@app.cell(hide_code=True)
def hints_guessing():
    L.hints(
        "guessing",
        [
            "`picks` has a row for each study and a column for each game, with a 1 where the judge picked the machine. `sum` adds up numbers, and `axis` says which way: `axis=0` adds down each column, `axis=1` along each row. Which of the two gives one number for each study?",
            "Work out a small case: for two studies of three games, with the rows `[1, 0, 1]` and `[0, 0, 1]`, the answer should be `array([2, 1])`. Which way do you add?",
            "`    return ___`",
        ],
        why="`picks.sum(axis=1)` adds up each row: the picks of one study. With 147 games, judges who guess pick the machine about 73 or 74 times, half of 147; in the course's 10,000 studies, never more than 100 times, far below the 111 times of GPT-4.5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_at_least():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. As well as the machine?

        `share_at_least(counts, wins)` gets `counts`, the picks of a number of studies with judges who guess, and `wins`, how often a machine was really picked. `hits` starts at 0; the `for` loop goes through `counts` with `count`, and adds 1 to `hits` for each study in which guessing did at least as well as the machine. At the end, `hits / len(counts)` is the share of such studies. Replace the `...` with the condition for such a study.

        The check calls `share_at_least([70, 75, 81, 66], 75)`, which should give `0.5`, and `share_at_least([80, 90], 75)`, which should give `1.0`. Then other studies. The picture shows the course's 10,000 studies for three results of the paper, with your share for each.
        """),
        L.task("Count the studies in which guessing does as well as the machine."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_at_least():
    box_share_at_least = L.code_box("share_at_least", lines=7)
    box_share_at_least
    return (box_share_at_least,)


@app.cell(hide_code=True)
def check_share_at_least(box_share_at_least):
    result_share_at_least = L.check("share_at_least", box_share_at_least.value)
    result_share_at_least
    return (result_share_at_least,)


@app.cell(hide_code=True)
def hints_share_at_least():
    L.hints(
        "share_at_least",
        [
            "`count` is the number of picks in one study, and `wins` how often the machine was really picked. A study counts when `count` is at least `wins`: compare them with `>=` after `if`.",
            "Work out `share_at_least([70, 75, 81, 66], 75)`: in which of the four studies did guessing do at least as well as 75 picks? What share of the four is that?",
            "`        if ___:`",
        ],
        why="`count >= wins` counts the studies in which guessing did at least as well as the machine. For GPT-4.5 with the persona, 111 of 147, that is none of the 10,000: guessing does not explain the result. For LLaMa with the persona and the undergraduates, 49 of 108, it is a share of about 0.86: guessing does as well in most studies.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_meaning():
    mo.md(r"""
    ### Exercise 3. What passing shows

    Your simulation shows that 73% for GPT-4.5 with the persona is not luck. What the result means is another question.
    """)
    return


@app.cell(hide_code=True)
def choice_meaning_cell():
    choice_meaning = L.choice(
        "meaning",
        question="GPT-4.5 with the persona prompt was picked as the person in 73% of the games. What does that show, according to the authors?",
        options={
            "thinks": "That GPT-4.5 thinks and understands the way people do",
            "right": "That GPT-4.5 seems human in short chats: the test measures humanlikeness",
            "luck": "Nothing: with this many games, 73% can easily come from guessing",
            "knows": "That GPT-4.5 knows more than the people it was compared with in the study",
        },
        correct="right",
        why={
            "right": "The authors write that the Turing test \"is not a direct test of intelligence, but a test of humanlikeness\". The judges mostly made small talk and went by the way a witness wrote, and the persona prompt made GPT-4.5 write like a young person online.",
            "thinks": "The test only shows what judges conclude from short chats; Searle and Block argued that this says nothing about thinking or understanding. What do the authors say the test measures?",
            "luck": "With 147 games, judges who guess never picked the machine 111 times in the course's 10,000 studies: the result is far above chance. What does it show, then?",
            "knows": "Only 12% of the judges asked about knowledge or reasoning. What did most judges go by, and what does the test measure, according to the authors?",
        },
    )
    choice_meaning
    return (choice_meaning,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en), you saw that good answers alone do not show intelligence; in this lesson, language models give such answers, and the authors themselves call the test one of humanlikeness. With what you learned in [Random numbers and seeds](/course/open/np-random?lang=en), you simulated judges who guess, and saw which results could be luck. In *Can a machine make something new? The Lovelace objection*, you look at the next question: whether a machine can make something that nobody put into it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_meaning, result_guessing, result_share_at_least):
    L.wrap_up(result_guessing, result_share_at_least, choice_meaning)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
