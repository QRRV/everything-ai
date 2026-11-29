# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-turing-test-variants. Route: course/route/lessen/mens.yaml. Checks, the counts and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-turing-test-variants", "en")
    C = L.checks   # the lesson's numbers and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en), and one about [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_room():
    quick_room = L.choice(
        "quick-room",
        question="Searle aimed the Chinese Room argument at one claim. Which one?",
        options={
            "weak": "Weak AI: that computers are useful tools for studying how the mind works",
            "right": "Strong AI: that a suitably programmed computer really understands",
            "turing": "That no machine can ever pass a Turing test",
            "tables": "That a rule book can never give good answers in Chinese",
        },
        correct="right",
        why={
            "right": "Searle aimed the argument at strong AI, the claim that a suitably programmed computer really is a mind and understands. In this lesson, you meet critics who found another gap in Turing's test, this time about intelligence.",
            "weak": "Searle had no quarrel with weak AI, the view that computers are useful tools for studying the mind. Which claim says that a program really understands? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "turing": "Searle granted that the room could pass a Turing test in Chinese, with perfect answers. What did Searle say about understanding? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "tables": "In the thought experiment, the rule book gives perfect answers; the question is what anyone in the room understands. Which claim was Searle's target? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
        },
    )
    quick_room
    return (quick_room,)


