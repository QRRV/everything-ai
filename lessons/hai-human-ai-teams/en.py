# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-human-ai-teams. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-human-ai-teams", "en")
    C = L.checks   # team_answer and kind, the made-up mails, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en) and [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tone():
    quick_tone = L.choice(
        "quick-tone",
        question="An AI assistant answers your question about a date in a calm, sure tone. What does that tone tell you about whether the answer is right?",
        options={
            "checked": "That it checked the date at a source",
            "right": "Little: a wrong answer often sounds just as sure",
            "memory": "That the date is in its memory",
            "likely": "That it is right, since a language model only writes in a sure tone when the facts behind its words are true",
        },
        correct="right",
        why={
            "right": "Right: the model writes a likely next word each time, and likely is not the same as true. In this lesson, an AI comes with a number that says how sure it is, and that number only helps when it means something.",
            "checked": "A chat assistant does not check each answer at a source by itself, and its tone says nothing about that. How does a wrong answer sound? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
            "memory": "The model keeps no list of facts to look up: it writes a likely next word each time. How does a wrong answer sound? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
            "likely": "The model picks likely words, a likely word can be wrong, and the tone stays the same. How does a wrong answer sound? See [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en).",
        },
    )
    quick_tone
    return (quick_tone,)


@app.cell(hide_code=True)
def quick_check_threshold():
    quick_threshold = L.choice(
        "quick-threshold",
        question="A spam filter calls a mail spam once its probability of spam reaches 0.5. You raise that to 0.8. What usually happens?",
        options={
            "right": "Recall goes down, precision goes up",
            "both": "Both go up",
            "none": "Nothing: the same mails stay spam",
            "more": "Recall goes up, since a stricter filter looks more closely at each mail and so finds more of the spam",
        },
        correct="right",
        why={
            "right": "Right: with a higher threshold, the filter calls fewer mails spam, so it misses more spam, and what it does call spam is more often spam. In this lesson, a team uses a threshold too: on how sure the AI is.",
            "both": "Raising the threshold trades one for the other: the filter calls fewer mails spam. Which of the two goes down? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "none": "Mails with a probability between 0.5 and 0.8 stop being called spam. What does that do to recall? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
            "more": "A stricter filter calls fewer mails spam, not more, so it finds less of the spam. What happens to precision? See [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en).",
        },
    )
    quick_threshold
    return (quick_threshold,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An AI that gets 14 of 20 cases right, and a person who gets 13 right: together, they should do better than both. Not by itself. A team of a person and an AI can do worse than the better of the two, and in many experiments, it did. In this lesson, you simulate a team on 20 made-up mails: the team takes the AI's answer when the AI is sure enough, and the person's answer otherwise. Then you look for the thresholds at which the team beats each of them alone.

    **An everyday example.** A navigation app and a driver who knows the town: the app knows where the traffic is, and the driver knows about the road that closed this morning. Together, they beat each alone only if the driver knows when to follow the app, and when not to.
    """)
    return


@app.cell(hide_code=True)
def predict_freestyle():
    guess_freestyle = L.guess(
        "freestyle",
        question="In 2005, a chess site held a freestyle tournament: anyone could enter, with as many computers as they liked, grandmasters and chess supercomputers among them. Who won? Answer before you read on.",
        options={
            "master": "A grandmaster with a fast computer",
            "machine": "The strongest chess computer alone",
            "right": "Two amateurs with three ordinary computers",
            "people": "A team of grandmasters without computers, since people still saw deeper into a position than any machine",
        },
        reveal="**Two amateurs with three computers.** Steven Cramton and Zackary Stephen, with chess ratings of 1685 and 1398, far below a grandmaster, won with \"three computers at the same time.\" In the same tournament, the supercomputer Hydra \"was no match for a strong human player using a relatively weak laptop.\" Garry Kasparov, the former world champion, drew a lesson from it: \"Weak human + machine + better process was superior to a strong computer alone and, more remarkably, superior to a strong human + machine + inferior process.\" How a team works together can matter more than how strong its members are.",
    )
    guess_freestyle
    return (guess_freestyle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Symbiosis.** In 1960, J. C. R. Licklider borrowed a word from biology. A fig tree is pollinated by a single kind of insect, and that insect cannot eat without the tree. In Licklider's words, symbiosis is a "living together in intimate association, or even close union, of two dissimilar organisms". Licklider hoped for the same between people and computers: "The hope is that, in not too many years, human brains and computing machines will be coupled together very tightly," each doing what it is good at. People would set the goals, make the hypotheses and judge the results, and "Computing machines will do the routinizable work that must be done to prepare the way for insights and decisions."

        **Augmenting.** Two years later, Douglas Engelbart wrote about augmenting human intellect: making a person better able to take on a complex problem, to understand it and to find solutions, faster, better, or at all where none seemed possible before. "We do not speak of isolated clever tricks that help in particular situations." What gets better is the whole system: a person with language, tools, methods and training.

        **A team at the chessboard.** In June 1998, in León, Spain, Kasparov played a match of advanced chess against Veselin Topalov, each with a chess program beside them. "Our advanced chess match ended in a 3–3 draw." The freestyle tournament of 2005 followed, and chess with a program at the player's side is often called centaur chess.

        **A Dutch program.** In August 2019, six Dutch universities got about 19 million euros from the Dutch Research Council (NWO) for a ten-year program on hybrid intelligence, from 2020 to 2029, with Frank van Harmelen as its main applicant: VU Amsterdam, the University of Amsterdam, TU Delft, and the universities of Groningen, Leiden and Utrecht. Its researchers write: "We define hybrid intelligence (HI) as the combination of human and machine intelligence, augmenting human intellect and capabilities instead of replacing them". The words of Engelbart come back in it. So **hybrid intelligence** is the idea that people and AI systems work best as a team in which each adds what the other lacks, instead of AI replacing people.

        **Why a team often loses.** A team does not beat its members by itself. In 2021, Bansal and others asked: "Can explanations help lead to complementary performance, where team accuracy is higher than either the human or the AI working solo?" Researchers call this human-AI **complementarity**: when a person and an AI system together do better than either of them alone, because they are good at different things or make different mistakes. In 2024, Vaccaro, Almaatouq and Malone pooled 106 experiments from 2020 to 2023, and found: "on average, human-AI combinations performed significantly worse than the best of humans or AI alone". The teams did beat people alone. The losses came from tasks with a choice between a few options, such as spam or not, and "when humans outperformed AI alone, we found performance gains in the combination," "but when the AI outperformed humans alone we found losses." Their explanation for the gains: people who do the task well "are also better at deciding in which cases to trust their own opinions". The authors call it synergy when a team does better than both of its members alone, and augmentation when it does better than the person alone.

        The picture puts these steps on a line:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Above the line: Licklider in 1960, the match in León in 1998 and the Dutch program of 2019. Below it: Engelbart in 1962, the tournament of 2005 and the review of 2024.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **complementarity** | kom-pluh-men-TAIR-uh-tee | when a person and an AI system together do better than either of them alone, because they are good at different things or make different mistakes | `kind(team, ai, person)` |
        | **hybrid intelligence** | HY-brid in-TEL-uh-junss | the idea that people and AI systems work best as a team in which each adds what the other lacks, instead of AI replacing people | `team_answer(ai, confidence, person, threshold)` |
        """),
        L.watch_out("The 20 mails of the exercises, the answers of the AI and the person, and how sure the AI is, are made up by the course. This made-up team has what real teams often lack: the AI and the person get different mails wrong, and the confidence of the AI says when to trust it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To simulate a team of a person and an AI on a set of cases:

    1. For each case, take the AI's answer if its confidence is at least the threshold, and the person's answer otherwise.
    2. Count the right answers of the team, of the AI alone and of the person alone.
    3. If the team gets more right than both, that is synergy; if it only gets more right than the person, that is augmentation.
    4. Try other thresholds, and look for the range in which the team beats both.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The confidence of an AI on five mails, in percent: how sure it is of its answer. The loop prints each confidence, whether it is at least 80, and whether it is more than 80. Run the cell.
    """)
    return


@app.cell
def example_confidences():
    confidences = [95, 60, 80, 55, 85]

    for confidence in confidences:
        print(confidence, confidence >= 80, confidence > 80)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The two tests differ only at 80: `>=` counts 80 itself, and `>` does not. With a threshold of 80, the team takes the AI's answer at 95, 80 and 85, and the person's answer at 60 and 55. In Exercise 1, you write that test for any threshold. In Exercise 2, you write step 3 of the recipe.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_team():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Whose answer counts?

        `team_answer(ai, confidence, person, threshold)` gives the answer of the team on one mail. `ai` and `person` are the answers of the AI and the person: `"spam"` or `"ok"`. `confidence` is how sure the AI is, in percent, and `threshold` is the lowest confidence at which the team takes the AI's answer. The `if` should be `True` when the AI is sure enough; then the function gives `ai`, and otherwise `person`. Replace the `...`.

        The check calls `team_answer("spam", 90, "ok", 80)`, which should give `"spam"`. Then `team_answer("spam", 60, "ok", 80)`, which should give `"ok"`, and `team_answer("ok", 75, "spam", 70)`, which should give `"ok"`. Then cases right at the threshold.
        """),
        L.task("Take the AI's answer when it is sure enough, and the person's answer otherwise."),
    ])
    return


