# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-imitation-game. Route: course/route/lessen/mens.yaml. Checks, the contest of 36 rounds and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-imitation-game", "en")
    C = L.checks   # the lesson's contest of 36 rounds and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en), and one about [Probability: counting how often](/course/open/prob-basics?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_definition():
    quick_definition = L.choice(
        "quick-definition",
        question="Which part of the AI Act's definition of an AI system is a may, not a must?",
        options={
            "infers": "Inferring from its input how to produce its output",
            "machine": "Being machine-based",
            "right": "Adapting after it is put into use",
            "outputs": "Producing outputs that can influence physical or virtual environments",
        },
        correct="right",
        why={
            "right": "The definition says that a system may adapt after deployment, so a spam filter that no longer changes still counts. This lesson asks an older question: not what counts as an AI system, but whether a machine can think.",
            "infers": "Inferring is the key part: it keeps a thermostat with a rule that a person set outside. Which part only may hold? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
            "machine": "A radiologist infers too, but is a person and not an AI system. Which part only may hold? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
            "outputs": "Under the definition, every AI system has outputs that reach the physical or the virtual world. Which part only may hold? See [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en).",
        },
    )
    quick_definition
    return (quick_definition,)


@app.cell(hide_code=True)
def quick_check_probability():
    quick_probability = L.choice(
        "quick-probability",
        question="In 12 rounds of a game, a judge picked right 9 times. Counted from these rounds, what is the probability that this judge picks right?",
        options={
            "count": "9, the number of rounds in which the judge picked right",
            "right": "0.75, which is 9 divided by 12",
            "flipped": "About 1.33: 12 / 9",
            "wrong": "0.25, the share of rounds the judge got wrong",
        },
        correct="right",
        why={
            "right": "A probability counted from tries is how often something happened out of all tries: 9 / 12 = 0.75. In this lesson, you count such a share for the judges in Turing's game.",
            "count": "9 is how often it happened, not yet the probability: a probability is out of all tries. What do you divide by? See [Probability: counting how often](/course/open/prob-basics?lang=en).",
            "flipped": "A probability lies between 0 and 1, and 12 / 9 is larger than 1. Which number goes on top? See [Probability: counting how often](/course/open/prob-basics?lang=en).",
            "wrong": "0.25 is the probability of a wrong pick: 3 of the 12 rounds. What is the probability of a right pick? See [Probability: counting how often](/course/open/prob-basics?lang=en).",
        },
    )
    quick_probability
    return (quick_probability,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Chatbots answer questions, write poems and pass exams, and people argue about whether they think or understand. Such an argument can go on forever when nobody agrees on what thinking means. In 1950, Alan Turing proposed something else: put the question aside, and play a game whose outcome you can count. In this lesson, you meet that game and count its outcome yourself.

    **An everyday example.** When you chat with the help desk of a web shop, you cannot always tell at first whether a person or a computer is answering. After a few questions, you often can. Turing's game turns exactly this into a test: how often does someone who asks questions pick right?
    """)
    return


@app.cell(hide_code=True)
def predict_judge():
    guess_judge = L.guess(
        "judge",
        question="In Turing's game, a judge chats by typing with a person and a machine, and must say which one is the machine. Suppose nothing in the answers gives the machine away. How often does the judge pick right?",
        options={
            "never": "Never, since the machine wins every round",
            "right": "About half the time, as with guessing",
            "always": "Always, since a judge can keep asking until the machine slips up",
            "seventy": "In 70 percent of the rounds, as Turing predicted",
        },
        reveal="**About half the time, as with guessing.** When nothing gives the machine away, the judge can only guess, and a guess between two players is right half the time. So the closer the judge's share of right picks comes to 0.5, the better the machine imitates a person. Turing's prediction asked for less: no more than 0.7.",
    )
    guess_judge
    return (guess_judge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The question.** In 1950, Alan Turing published a paper in the journal "Mind" that opens: "I propose to consider the question, ‘Can machines think?’" Turing found the question, put that way, "too meaningless" to answer, since everything hangs on what the words machine and think mean. So Turing put a game in its place.

        **The imitation game.** As Turing first described it, three people play the game: a man (A), a woman (B) and an interrogator (C), who may be of either sex. The interrogator stays in a room apart and must find out which of the other two is the man and which is the woman. The answers are typed, ideally over a teleprinter, so that voices and handwriting give nothing away. Then Turing asks: "What will happen when a machine takes the part of A in this game?" Today, the game is usually told in a simpler form, the Turing test: a judge chats by typing with a person and a machine, and must say which one is the machine.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A prediction you can count.** Turing expected that in about fifty years, computers with "a storage capacity of about 10⁹" would play the game so well "that an average interrogator will not have more than 70 percent chance of making the right identification after five minutes of questioning." In numbers: after five minutes, the judges' share of right picks should be 0.7 at most. A judge who only guesses gets about 0.5; a judge who always catches the machine gets 1. Turing also expected that by the end of the century, "the use of words and general educated opinion will have altered so much that one will be able to speak of machines thinking without expecting to be contradicted."

        **Nine objections.** Turing went through nine objections to the idea that machines could think, and answered each one:

        | Objection | In short |
        |---|---|
        | The theological objection | thinking needs an immortal soul, and a machine has none |
        | The "heads in the sand" objection | the consequences of machines thinking would be too dreadful |
        | The mathematical objection | results in logic show limits to what a machine can do |
        | The argument from consciousness | a machine would have to feel, not only produce words |
        | Arguments from various disabilities | "a machine can never do X", such as be kind or make mistakes |
        | Lady Lovelace's objection | a machine only does what we order it to do, and cannot originate anything |
        | The argument from continuity of the nervous system | a brain works with continuous signals, a computer in discrete steps |
        | The argument from informality of behavior | no set of rules can cover everything a person does |
        | The argument from extra-sensory perception | people might have telepathy, and a machine not |

        Lady Lovelace's objection goes back to the notes of Ada Lovelace on the Analytical Engine of Charles Babbage: "The Analytical Engine has no pretensions to originate anything."

        **Older roots.** The idea of a test of language is older. In "Discourse on the Method" (1637), Descartes wrote that machines that looked like us "could never use words, or put together signs, as we do in order to declare our thoughts to others". Descartes expected machines to fail such a test; Turing left the outcome open, to be counted.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Turing test** | TUR-ing test | a test proposed by Alan Turing in 1950: a judge chats in writing with a person and a machine, and if the judge cannot reliably tell which one is the machine, the machine passes | `C.share_right(C.RIGHTS)` |
        | **imitation game** | im-ih-TAY-shun game | Turing's own name for the game: an interrogator questions two hidden players in writing and must tell them apart | `C.ROUNDS` |
        """),
        L.watch_out("Passing the game means that a machine can chat like a person for a while. Whether that is enough for thinking or understanding is a question of its own, and not everyone agrees with Turing that a game can settle it."),
        L.watch_out("The 36 rounds of this lesson are made up by the course. Real contests have many judges, and their results depend on the judges, the time and the rules of the game."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Count the outcome of an imitation game:

    1. Keep a log: for each round, how long the chat lasted and whether the judge picked the machine.
    2. Count the rounds in which the judge picked right, and divide by the number of rounds: the share of right picks.
    3. Set the share next to 0.5, what guessing gives, and next to 0.7, Turing's bar.
    4. Count per length of chat, since Turing's bar is about five minutes.
    5. Say what the count does not say: whether the machine thinks.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SAMPLE` is a list of the first six rounds of a made-up contest. Each round is a dictionary with two keys: `"minutes"`, how long the judge chatted, and `"right"`, which is `True` when the judge picked the machine and `False` when the judge was fooled. Run the cell.
    """)
    return


@app.cell
def example_rounds():
    for _one in C.SAMPLE:
        print(_one)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In 4 of these 6 rounds, the judge picked right: a share of 4 / 6, about 0.67. That is below 0.7, so in this small sample the machine reaches Turing's bar. But only two of the six rounds lasted five minutes, and six rounds are few. The whole contest, `C.ROUNDS`, has 36 rounds: in Exercise 1, you count the share for all of them; in Exercise 2, you count it for each length of chat.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_share_right():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The share of right picks

        `share_right(rights)` gets a list `rights` with `True` for each round in which the judge picked the machine, and `False` for each round in which the judge was fooled. `right` starts at 0, and the `for` loop goes through the list with `was_right`, adding 1 to `right` for each `True`. Replace the `...` so that the function gives back the share of rounds in which the judge picked right: a number from 0 to 1.

        The check calls `share_right([True, True, False, True])`, which should give `0.75`, and `share_right([True, False])`, which should give `0.5`. Then the whole contest. The picture shows the 36 rounds, and where your share of the whole contest lies on the scale from 0 to 1.
        """),
        L.task("Give back the share of right picks."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_right():
    box_share_right = L.code_box("share_right", lines=7)
    box_share_right
    return (box_share_right,)


@app.cell(hide_code=True)
def check_share_right(box_share_right):
    result_share_right = L.check("share_right", box_share_right.value)
    result_share_right
    return (result_share_right,)


@app.cell(hide_code=True)
def hints_share_right():
    L.hints(
        "share_right",
        [
            "`right` is the number of rounds in which the judge picked right, and `len(rights)` is the number of rounds in the list. A share is a count divided by a total, with `/`; `return` hands it back.",
            "Work out the first case: `[True, True, False, True]` has 3 right picks in 4 rounds, and 3 divided by 4 is 0.75. Which of the two names is the count, and which one gives the total?",
            "`    return ___`",
        ],
        why="`right / len(rights)` is the share of rounds in which the judge picked right: a probability counted from tries. On the whole contest, it is 24 / 36, about 0.67: below Turing's bar of 0.7, and well above the 0.5 of guessing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_after():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Per length of chat

        Turing's bar is about five minutes of questioning, and in the contest some chats lasted 2 minutes and others 10. `share_after(rounds, minutes)` gets the whole log `rounds`, a list of dictionaries like the ones in the worked example, and a length of chat `minutes`. The `for` loop goes through the rounds with `one`; `total` counts the rounds that lasted `minutes` minutes, and `right` counts the ones among them in which the judge picked right. Replace the `...` with the condition for a round that lasted `minutes` minutes.

        The check calls `share_after([{"minutes": 5, "right": True}, {"minutes": 2, "right": False}, {"minutes": 5, "right": False}], 5)`, which should give `0.5`, and the same rounds with `2`, which should give `0.0`. Then the whole contest. The picture shows your share for chats of 2, 5 and 10 minutes, next to guessing and Turing's bar.
        """),
        L.task("Count only the rounds of one length of chat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_after():
    box_share_after = L.code_box("share_after", lines=10)
    box_share_after
    return (box_share_after,)


@app.cell(hide_code=True)
def check_share_after(box_share_after):
    result_share_after = L.check("share_after", box_share_after.value)
    result_share_after
    return (result_share_after,)


@app.cell(hide_code=True)
def hints_share_after():
    L.hints(
        "share_after",
        [
            "`one` is the round the loop is at, and `one[\"minutes\"]` is how long that chat lasted. `minutes` is the length of chat the function counts. A round belongs in the count when the two are the same: compare them with `==` after `if`.",
            "Work out one round: `{\"minutes\": 2, \"right\": False}`, while the function counts for `minutes` equal to 5. Does this round belong in the count? And a round of 10 minutes?",
            "`        if ___:`",
        ],
        why="`one[\"minutes\"] == minutes` keeps only the rounds of that length. On the whole contest: after 2 minutes 0.5, as with guessing; after 5 minutes about 0.67, just below Turing's bar; after 10 minutes about 0.83, above it. With more time, the judges catch this machine more often.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_objection():
    mo.md(r"""
    ### Exercise 3. Which objection?

    Your count says how often the judges were fooled, not whether the machine thinks. Turing knew that people would object, and the objections in the paper come back in what people say about chatbots today.
    """)
    return


@app.cell(hide_code=True)
def choice_objection_cell():
    choice_objection = L.choice(
        "objection",
        question="Someone says about a chatbot: \"It only does what its makers and its training data made it do, so it can never come up with anything new.\" Which of Turing's nine objections is this closest to?",
        options={
            "consciousness": "The argument from consciousness",
            "theological": "The theological objection",
            "mathematical": "The mathematical objection, from the limits of logic",
            "right": "Lady Lovelace's objection",
        },
        correct="right",
        why={
            "right": "Ada Lovelace wrote that the Analytical Engine \"has no pretensions to originate anything\": it does what it is ordered to do. The remark about the chatbot makes the same point. Whether the objection holds for machines that learn from data is a question a later lesson takes up.",
            "consciousness": "The argument from consciousness is about feeling: a machine would have to feel, not only produce words. The remark is about something else: making something new. Which objection is that?",
            "theological": "The theological objection says that thinking needs a soul. The remark is about making something new, beyond what was put in. Which objection goes back to notes on the Analytical Engine?",
            "mathematical": "The mathematical objection uses results in logic to show what machines cannot do. The remark is about making something new, beyond what was put in. Which objection is that?",
        },
    )
    choice_objection
    return (choice_objection,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What counts as an AI system? Definitions in standards and law](/course/open/phil-defining-ai-systems?lang=en), a definition decided what counts; here, Turing put a game in place of a definition, and with what you learned in [Probability: counting how often](/course/open/prob-basics?lang=en), you counted its outcome as a share of right picks. In *The Chinese Room: strong and weak AI*, you meet an argument that passing such a test is not the same as understanding: a room that answers in Chinese without understanding a word.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_objection, result_share_after, result_share_right):
    L.wrap_up(result_share_right, result_share_after, choice_objection)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
