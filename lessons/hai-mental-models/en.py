# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-mental-models. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-mental-models", "en")
    C = L.checks   # error_rate and earnings, the made-up objects, users and game, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_score():
    quick_score = L.choice(
        "quick-score",
        question="A person rates four statements about how useful a system is, on seven steps, with 6, 5, 7 and 6. On the same steps as the answers, what is the score of this person for usefulness?",
        options={
            "high": "7, since the highest answer shows how useful the person finds the system at best",
            "right": "6, the mean of the four answers",
            "low": "5, the lowest answer",
            "middle": "4, the middle of the seven steps",
        },
        correct="right",
        why={
            "right": "Right: the mean of 6, 5, 7 and 6 is 24 / 4 = 6, on the same steps as the answers, so that one statement that someone reads differently weighs less. In this lesson, the question is not what people think a system does for them, but what they think it does.",
            "high": "The highest answer leans on one statement only; a scale score uses all four, so that one statement read differently weighs less. What do the four give together? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
            "low": "The lowest answer leans on one statement only. What do you get when you take all four together, on the same steps? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
            "middle": "4 is the middle of the steps, whatever the person answered. What do the answers of this person give together? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
        },
    )
    quick_score
    return (quick_score,)


@app.cell(hide_code=True)
def quick_check_conditions():
    quick_conditions = L.choice(
        "quick-conditions",
        question="In UTAUT, the gain people expect, the effort they expect and what important others think act on the intention to use a system. What do facilitating conditions, such as a help desk, act on?",
        options={
            "right": "On use itself, not on the intention",
            "useful": "On how useful people find the system",
            "intention": "On the intention to use it",
            "easy": "On how easy the system is to use, since with help at hand, every step takes less effort",
        },
        correct="right",
        why={
            "right": "Right: help at hand does not make people want a system more, but it makes it easier to keep using it. A help desk explains how a system works; in this lesson, you look at what people believe about that without anyone to ask.",
            "useful": "A help desk does not change what a system does for the work. Where do facilitating conditions point in the picture of UTAUT? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
            "intention": "The gain, the effort and what others think act on the intention; facilitating conditions skip it. What do they point to instead? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
            "easy": "Ease of use is the effort people expect, one of the three things that act on the intention. Where do facilitating conditions point? See [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en).",
        },
    )
    quick_conditions
    return (quick_conditions,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    When a system does something unexpected, people explain it with what they believe about how the system works. Motahhare Eslami and colleagues (2015) talked with 40 Facebook users about their News Feed, which shows only part of what friends post, chosen by an algorithm. "Surprisingly, more than half of the participants (62.5%) were not aware of the News Feed curation algorithm's existence at all." When posts of friends were missing, participants often thought that the friends had chosen to leave them out, not that an algorithm had. A wrong picture of the system led to wrong conclusions about people. Todd Kulesza and colleagues (2012) let 62 people use a music recommender for five days, and gave half of them a tutorial on how it picks songs. The participants "who most improved their mental models during the study were significantly more likely to make the recommender operate to their satisfaction." In [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en), you measured what people believe a system does for them. Here, the question is what they believe about how it works, and what that belief does to the way they use it.

    **An everyday example.** You come home to a cold house and turn the thermostat up high, to 28 degrees, so that the house warms up faster. With a thermostat that switches the heating on and off, the heating runs at the same rate whatever the setting, so the house does not warm up faster; it only goes on heating for longer. Willett Kempton (1986) called the belief behind it the valve theory: the thermostat as a tap, where a higher setting lets more heat through. In a study in Wales, 62% of the people in 38 houses said that a cold house warms up quicker with the thermostat turned up full, and Kempton estimated that 25% to 50% of people in the United States use at least part of the valve theory. Yet the valve theory also predicts something right: "More fuel is consumed at higher settings than at lower ones." A mental model can be wrong and still be useful.
    """)
    return


@app.cell(hide_code=True)
def predict_metaphor():
    guess_metaphor = L.guess(
        "metaphor",
        question="Pranav Khadpe and colleagues (2020) let 140 people plan a trip with a chatbot. Behind the chatbot, people typed the answers, without knowing what the user had been told about it. Only the description changed: the chatbot was modeled after a \"trained professional travel assistant\", a \"shrewd travel executive\", a \"toddler\" or an \"inexperienced teenager\". Afterwards, people rated on five steps how strongly they intended to use it. Which descriptions got the highest intention? Answer before you read on.",
        options={
            "professional": "The trained professional and the executive, since people rely more on a competent helper",
            "same": "All about the same, since the chatbot behaved the same",
            "right": "The toddler and the teenager, the descriptions that promise little",
            "warm": "The trained professional and the toddler, the two warm descriptions",
        },
        reveal="**The toddler and the teenager.** With a description that signals little competence, the intention to adopt was 4.25 on five steps; with one that signals a lot, 3.42. The chatbot did the same in both cases. The study points to what people expected beforehand: a \"trained professional\" that books a trip like any helper disappoints, and a \"toddler\" that does the same surprises. The authors conclude that \"projecting competence may help attract new users, but those users may discard the agent unless it can quickly correct with a lower competence metaphor.\" In a third study, where people saw only the description, the competent ones did attract them most.",
    )
    guess_metaphor
    return (guess_metaphor,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A model in the head.** Donald Norman (1983) watched people work with calculators and other devices, and wrote that people form "internal, mental models of themselves and of the things with which they are interacting." These models "need not be technically accurate (and usually are not), but they must be functional." They are incomplete, and similar devices get mixed up: one calculator user always pressed the clear button several times before each new problem. In the words of Norman (2013): "Mental models, as the name implies, are the conceptual models in people's minds that represent their understanding of how things work." That is a **mental model**: the explanation that a person carries in mind of how a system works, built from what the person has seen of it; it lets the person predict what the system will do, and it is often incomplete or wrong in places.

        **Two gulfs.** Edwin Hutchins, James Hollan and Donald Norman (1985) described two gulfs between what a person wants and the system: "the gulf of execution and the gulf of evaluation". To cross the first, the person works out how to make the system do it; to cross the second, the person works out what the system did, and whether that is what the person wanted. "The gulf of execution is bridged by making the commands and mechanisms of the system match the thoughts and goals of the user." With an AI system, both gulfs can be wide: a prompt is a guess at the words that make the system do the job, and an answer that reads well does not show whether it is right. That is the **gulf of execution**: the distance between what a person wants to do and the actions a system offers for it; the wider it is, the harder it is to work out how to make the system do it.

        **Three models.** "A conceptual model is an explanation, usually highly simplified, of how something works," Norman (2013) writes. The designer has one in mind, and the user builds a mental model, but the two never talk: "because designers cannot communicate directly with users, the entire burden of communication is on the system image". The system image is the system itself, with its screen and its instructions. A designer often picks a metaphor. The Xerox Star, from 1981, opened on a desktop, with "an analogy with real offices to make the system easy to learn." Files, folders and icons on a screen still help people form a model of documents in a computer, though the computer itself holds no folders at all. Many AI assistants use another metaphor: a chat partner who answers. Each metaphor brings expectations: a desktop does not lose a document, and a chat partner understands what you mean. That is a **conceptual model**: a simplified explanation of how a system works, which a designer chooses and shows through the system, often with a metaphor, such as a desktop with folders.

        **A mental model of an AI.** For an AI system, the most useful part of a mental model is often not how it works inside, but where it goes wrong. Gagan Bansal and colleagues (2019) built a game in which people label objects together with an AI, called Marvin, that is right on 80% of them. Accepting a right answer earns 4 cents, accepting a wrong one costs 16 cents, and doing the work by hand earns nothing. Accepting every answer then earns 0.8 × 4 − 0.2 × 16 = 0 cents per object: all that a player earns comes from knowing when to do the work by hand. In the study, people "find it easier to create such mental models when the system's error boundary is simple and deterministic": when the AI is wrong on a group of objects that people can recognize, such as hollow squares. The more features it took to describe where the AI goes wrong, the less the teams earned.

        The picture shows the gulfs and the three models.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In the gulfs, one arrow goes from what you want to the system, and one comes back. In the three models, the designer and the user never meet: what the user knows of the designer's model comes through the system image.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **mental model** | MEN-tul MOD-ul | the explanation that a person carries in mind of how a system works, built from what the person has seen of it; it lets the person predict what the system will do, and it is often incomplete or wrong in places | `trust` |
        | **gulf of execution** | GULF uv ek-suh-KYOO-shun | the distance between what a person wants to do and the actions a system offers for it; the wider it is, the harder it is to work out how to make the system do it | — |
        | **conceptual model** | kun-SEP-choo-ul MOD-ul | a simplified explanation of how a system works, which a designer chooses and shows through the system, often with a metaphor, such as a desktop with folders | — |
        """),
        L.watch_out("The 20 objects, the AI's answers and the four users in the pictures are made up by the course. In the game, the AI is wrong on a group that a user can see at a glance; in a real AI system, the places where it goes wrong are often much harder to describe."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To help people build a mental model that works with an AI system:

    1. Find out where the system goes wrong, and how often, for example for each kind of input.
    2. Describe those places in features a user can see, such as the kind of question or the kind of image, as simply as the errors allow.
    3. Choose a conceptual model and a description that promise what the system does, and no more: a metaphor that promises too much ends in disappointment.
    4. Show it through the system image: on the screen, in examples and in the first uses, since not everyone reads the instructions.
    5. Measure what the choices of users earn or cost, not only how often they accept an answer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    In the game of Bansal and colleagues, a player who accepts every answer earns nothing. Take five objects, where the AI is right on the first four and wrong on the last. Accepting all five earns 4 cents four times and costs 16 cents once. `right[:4]` takes the first four objects only. Run the cell.
    """)
    return


@app.cell
def example_game():
    import numpy as np

    right = np.array([1, 1, 1, 1, 0])
    print(4 * right.sum() - 16 * (5 - right.sum()))
    print(4 * right[:4].sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Accepting all five gives 0 cents: the four right answers earn 16 cents, and the one wrong answer costs those 16 cents again. A player who knows that the AI is wrong on the last object does that one by hand and earns 16 cents, without being any better at the task itself. In Exercise 1, you find where an AI goes wrong, for each kind of object. In Exercise 2, you work out what four users with four different mental models earn.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_error_rate():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Where does the AI go wrong?

        `error_rate(right, where)` gives how often the AI is wrong among the objects of a group. `right` has a 1 for each object where the AI is right and a 0 where it is wrong; `where` has `True` for each object in the group, such as the hollow squares, and `False` for the others. After `import numpy as np`, `np.array` turns them into the arrays `r` and `w`. An array of `True` and `False` between square brackets keeps the values where it is `True`: `np.array([5, 6, 7])[np.array([True, False, True])]` gives `array([5, 7])`. Replace the `...`.

        The check calls `error_rate([1, 1, 0, 1], [True, True, True, True])`, which should give `0.25`. Then `error_rate([1, 1, 0, 1], [True, True, False, True])`, which should give `0.0`, since the AI is wrong only outside the group, and `error_rate([1, 0, 1, 1, 0], [True, True, True, True, True])`, which should give `0.4`. Then groups that hold only some of the objects.
        """),
        L.task("Give the share of wrong answers among the objects of the group."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error_rate():
    box_error_rate = L.code_box("error_rate", lines=8)
    box_error_rate
    return (box_error_rate,)


@app.cell(hide_code=True)
def check_error_rate(box_error_rate):
    result_error_rate = L.check("error_rate", box_error_rate.value)
    result_error_rate
    return (result_error_rate,)


@app.cell(hide_code=True)
def hints_error_rate():
    L.hints(
        "error_rate",
        [
            "`r` has a 1 where the AI is right, and `r[w]` keeps the values of the objects in the group. The `mean` of ones and zeros is the share of ones. Which share do you want, and how do you get it from the share of ones?",
            "Check by hand with `error_rate([0, 1, 1, 1], [True, True, True, False])`: the group is the first three objects, with a 0, a 1 and a 1, so the AI is wrong on 1 of the 3. So the check expects `0.3333`.",
            "`    return ___`",
        ],
        why="`1 - r[w].mean()` takes the share of ones in the group, how often the AI is right there, and takes it from 1. `(1 - r[w]).mean()` gives the same: first a 1 for each wrong answer, then the mean. `(1 - r[w]).sum() / len(r)` divides by all the objects, not by those in the group, so it gives the right share only when the group holds every object, or when the AI makes no mistakes in it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_earnings():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What a mental model earns

        `earnings(trust, right, reward, penalty)` gives what a user earns per object in the game. `trust` has a 1 for each object where the user accepts the answer of the AI, and a 0 where the user does the work by hand; `right` has a 1 where the AI is right and a 0 where it is wrong. After `import numpy as np`, `np.array` turns them into the arrays `t` and `r`. `cents` should hold, for each object, what accepting the answer would earn: `reward` where the AI is right, and minus `penalty` where it is wrong. Then `cents * t` keeps that only where the user accepts, and `.mean()` gives the mean per object, with 0 for the work by hand. Replace the `...`.

        The check calls `earnings([1, 1, 1, 1, 1], [1, 1, 1, 1, 0], 4, 16)`, which should give `0.0`: the player of the worked example. Then `earnings([1, 1, 1, 1, 0], [1, 1, 1, 1, 0], 4, 16)`, which should give `3.2`, and `earnings([1, 0, 1, 1], [0, 0, 1, 1], 4, 16)`, which should give `-2.0`. Then other rewards and penalties.
        """),
        L.task("Give what accepting each object would earn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earnings():
    box_earnings = L.code_box("earnings", lines=9)
    box_earnings
    return (box_earnings,)


@app.cell(hide_code=True)
def check_earnings(box_earnings):
    result_earnings = L.check("earnings", box_earnings.value)
    result_earnings
    return (result_earnings,)


@app.cell(hide_code=True)
def hints_earnings():
    L.hints(
        "earnings",
        [
            "`r` is 1 where the AI is right and 0 where it is wrong, so `1 - r` is 1 where it is wrong. `reward * r` gives `reward` for each right answer and 0 for the others. What gives `penalty` for each wrong answer, and how do the two come together in `cents`?",
            "Check by hand with `earnings([1, 1, 0], [1, 0, 0], 4, 16)`: the user accepts the first two objects. The first answer is right and earns 4 cents, the second is wrong and costs 16, and the third object is done by hand. That is −12 cents over 3 objects. So the check expects `-4.0`.",
            "`    cents = ___`",
        ],
        why="`reward * r - penalty * (1 - r)` gives `reward` where `r` is 1 and minus `penalty` where `r` is 0, and `cents * t` keeps that only for the objects the user accepts. `(reward + penalty) * r - penalty` gives the same: `reward` for a right answer, and minus `penalty` for a wrong one. `4 * r - 16 * (1 - r)` gives the same in this game, but not with another reward or penalty.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A model for a new system

    Use what the pictures of Exercises 1 and 2 showed, and the guess at the start.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A hospital starts a chatbot that answers questions from staff about the rules of the hospital. In tests, it is right on most questions, but often wrong on questions about rules that changed in the last month. What helps the staff most to work well with it?",
        options={
            "expert": "Presenting it as an expert that knows every rule of the hospital",
            "score": "A score on the screen of how often it is right overall",
            "right": "Telling the staff, on the screen, that answers about recent changes need a check",
            "wait": "Nothing: staff build their own mental model after a few weeks of use, and a message on the screen only gets in the way",
        },
        correct="right",
        why={
            "right": "Right: in the game, the gain came from knowing where the AI goes wrong, and the hollow squares were easy to spot. Recent changes are such a group: staff can see from the question whether it is about one. What would the staff do with those answers?",
            "expert": "A description that promises expertise raises expectations that the chatbot does not meet, as with the \"trained professional\" in the guess, and it says nothing about where the chatbot goes wrong. What would help the staff know when to check?",
            "score": "A score for the whole system is like the bar for all 20 objects in Exercise 1: 0.2 wrong overall, while it was 0.75 for the hollow squares. What does the score not tell the staff?",
            "wait": "Mental models do grow with use, but in the game, people found it hard when the errors were hard to describe, and every wrong answer accepted costs more than a check. What could the system image tell the staff from the start?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Will people use it? Technology acceptance](/course/open/hai-technology-acceptance?lang=en), you measured what people believe a system does for them. A mental model is what they believe about how it works, and it decides what they do: what they ask, what they check and what they accept. A designer shapes it only through the system image, often with a metaphor, and a metaphor that promises too much ends in disappointment. For an AI system, the most useful mental model is a map of where it goes wrong: in the game, an AI that is right 80% of the time earned nothing without that map. As in *Trust and reliance: when to rely on a system*, what counts is accepting the right answers and not the wrong ones. In *Levels of automation, and why one axis is not enough*, you look at how much a system should do by itself, and how much is left to the person.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_earnings, result_error_rate):
    L.wrap_up(result_error_rate, result_earnings, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