@app.cell(hide_code=True)
def exercise_team():
    box_team = L.code_box("team", lines=5)
    box_team
    return (box_team,)


@app.cell(hide_code=True)
def check_team(box_team):
    result_team = L.check("team", box_team.value)
    result_team
    return (result_team,)


@app.cell(hide_code=True)
def hints_team():
    L.hints(
        "team",
        [
            "`confidence` is how sure the AI is, and `threshold` is the line the team draws. `>=` asks whether the left value is at least as large as the right one, and `>` whether it is larger.",
            "Check by hand with `team_answer(\"spam\", 80, \"ok\", 80)`: the AI is exactly as sure as the threshold. The recipe says at least, so the check expects `\"spam\"`.",
            "`    if ___:`",
        ],
        why="`confidence >= threshold` is `True` from the threshold on, the threshold itself included. Then the team follows the AI, and below it, the person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Synergy or augmentation

        `kind(team, ai, person)` says what a team achieves. `team`, `ai` and `person` are how many of the 20 mails the team, the AI alone and the person alone get right. The first `if` should be `True` when the team gets more right than the AI, and more than the person: then the function gives `"synergy"`. Otherwise, it gives `"augmentation"` when the team only beats the person, and `"neither"` when it does not even do that. Replace the `...`.

        The check calls `kind(17, 14, 13)`, which should give `"synergy"`. Then `kind(15, 16, 13)`, which should give `"augmentation"`, and `kind(15, 13, 16)`, which should give `"neither"`. Then ties.
        """),
        L.task("Call it synergy only when the team beats both."),
    ])
    return


@app.cell(hide_code=True)
def exercise_kind():
    box_kind = L.code_box("kind", lines=7)
    box_kind
    return (box_kind,)


@app.cell(hide_code=True)
def check_kind(box_kind):
    result_kind = L.check("kind", box_kind.value)
    result_kind
    return (result_kind,)


@app.cell(hide_code=True)
def hints_kind():
    L.hints(
        "kind",
        [
            "`team`, `ai` and `person` are numbers, so `>` compares them. `and` joins two tests: the whole is `True` only when both are `True`.",
            "Check by hand with `kind(14, 14, 13)`: the team gets as many right as the AI, not more. So the first test should be `False`, and the check expects `\"augmentation\"`.",
            "`    if ___:`",
        ],
        why="`team > ai and team > person` is `True` only when the team beats both, so a tie with either of them is not synergy. That is synergy in the sense of Vaccaro, Almaatouq and Malone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A confidence that means nothing

    Use what you know about complementarity.
    """)
    return


