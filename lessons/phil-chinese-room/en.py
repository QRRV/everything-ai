# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-chinese-room. Route: course/route/lessen/mens.yaml. Checks, the rule book and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-chinese-room", "en")
    C = L.checks   # the lesson's rule book, the speaker and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en), and one about [Dictionaries](/course/open/py-dicts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_imitation():
    quick_imitation = L.choice(
        "quick-imitation",
        question="In a contest, the judges picked right in 62 of 100 rounds after five minutes of questioning. What does that say about Turing's prediction?",
        options={
            "think": "It shows that the machine thinks",
            "right": "The machine reaches Turing's bar, since 0.62 is below 0.7",
            "guess": "The judges were guessing, since 0.62 is close to 0.5",
            "fails": "The machine fails, since the judges picked right more often than they were fooled",
        },
        correct="right",
        why={
            "right": "Turing predicted that after five minutes, an average interrogator would pick right no more than 70 percent of the time, and 0.62 is below that bar. Whether such a machine understands anything is the question of this lesson.",
            "think": "Turing put the question whether machines think aside and counted a game instead: the count says how often the judges were fooled. Where does 0.62 lie next to Turing's bar of 0.7? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "guess": "Guessing gives 0.5, and 0.62 is above it, so the judges caught the machine more often than chance. Turing's prediction is about 0.7: where does 0.62 lie? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
            "fails": "Turing did not ask the machine to fool the judges in most rounds: an average interrogator should pick right no more than 70 percent of the time. Where does 0.62 lie? See [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en).",
        },
    )
    quick_imitation
    return (quick_imitation,)


