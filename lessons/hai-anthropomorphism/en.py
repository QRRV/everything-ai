# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-anthropomorphism. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-anthropomorphism", "en")
    C = L.checks   # gap and honest, the made-up library chatbot, the three made-up coaches, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What users think the system does: mental models](/course/open/hai-mental-models?lang=en) and [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_stance():
    quick_stance = L.choice(
        "quick-stance",
        question="You predict the next move of a chess program by asking what it wants and what it believes about the board. Which of Dennett's three stances do you take?",
        options={
            "physical": "The physical stance",
            "design": "The design stance",
            "right": "The intentional stance",
            "none": "None of the three, since only a person can be predicted by beliefs and desires",
        },
        correct="right",
        why={
            "right": "Right: you treat the program as if it had beliefs and desires, and that predicts its move well, whether or not there is a mind behind it. Yet people often go further than a prediction: they are polite to a computer. Why would they?",
            "physical": "The physical stance predicts from the currents in the chip, not from what the program wants. Which stance uses beliefs and desires? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "design": "The design stance predicts from what the program was built to do, not from what it wants. Which stance uses beliefs and desires? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "none": "For Dennett, the stance works for a chess program as well, whether or not it has a mind. Which stance uses beliefs and desires? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
        },
    )
    quick_stance
    return (quick_stance,)