@app.cell(hide_code=True)
def quick_check_exp_log():
    quick_exp_log = L.choice(
        "quick-exp-log",
        question="Which exponent of 10 gives 1,000 × 1,000 × 1,000?",
        options={
            "three": "3, the exponent of one factor",
            "times": "27, since 3 × 3 × 3 = 27",
            "right": "9, since the logs add up: 3 + 3 + 3",
            "product": "1,000,000,000, the product itself written out",
        },
        correct="right",
        why={
            "right": "1,000 is 10³, and multiplying powers of 10 adds their exponents: 3 + 3 + 3 = 9, so the product is 10⁹. In this lesson, every turn of a conversation multiplies the number of conversations by 1,000, which adds 3 to the exponent.",
            "three": "Each factor is 10³, but there are three factors, and multiplying adds their exponents. What is 3 + 3 + 3? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "times": "Multiplying powers adds their exponents; it does not multiply them. What do the exponents 3, 3 and 3 add up to? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "product": "That is the product, and the question asks for the exponent of 10 that gives it. How many zeros does the product have? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_exp_log
    return (quick_exp_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A Turing test only looks at answers. If good answers were enough, a machine with every answer written out in advance would count as intelligent. Critics of the test took that idea seriously, and others built new tests: one with a robot, one about making something new, a yearly prize, and the puzzle you click through before you log in. In this lesson, you count how large such a machine would have to be.

    **An everyday example.** A student who learns the answers to last year's exam by heart may get a high mark when the same questions come back. The mark can be the same as that of a student who understands the subject; how the answers came about differs. Ned Block's thought experiment makes this into an argument about the Turing test.
    """)
    return


@app.cell(hide_code=True)
def predict_blockhead():
    guess_blockhead = L.guess(
        "blockhead",
        question="Ned Block imagined a machine that has a sensible reply stored for every conversation that can be typed in an hour, all written in advance by a team of programmers. In a Turing test of an hour, it would answer as well as a person. Did Block think the machine is intelligent?",
        options={
            "thinks": "Yes: a machine that passes the test is intelligent",
            "right": "No: all the intelligence it shows is that of its programmers",
            "notice": "Yes, since a judge could never tell it from a person",
            "short": "No, since one hour is too short to be a fair test of intelligence",
        },
        reveal="**No: all the intelligence it shows is that of its programmers.** Block wrote that the machine, for all its good answers, \"has the intelligence of a toaster\". From this, Block concluded that \"the capacity to emit sensible responses is not sufficient for intelligence\": whether behavior is intelligent depends in part on how it is produced. A test that only looks at the answers cannot see that.",
    )
    guess_blockhead
    return (guess_blockhead,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Blockhead.** In 1981, Ned Block published the paper "Psychologism and Behaviorism" in the journal "The Philosophical Review". Block asks you to think of every string of sentences that a judge and a machine could type in a Turing test of an hour, and to keep only the sensible ones: the conversations in which every reply makes sense. That set "has a very large, but nonetheless finite, number of members", so it "could in principle be listed by a very large and clever team working for a long time". The machine keeps these conversations as a tree: at each turn, it finds the conversation so far and types a reply that was stored for it. Block called it "a tree-searcher". Such a machine would pass the test. "But actually, the machine has the intelligence of a toaster": "All the intelligence it exhibits is that of its programmers." Block concluded that "whether behavior is intelligent behavior is in part a matter of how it is produced". Block did not give the machine a name; others later called it Blockhead.

        **How large?** Say a judge can choose from only 1,000 messages at each turn, far fewer than any language allows. After one turn, there are 1,000 conversations; after two turns, 1,000 × 1,000: every turn multiplies the count by 1,000. With logarithms, this is easier to follow: every turn adds 3 to the exponent of 10, so after n turns, there are 10 to the power 3 × n conversations, a number with 3 × n + 1 digits. A disk of 10 terabytes holds 10¹³ bytes. Even at one byte per conversation, five turns no longer fit on it, and eight turns no longer fit on a billion such disks, 10²² bytes. A conversation of an hour has many more turns than eight.

        **Other tests.** Others kept Turing's idea and changed the game: who judges, what is judged, or what counts.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Test | Who and when | What it asks |
        |---|---|---|
        | Total Turing Test | Stevan Harnad | a robot must not only chat but also see, move and act in the world like a person, so that a judge cannot tell it apart from one |
        | Lovelace test | Selmer Bringsjord, Paul Bello and David Ferrucci, 2001 | a machine passes when it makes something new, when this is not a fluke of its hardware, and when its makers cannot explain how it made it; named in honor of Ada Lovelace |
        | CAPTCHA | Luis von Ahn, Manuel Blum, Nicholas Hopper and John Langford, 2003 | a computer sets a small puzzle, such as reading distorted letters, that humans can pass and the programs of the day could not: the test turned around, with a computer as the judge |

        The Lovelace test is strict: Mark Riedl wrote in 2014 that the original test "is unbeatable", and proposed a gentler version. CAPTCHAs became a race: in 2018, a program by Ye and colleagues solved all 11 kinds of text CAPTCHAs it was tested on, taken from popular websites.

        **The Loebner Prize.** In 1990, Hugh Loebner set up a prize with the Cambridge Center for Behavioral Studies for a program that passes a Turing test. The first contest took place on November 8, 1991, at the Computer Museum in Boston: ten judges, six programs, and each program kept to one topic. The winning program, by Joseph Weintraub, was about "whimsical conversation", and five judges took it for a human. Stuart Shieber pointed out the tricks that worked, such as repeating earlier sentences word for word and answers set off by trigger words, and argued that "the competition has no clear purpose". The contest was held until 2019; its one-time prizes of 25,000 and 100,000 dollars were never awarded.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Blockhead** | BLOCK-hed | Ned Block's thought experiment of 1981: a machine that has a sensible reply stored for every conversation of up to an hour, and would pass a Turing test without any intelligence of its own | `C.replies(C.MESSAGES, 5)` |
        | **CAPTCHA** | CAP-cha | a small puzzle on a website, such as reading distorted letters or picking out images, meant to tell humans from bots; a kind of reverse Turing test that a computer sets | |
        | **Loebner Prize** | LOBE-ner prize | a contest held from 1991 to 2019, set up by Hugh Loebner, in which programs took a restricted Turing test, and judges were often fooled by tricks | |
        """),
        L.watch_out("Blockhead is a thought experiment: nobody built it, and nobody could. Block's point is not that such a machine could be made, but that passing a test does not show by itself how the answers are produced."),
        L.watch_out("The 1,000 messages a turn and the disks are the course's own numbers, and generous ones: a real language allows far more messages, so the real tree grows much faster."),
        L.watch_out("A CAPTCHA was made as a test that the programs of the day could not pass. Programs now solve many CAPTCHAs, so websites also look at how you move and click."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Count what a Blockhead must store:

    1. Pick how many messages a judge can choose from at each turn.
    2. After each turn, multiply the number of conversations by that number.
    3. Add up the conversations of all turns: each one needs a stored reply.
    4. Compare the count with the bytes you could store, or take its logarithm: the exponent grows by the same amount at each turn.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.MESSAGES` is 1,000, the course's number of messages a judge can choose from at each turn. For 1 to 5 turns, the cell prints the number of turns, the number of conversations, `C.MESSAGES ** _turns`, and how many digits that number has. Run the cell.
    """)
    return


@app.cell
def example_counts():
    for _turns in range(1, 6):
        _count = C.MESSAGES ** _turns
        print(_turns, _count, len(str(_count)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Every turn adds three zeros: 4 digits, then 7, 10, 13 and 16. After five turns, there are 10¹⁵ conversations, more than the 10¹³ bytes on a disk of 10 terabytes, even at one byte each. And Blockhead needs a stored reply after every turn, not only after the last one. In Exercise 1, you count all these replies; in Exercise 2, you find the turn after which the conversations no longer fit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_replies():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. All the replies

        `replies(choices, turns)` counts the replies that a Blockhead must store for a test of `turns` turns, when the judge can choose from `choices` messages at each turn. `paths` is the number of ways the conversation can have gone so far, and starts at 1; `total` counts the replies, and starts at 0. The `for` loop goes through `range(turns)` with `turn`, once for each turn: `paths` is multiplied by `choices`, and each of these paths needs a reply of its own. Replace the `...` so that `total` grows by the replies of this turn.

        The check calls `replies(3, 2)`, which should give `12`, and `replies(2, 3)`, which should give `14`. Then other numbers, such as `replies(1000, 5)`. The picture shows the tree for 3 messages a turn, with your counts beside it.
        """),
        L.task("Count the replies of every turn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_replies():
    box_replies = L.code_box("replies", lines=8)
    box_replies
    return (box_replies,)


@app.cell(hide_code=True)
def check_replies(box_replies):
    result_replies = L.check("replies", box_replies.value)
    result_replies
    return (result_replies,)


@app.cell(hide_code=True)
def hints_replies():
    L.hints(
        "replies",
        [
            "`total` holds the replies counted so far, and `paths` is the number of conversations after this turn, each of which needs a reply. Add the two with `+`.",
            "Work out `replies(3, 2)`: after the first turn, there are 3 paths, and after the second, 9. How many replies is that in all?",
            "`        total = ___`",
        ],
        why="`total + paths` adds the replies of each turn: for 1,000 messages and 5 turns, that is 1,001,001,001,001,000 replies, a number with 16 digits. Almost all of them belong to the last turn, so the last turn alone decides how large the table is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turns_to_pass():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. When does it no longer fit?

        `turns_to_pass(choices, limit)` finds the first turn after which the number of conversations is larger than `limit`, such as the number of bytes on a disk. `total` is the number of conversations, and starts at 1, the empty conversation; `turns` counts the turns, and starts at 0. Each round of the `while` loop is one turn: `total` is multiplied by `choices`, and `turns` goes up by 1. Replace the `...` with the condition of the loop, so that it stops at the first turn at which `total` is larger than `limit`.

        The check calls `turns_to_pass(10, 1000)`, which should give `4`, and `turns_to_pass(1000, 10 ** 13)`, which should give `5`: one disk of 10 terabytes. Then other limits, such as `10 ** 22`, a billion such disks. The picture shows the number of conversations on a log scale, with your answers as rings.
        """),
        L.task("Keep going as long as the conversations still fit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turns_to_pass():
    box_turns_to_pass = L.code_box("turns_to_pass", lines=8)
    box_turns_to_pass
    return (box_turns_to_pass,)


@app.cell(hide_code=True)
def check_turns_to_pass(box_turns_to_pass):
    result_turns_to_pass = L.check("turns_to_pass", box_turns_to_pass.value)
    result_turns_to_pass
    return (result_turns_to_pass,)


@app.cell(hide_code=True)
def hints_turns_to_pass():
    L.hints(
        "turns_to_pass",
        [
            "`total` is the number of conversations so far, and `limit` is how many fit. The loop should keep going as long as `total` is at most `limit`: compare them with `<=` after `while`.",
            "Work out `turns_to_pass(10, 1000)`: `total` goes 1, 10, 100, 1,000, 10,000. After which turn is it larger than 1,000 for the first time?",
            "`    while ___:`",
        ],
        why="`total <= limit` keeps the loop going while the conversations still fit: 5 turns pass one disk, and 8 pass a billion disks. The logarithm gives the same answer without a loop: 13 / 3 is about 4.3 and 22 / 3 about 7.3, so turns 5 and 8 are the first to pass.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_captcha():
    mo.md(r"""
    ### Exercise 3. A test turned around

    Blockhead shows that good answers alone do not prove intelligence. The tests that came after it each change something about the game: who judges, what is judged, or what counts.
    """)
    return


@app.cell(hide_code=True)
def choice_captcha_cell():
    choice_captcha = L.choice(
        "captcha",
        question="Before you can log in, a website asks you to click every square with a traffic light. What is that, in terms of this lesson?",
        options={
            "total": "A Total Turing Test, since you have to see the images",
            "lovelace": "A Lovelace test, since the website cannot explain your answer",
            "right": "A CAPTCHA: a Turing test with a computer as the judge",
            "blockhead": "A Blockhead: the website looks up your answer in a table",
        },
        correct="right",
        why={
            "right": "A CAPTCHA is a small puzzle that humans can pass and the programs of the day could not, set and marked by a computer: the Turing test turned around. Programs now solve many CAPTCHAs, so websites also look at how you move and click.",
            "total": "A Total Turing Test asks a robot to see and act like a person, and a person judges the robot. Here, who judges, and who is judged?",
            "lovelace": "The Lovelace test asks whether the makers of a machine can explain something new that the machine made. Here, who judges, and who is judged?",
            "blockhead": "Blockhead is the machine that looks up stored replies, and here you are the one being tested. Who sets the puzzle, and who has to solve it?",
        },
    )
    choice_captcha
    return (choice_captcha,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en), you built a room that answers by looking things up; Blockhead is such a room for every conversation, and Block drew about intelligence the kind of conclusion that Searle drew about understanding. With what you learned in [Exponents and logarithms](/course/open/math-exp-log?lang=en), you saw why such a table can never be built: every turn adds 3 to the exponent. In *Language models in the Turing test*, you look at how today's language models do in recent Turing tests.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_captcha, result_replies, result_turns_to_pass):
    L.wrap_up(result_replies, result_turns_to_pass, choice_captcha)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