@app.cell(hide_code=True)
def quick_check_dicts():
    quick_dicts = L.choice(
        "quick-dicts",
        question="`book = {\"你好\": \"hello\", \"谢谢\": \"thank you\"}`. What does `book[\"谢谢\"]` give?",
        options={
            "key": "`\"谢谢\"`, the key itself",
            "error": "An error, since keys cannot be Chinese characters",
            "right": "`\"thank you\"`, the value under that key",
            "first": "`\"hello\"`, the first value",
        },
        correct="right",
        why={
            "right": "Square brackets with a key give the value under that key: `\"thank you\"`. In this lesson, a dictionary like this is the rule book of a room that answers in Chinese.",
            "key": "The key is what you look up with; the brackets give what is stored under it. Which value is stored under `\"谢谢\"`? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "error": "Any text can be a key, in any script. What does Python find under `\"谢谢\"`? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "first": "A lookup does not go by place: `book[\"谢谢\"]` finds the key `\"谢谢\"`, wherever it is. Which value is next to it? See [Dictionaries](/course/open/py-dicts?lang=en).",
        },
    )
    quick_dicts
    return (quick_dicts,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Chatbots answer questions in many languages, and their answers often read as if they were written by someone who understood the question. Do they understand? In 1980, John Searle argued that a computer cannot understand anything only by running a program, however good its answers. The argument, the Chinese Room, is among the most debated in the philosophy of AI. In this lesson, you build such a room yourself.

    **An everyday example.** With a phrase book on a trip abroad, you can find the sentence that answers a waiter's question and read it aloud, and the waiter may well understand you. You still do not speak the language: you matched shapes on a page. Searle's thought experiment makes this into an argument about computers.
    """)
    return


@app.cell(hide_code=True)
def predict_person():
    guess_person = L.guess(
        "person",
        question="Searle imagined a person who reads no Chinese, locked in a room with a rule book in English. Questions in Chinese come in under the door; the rule book says which characters to pass back, and from outside, the answers cannot be told from those of a Chinese speaker. What did Searle conclude about the person?",
        options={
            "understands": "The person understands Chinese, since nobody outside can tell the answers apart",
            "learns": "After enough questions, the person learns Chinese",
            "right": "The person does not understand Chinese, however good the answers",
            "unknown": "Nobody can know what the person understands",
        },
        reveal="**The person does not understand Chinese, however good the answers.** The person follows rules about the shapes of the characters, and what the characters mean never comes into the room. A computer that runs a program does the same, Searle argued: it follows rules for symbols. So if the person does not understand Chinese, running the program is not enough for the computer to understand it either.",
    )
    guess_person
    return (guess_person,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The room.** In 1980, John Searle published the paper "Minds, Brains, and Programs" in the journal "Behavioral and Brain Sciences", together with comments from 27 researchers and Searle's replies to them. In the paper, Searle imagines being locked in a room with batches of Chinese writing and a book of rules in English. Searle understands nothing of Chinese. Chinese characters are slipped under the door; the rules only say which characters to pass back for which characters, and by following them, Searle sends out answers in Chinese. Suppose the rules are so good that the answers are "absolutely indistinguishable from those of Chinese speakers". People outside then think that a Chinese speaker sits in the room. Yet the person inside still understands no Chinese.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Strong and weak AI.** Searle aimed the argument at a claim that Searle called strong AI: that "the appropriately programmed computer really is a mind", one that "can be literally said to understand". Searle had no quarrel with weak AI: the view that computers are useful tools for studying the mind, "merely useful in psychology, linguistics, and other areas". A computer that runs a program does what the person in the room does: it follows rules for symbols. If the person does not understand Chinese by following the rules, then a computer does not understand by running the program either.

        **Shape and meaning.** Searle later put the point in one line: "Syntax by itself is neither constitutive of nor sufficient for semantics." Syntax is the shape and the order of symbols: what rules can look at. Semantics is what the symbols mean. In the room, only the shapes count, and the meanings never come in. The room would pass a Turing test in Chinese, so by Searle's argument, passing such a test is not enough for understanding.

        **Six replies.** The paper already answered six replies to the argument:

        | Reply | In short | Searle's answer |
        |---|---|---|
        | The systems reply | the person does not understand, but the system as a whole does: the person with the rule book and the papers | let the person learn the rule book by heart and do all the work in the head: then nothing is in the system that is not in the person, and still no Chinese is understood |
        | The robot reply | put the program in a robot that sees, moves and acts in the world | a camera and motors only add symbols going in and out; inside, the rules still only deal with symbols |
        | The brain simulator reply | let the program copy, step by step, how the neurons in a Chinese speaker's brain fire | Searle pictured such a copy made of water pipes and valves: the pipes do not understand Chinese either |
        | The combination reply | a robot, with a brain-simulating program, taken as one system | three replies that each fail do not add up: "zero times three is naught" |
        | The other minds reply | we only know that other people understand from what they do, so the same goes for computers | the question is not how we know that others understand, but what we claim about them when we say they do |
        | The many mansions reply | one day, machines may be built with whatever it takes to understand | perhaps, but then the claim stops being about programs, and that "trivializes the project of Strong AI" |

        **Still open.** The argument did not end the debate. Pat Hayes once "defined Cognitive Science as the ongoing research project of refuting Searle's argument." The Internet Encyclopedia of Philosophy says that the debate "has proven inconclusive". Critics still defend the systems reply, and others still side with Searle.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Chinese Room** | chy-NEEZ room | John Searle's thought experiment of 1980: a person who knows no Chinese answers Chinese questions perfectly by following a rule book, so running a program cannot by itself be enough for understanding | `C.room(C.RULEBOOK, C.UNKNOWN)` |
        | **strong AI** | strong A-I | the claim that a computer running the right program would really have a mind and really understand, instead of only acting as if it does | |
        | **weak AI** | weak A-I | the claim that computers can simulate thinking and are useful tools for studying the mind, without saying that they really think | |
        """),
        L.watch_out("Searle's rule book stands for any program, however complex. A table that looks up each question is the simplest form of a program: this lesson's room. The argument is meant to hold for every program, because every program follows rules for symbols."),
        L.watch_out("Popular texts sometimes use strong AI for a machine that can do everything a person can, and weak AI for a machine made for a few tasks. In this course, strong and weak AI are Searle's claims about minds."),
        L.watch_out("The rule book, the speaker's answers and their meanings in this lesson are made up by the course, in plain Mandarin."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Run the thought experiment:

    1. Take a program that answers questions: here, a rule book that pairs each question with an answer.
    2. Put a person in its place who follows the rules by hand, without knowing the language.
    3. Compare the answers with those of a speaker of the language: as long as they agree, nobody outside can tell the two apart.
    4. Ask what the person understands.
    5. Ask what changes when a computer follows the same rules.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.RULEBOOK` is the rule book of the room, a dictionary: each key is a question in Chinese, and its value is the answer that the room passes back. `C.MEANING[L.lang]` says what each text means: what the person in the room never sees. Run the cell.
    """)
    return


@app.cell
def example_rulebook():
    for _question in C.RULEBOOK:
        _answer = C.RULEBOOK[_question]
        print(_question, "->", _answer)
        print("   ", C.MEANING[L.lang][_question], "->", C.MEANING[L.lang][_answer])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Four questions, four answers. The person in the room only has the first line of each pair: which shapes come in, and which shapes to pass back. The indented lines, with what the shapes mean, are for you. A question that is not in the book, such as `C.UNKNOWN`, which means "What is your name?", gets `"请再说一遍。"`: "Please say that again." In Exercise 1, you write the room as a function; in Exercise 2, you test it against a Chinese speaker.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_room():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The room

        `room(rulebook, question)` gets a rule book `rulebook`, a dictionary from questions to answers, and a question `question`. If the question is in the book, the room passes back the answer that the book gives; if not, it passes back `"请再说一遍。"`. Replace the `...` so that the function gives back the answer that the rule book gives for `question`.

        The check calls `room(C.RULEBOOK, "你会说中文吗？")`, which should give `"会。"`, and `room(C.RULEBOOK, "你叫什么名字？")`, which should give `"请再说一遍。"`. Then each question of the book. The picture shows each question with your room's answer, and below them, what both mean.
        """),
        L.task("Pass back the answer from the rule book."),
    ])
    return


@app.cell(hide_code=True)
def exercise_room():
    box_room = L.code_box("room", lines=5)
    box_room
    return (box_room,)


@app.cell(hide_code=True)
def check_room(box_room):
    result_room = L.check("room", box_room.value)
    result_room
    return (result_room,)


@app.cell(hide_code=True)
def hints_room():
    L.hints(
        "room",
        [
            "`rulebook` is a dictionary: each key is a question, and its value is the answer. `question` is the question that came in. Square brackets after a dictionary give the value under a key; `return` hands it back.",
            "Work out the first case: in `C.RULEBOOK`, the key `\"你会说中文吗？\"` has the value `\"会。\"`. How do you get that value out of the dictionary, with the question as the key?",
            "`        return ___`",
        ],
        why="`rulebook[question]` looks up the answer by the shape of the question alone: the function never needs to know what the question means. That is all the person in Searle's room does.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. As good as a speaker?

        From outside, the room passes as long as its answers agree with those of a Chinese speaker. `agree_share(rulebook, speaker)` gets the rule book `rulebook` and a dictionary `speaker` with a Chinese speaker's answer to each of a number of questions. The function may use the course's own `room`. `same` starts at 0, and the `for` loop goes through the speaker's questions with `question`, adding 1 to `same` for each question on which the room gives the speaker's answer. At the end, `same / len(speaker)` is the share of such questions. Replace the `...` with the condition for a question on which the two answers are the same.

        The check calls `agree_share(C.RULEBOOK, C.SHOWN_SPEAKER)`, with three questions, which should give a third, about `0.33`, and `agree_share(C.RULEBOOK, {"你好吗？": "我很好，谢谢。"})`, which should give `1.0`. Then the course's speaker, `C.SPEAKER`, with six questions. The picture shows the speaker's questions and answers next to the room's answers, with a mark from your function for each question.
        """),
        L.task("Count the questions on which the room answers like the speaker."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree_share():
    box_agree_share = L.code_box("agree_share", lines=7)
    box_agree_share
    return (box_agree_share,)


@app.cell(hide_code=True)
def check_agree_share(box_agree_share):
    result_agree_share = L.check("agree_share", box_agree_share.value)
    result_agree_share
    return (result_agree_share,)


@app.cell(hide_code=True)
def hints_agree_share():
    L.hints(
        "agree_share",
        [
            "`room` passes back the room's answer when you give it the rule book and a question: here `rulebook` and `question`. `speaker` holds the speaker's answers, with the questions as keys. A question counts when the two answers are the same: compare them with `==` after `if`.",
            "Work out one question: for `\"你叫什么名字？\"`, the room passes back `\"请再说一遍。\"`, and the speaker says `\"我叫小明。\"`. Should `same` go up for this question? And for `\"你会说中文吗？\"`?",
            "`        if ___:`",
        ],
        why="`room(rulebook, question) == speaker[question]` counts the questions on which nobody outside could tell the room from the speaker. For the course's speaker, that is 3 of 6, a share of 0.5: the room fails on the two new questions, and on the weather, since it cannot look outside. On questions whose answer never changes, the room can be perfect, with shapes looked up in a book.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reply():
    mo.md(r"""
    ### Exercise 3. The systems reply

    Your room answers without knowing what its answers mean. Some of Searle's critics said: perhaps the person does not understand Chinese, but the room as a whole does.
    """)
    return


@app.cell(hide_code=True)
def choice_reply_cell():
    choice_reply = L.choice(
        "reply",
        question="The systems reply says: the person in the room does not understand Chinese, but the system as a whole does, the person together with the rule book and the papers. How did Searle answer?",
        options={
            "robot": "Put the room in a robot that can see and act in the world",
            "right": "Let the person learn the rule book by heart: still no Chinese is understood",
            "agree": "Searle agreed that the system as a whole understands Chinese, and gave up the argument",
            "test": "Test the room for longer, until it makes a mistake",
        },
        correct="right",
        why={
            "right": "Searle let the person learn the whole rule book by heart and do all the work in the head: then nothing is in the system that is not in the person, and the person still understands no Chinese. Critics answer in turn that a system can do what none of its parts can; the debate goes on.",
            "robot": "That is another reply to Searle, the robot reply, not Searle's answer to the systems reply. What did Searle say about a person who knows the whole rule book by heart?",
            "agree": "Searle kept the argument against strong AI and answered the reply. What did Searle say about a person who knows the whole rule book by heart?",
            "test": "A longer test misses the point: Searle granted that the answers could be perfect. What did Searle say about a person who knows the whole rule book by heart?",
        },
    )
    choice_reply
    return (choice_reply,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Can machines think? Turing's imitation game](/course/open/phil-imitation-game?lang=en), you counted how often judges catch a machine; Searle's room would pass such a test in Chinese, and Searle argued that passing is not understanding. With what you learned in [Dictionaries](/course/open/py-dicts?lang=en), you built the room as a lookup table. In *Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test*, you meet a machine that is exactly such a table, for every possible conversation, and count how large it would have to be.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_reply, result_agree_share, result_room):
    L.wrap_up(result_room, result_agree_share, choice_reply)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