@app.cell(hide_code=True)
def quick_check_metaphor():
    quick_metaphor = L.choice(
        "quick-metaphor",
        question="Khadpe and colleagues (2020) described the same chatbot to people as a trained professional, a shrewd executive, a toddler or an inexperienced teenager. After using it, which people intended most to use it again?",
        options={
            "right": "Those told about a toddler or a teenager",
            "pro": "Those told about a professional or an executive",
            "same": "All four alike",
            "warm": "Those told about a professional or a toddler, the two warmest descriptions",
        },
        correct="right",
        why={
            "right": "Right: 4.25 on five steps against 3.42, for a chatbot that did the same each time. A description of a person shaped how people judged a program. What else makes people treat a machine as a person?",
            "pro": "The competent descriptions raised expectations that the chatbot did not meet. Which descriptions got the highest intention? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "same": "The chatbot did the same each time, yet the description changed how people judged it. Which descriptions got the highest intention? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "warm": "Warmth did not make the difference, but how much competence a description promised. Which descriptions got the highest intention? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_metaphor
    return (quick_metaphor,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many people say please and thank you to a voice assistant, and get angry at a printer as if it jammed on purpose. In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), you saw that the description of a chatbot changes how people judge it, and in [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en), that you can predict a system by treating it as if it had beliefs and desires. This lesson goes a step further: people respond to computers as social partners, without choosing to, and even when they know better. That matters for anyone who builds or tests an AI system. Ask people how good a chatbot is, and the answer depends on who asks. Let a computer praise its users, and they like it more, whether or not the praise was earned. You compute both effects.

    **An everyday example.** When a laptop freezes just before a deadline, many people say that it is "doing this on purpose". Nobody believes that the laptop wants anything, yet the words come by themselves. The less you understand why something happens, the easier it is to give it a will.
    """)
    return


@app.cell(hide_code=True)
def predict_polite():
    guess_polite = L.guess(
        "polite-computer",
        question="Nass, Moon and Carney (1999) let 30 people do a task with a computer, and then asked them to rate how well the computer had done. Some rated it on that same computer, others on another computer just like it, and others on paper. Where did the computer get the most positive ratings? Answer before you read on.",
        options={
            "other": "On the other computer",
            "paper": "On paper",
            "right": "On the same computer",
            "none": "Nowhere higher, since a computer has no feelings to spare",
        },
        reveal="**On the same computer.** The authors write that \"same-computer participants evaluated the computer more positively and more homogeneously\" \"than did either paper-and-pencil or different-computer participants\". Between people, this is politeness: when someone asks you how they did, you answer more kindly, and with less variation, than when someone else asks. Another computer just like the first got answers like those on paper, so the screen and the keyboard did not cause it. A second study, with 30 other people and computers that spoke, found the same.",
    )
    guess_polite
    return (guess_polite,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Seeing a person.** **Anthropomorphism** is seeing human qualities, such as feelings, intentions or understanding, in something that is not human, such as a chatbot or a robot. Epley, Waytz and Cacioppo (2007) put it this way: "Anthropomorphism describes the tendency to imbue the real or imagined behavior of nonhuman agents with humanlike characteristics, motivations, intentions, or emotions." It takes very little. Heider and Simmel (1944) showed 34 students a short film of moving geometric shapes, and asked them to "write down what happened in the picture." One student described shapes. The 33 others described living beings, in most cases people.
        """),
        mo.md(r"""
        **The media equation.** In 1996, Byron Reeves and Clifford Nass brought years of experiments together in a book, *The Media Equation*. The **media equation** is the finding that people treat computers, television and other media as they treat real people and places: socially and naturally, without meaning to. The book sums it up in four words, "media equal real life", and writes that "individuals' interactions with computers, television, and new media are fundamentally social and natural".
        """),
        mo.md(r"""
        **Computers are social actors.** How do you test such a claim? Take a rule of how people treat each other, put a computer in the place of one person, and see whether the rule still holds. **CASA** is short for computers are social actors: a way of doing research in which a study of how people treat each other is run again with a computer in the place of one of them, to test whether people apply the same social rules to computers. Nass, Steuer and Tauber (1994) reported: "Five experiments provide evidence that individuals' interactions with computers are fundamentally social." Politeness was one rule, as in the guess. Praise was another: people found praise of a tutor program more friendly when a second computer gave it than when the tutor praised itself, as with a person who praises their own work. The computers needed no face and no name: text on a screen, or a voice, was enough, and "Computer self-reference using 'I' is not essential to generating this response." Yet "subjects indicated in debriefing that norms of politeness do not apply to interactions with computers". Nass and Moon (2000) concluded that "individuals mindlessly apply social rules and expectations to computers."
        """),
        mo.md(r"""
        **Flattery.** Fogg and Nass (1997) let 41 students play 12 rounds of a guessing game, the Animal Game, with a computer that commented on their work. One group was told that the computer compared their work with that of hundreds of earlier players. A second group was told that its comments "would be noncontingent; they would have nothing to do with their actual performance." Both groups got the same praise, and a third group only read "Begin next round". The flattered students felt as good as those who believed the praise, rated the computer's own performance just as high, 4.4 in both groups against 2.5 without praise, and liked it more. The authors write: "Flattery works as well as sincere praise, probably because positive feedback (unlike negative feedback) is usually accepted without scrutiny."
        """),
        mo.md(r"""
        **Three factors.** Why do people do this? Epley, Waytz and Cacioppo name three factors. The first is what we know about people: "the accessibility and applicability of anthropocentric knowledge (elicited agent knowledge)". We explain what we do not know with what we know best, ourselves. The second is the wish to understand: "the motivation to explain and understand the behavior of other agents (effectance motivation)". In a later study by Waytz and others (2010), "participants anthropomorphized the unpredictable gadgets." The third is the wish for contact: "the desire for social contact and affiliation (sociality motivation)". Epley and others (2008) found that people who feel lonely see more of a mind in animals and gadgets.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Chatbots.** A chatbot that writes fluent sentences gives all three factors something to work with. Joseph Weizenbaum, who wrote the chatbot ELIZA in 1966, looked back in 1976: "What I had not realized is that extremely short exposures to a relatively simple computer program could induce powerful delusional thinking in quite normal people." Believing that a chatbot understands you because it answers fluently is called the ELIZA effect. Colombatto and Fleming (2024) asked 300 people in the United States about ChatGPT, and "the majority (67%) attributed some possibility of phenomenal consciousness" to it; the more often people used ChatGPT, the more they did. In its system card of GPT-4o, in 2024, OpenAI reported that testers wrote things such as "This is our last day together." OpenAI wrote that this risk "may be heightened by the audio capabilities of GPT-4o, which facilitate more human-like interactions", and that people "might form social relationships with the AI, reducing their need for human interaction".
        """),
        mo.md(r"""
        **What it means for measuring.** If people are polite to the computer that asks, a chatbot that asks for its own rating gets kinder answers than a form that comes later. And if flattery works as well as sincere praise, a chatbot that praises everything is liked for it, while its praise tells the user nothing. In Exercise 1, `gap(answers)` computes the gap between the mean rating in the chat and the mean rating by mail, and in Exercise 2, `honest(rounds, bar)` computes how often a coach's praise is honest.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **anthropomorphism** | an-thruh-puh-MOR-fiz-um | seeing human qualities, such as feelings, intentions or understanding, in something that is not human, such as a chatbot or a robot | — |
        | **media equation** | MEE-dee-uh ih-KWAY-zhun | the finding that people treat computers, television and other media as they treat real people and places: socially and naturally, without meaning to | — |
        | **CASA** | KAH-suh | short for computers are social actors: a way of doing research in which a study of how people treat each other is run again with a computer in the place of one of them, to test whether people apply the same social rules to computers | `gap(answers)` |
        """),
        L.watch_out("The library chatbot with its 22 ratings, the quiz with its three coaches, the six answers of the worked example and the student of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 41 students of the flattery study, and the 67% of 300 people in the United States."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out whether people treat a system as a person:

    1. Take a rule of how people treat each other, such as: people are kinder about someone's work when that someone asks them.
    2. Run the study again with the system in the place of one person, and keep everything else the same.
    3. Compare the groups by their means: each total divided by the size of its own group.
    4. If the rule still holds, people apply it to the system, even if they say that they would not.

    When you measure a system yourself, keep the rule in mind: ask for ratings away from the system, and give praise only where it was earned.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Six made-up answers about a chatbot: each answer is a list with a rating from 1 to 7 and the place where it was given, in the chat itself or by mail. The `for` loop goes through both places. The list comprehension keeps the ratings of one place in `ratings`, and `sum(ratings) / len(ratings)` is their mean. Run the cell.
    """)
    return


@app.cell
def example_places():
    answers = [[6, "chat"], [4, "mail"], [7, "chat"], [5, "mail"], [5, "chat"], [3, "mail"]]
    for place in ["chat", "mail"]:
        ratings = [r for r, where in answers if where == place]
        print(place, ratings, sum(ratings) / len(ratings))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In the chat, the mean is 6.0, and by mail 4.0: a gap of 2 points on a scale from 1 to 7. Six answers are far too few to conclude anything, and a gap between two groups only means something when the groups were split by chance. In Exercise 1, you write that gap for any list of answers, and in Exercise 2, you count how often a coach's praise is honest.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The gap between chat and mail

        `gap(answers)` gives the gap between the mean rating in the chat and the mean rating by mail. `answers` is a list of answers, and each answer is a list of a rating `r` from 1 to 7 and `where` it was given: `"chat"`, `"mail"` or another place. The first list comprehension keeps the ratings given in the chat in `chat`, and the second one those given by mail in `mail`. Replace the `...` with the mean of `chat` minus the mean of `mail`.

        The check calls `gap([[6, "chat"], [4, "mail"]])`, which should give `2.0`. Then `gap([[7, "chat"], [5, "chat"], [6, "mail"], [4, "mail"]])`, which should give `1.0`, and `gap([[3, "chat"], [3, "mail"], [5, "chat"], [5, "mail"]])`, which should give `0.0`. Then more cases, with the 22 answers of the library chatbot of the picture among them.
        """),
        L.task("Subtract the mean of the ratings by mail from the mean of the ratings in the chat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=5)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`chat` and `mail` hold the ratings of each place, and `return` gives the result back. `sum` adds up the numbers of a list, and `len` counts them.",
            "Check by hand with `gap([[7, \"chat\"], [1, \"mail\"], [1, \"mail\"], [1, \"mail\"]])`: the mean in the chat is 7, and the mean by mail is 1. So the check expects `6.0`.",
            "`    return ___`",
        ],
        why="`sum(chat) / len(chat) - sum(mail) / len(mail)` divides each total by the size of its own group. `(sum(chat) - sum(mail)) / len(chat)` gives the same only when both groups are equally large: for the library chatbot, with 12 answers in the chat and 10 by mail, it gives 1.5 instead of 0.7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_honest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Honest praise

        `honest(rounds, bar)` gives the share of rounds in which a coach's feedback is honest. `rounds` is a list of rounds, and each round is a list of the `score` of that round and whether the coach `praised` it, `True` or `False`. The feedback of a round is honest when the coach praises a score that reaches `bar`, and does not praise a lower score. `count` starts at 0 and counts the honest rounds, and `count / len(rounds)` gives their share. Replace the `...` with when the feedback of one round is honest.

        The check calls `honest([[8, True], [3, False]], 6)`, which should give `1.0`. Then `honest([[8, True], [3, True]], 6)`, which should give `0.5`, and `honest([[9, True], [7, True], [2, False], [4, True]], 6)`, which should give `0.75`. Then more cases, with the three coaches of the picture among them.
        """),
        L.task("Count a round when the praise and whether the score reaches the bar agree."),
    ])
    return


@app.cell(hide_code=True)
def exercise_honest():
    box_honest = L.code_box("honest", lines=7)
    box_honest
    return (box_honest,)


@app.cell(hide_code=True)
def check_honest(box_honest):
    result_honest = L.check("honest", box_honest.value)
    result_honest
    return (result_honest,)


@app.cell(hide_code=True)
def hints_honest():
    L.hints(
        "honest",
        [
            "`praised` is `True` or `False`, and so is `score >= bar`: whether `score` reaches `bar`. `==` compares two values, also two of `True` and `False`, and the line under the `if` runs when its condition is `True`.",
            "Check by hand with `honest([[6, True], [5, False]], 6)`: a score of 6 reaches a bar of 6 and gets praise, and a score of 5 does not and gets none. Both rounds are honest, so the check expects `1.0`.",
            "`        if ___:`",
        ],
        why="`praised == (score >= bar)` holds when praise goes with a score that reaches the bar, and when no praise goes with a lower score. `praised == (score > bar)` misses a score of exactly 6: coach A's praise in round 7 then counts as dishonest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A mind in a chatbot

    Use what you read about the three factors.
    """)
    return