@app.cell(hide_code=True)
def choice_which_signal():
    choice_which = L.choice(
        "which",
        question="In Exercise 1, the team took the AI's answer from a confidence of 80 on. Suppose the confidence of the AI meant nothing: it said 95 percent as often on its mistakes as on its right answers. What would happen to the team?",
        options={
            "same": "Nothing: the AI still gets 14 of 20 right",
            "better": "It would do better, since it would follow the AI more",
            "right": "It would lose its edge: whose answer it takes would be a guess",
            "always": "It would still beat both, since a team of two members that make different mistakes beats each of them alone, whatever it bases its choice on",
        },
        correct="right",
        why={
            "right": "Right: a team wins only when it knows whom to trust when. Bansal and others (2021) found that explanations from the AI did not help with that: they \"increased the chance that humans will accept the AI's recommendation, regardless of its correctness.\" What would you want to know about an AI before you take over its answers?",
            "same": "The AI alone stays at 14, but the team takes its answer where it claims to be sure, and that now says nothing about whether it is right. Which mails would the team hand to the AI?",
            "better": "Following the AI more often helps only when its confidence points at its right answers. What does the team lose without that?",
            "always": "Different mistakes are only half of it: the team also has to know, mail by mail, whom to follow. What does the confidence tell the team here?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Using AI tools with your eyes open](/course/open/start-using-ai-tools?lang=en), an assistant sounded just as sure when it was wrong; here, a team needed a confidence that does mean something. In [Beyond accuracy: precision and recall](/course/open/ml-confusion-matrix?lang=en), a threshold on the probability of spam traded recall for precision; here, a threshold on the confidence of the AI decided whose answer the team takes. In *Steering together: co-creation and shared control*, a person and a system act on the same thing at once, and you look at who can override whom.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_kind, result_team):
    L.wrap_up(result_team, result_kind, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