@app.cell(hide_code=True)
def choice_which_factor():
    choice_which = L.choice(
        "which",
        question="A made-up student moves to a new city alone. After a month, the student chats with a chatbot every evening, and feels understood by it as by a friend. Which of the three factors fits best?",
        options={
            "know": "What we know about people",
            "understand": "The wish to understand",
            "right": "The wish for contact with others",
            "stance": "None of them, since the student takes the design stance toward the chatbot",
        },
        correct="right",
        why={
            "right": "Right: the student lacks contact with others, and by Epley and colleagues, people who lack social connection see a mind more easily: lonely people saw more of a mind in animals and gadgets. What should a chatbot like this one say about itself?",
            "know": "What we know about people plays a part for everyone, but it does not explain why this student sees more of a mind now than before the move. What changed?",
            "understand": "The wish to understand is strongest when a machine is hard to predict, like a laptop that freezes. What changed for the student?",
            "stance": "The design stance predicts the chatbot from what it was built to do, and feeling understood is more than a prediction. What changed for the student?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), you saw that a description of a chatbot changes how people judge it, and in [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en), you predicted a system as if it had beliefs and desires. Here, you saw that people go further without choosing to: they treat a computer as a social partner. By your `gap`, the made-up library chatbot gets 0.7 more in the chat than by mail, and by your `honest`, coach B, who praises every round, is honest in only 5 of the 10 rounds, no more than coach C, who never praises. In *What is an emotion? Basic emotions, dimensions and construction*, you look at what an emotion is, before a machine tries to recognize one.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_gap, result_honest):
    L.wrap_up(result_gap, result_honest, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
