# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-emotion-recognition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-emotion-recognition", "en")
    C = L.checks   # count and raised, the made-up word list, messages and half hour of heart rate, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en) and [Text: strings](/course/open/py-strings?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_plane():
    quick_plane = L.choice(
        "quick-plane",
        question="On the plane of valence and arousal, which two of these emotion words lie closest together?",
        options={
            "calm": "Calm and happy",
            "right": "Angry and afraid",
            "sad": "Happy and sad",
            "strong": "Tired and excited, since both are strong feelings",
        },
        correct="right",
        why={
            "right": "Right: both are unpleasant and activated, a quarter apart. If the body shows mostly how activated someone is, can it tell the two apart?",
            "calm": "Calm and happy are both pleasant, but calm is far less activated: the two lie far apart. Which two words are both unpleasant and activated? See [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en).",
            "sad": "Happy and sad lie on opposite sides of the plane, pleasant and unpleasant. Which two words are both unpleasant and activated? See [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en).",
            "strong": "Tired is calm and unpleasant, and excited is activated and pleasant: opposite corners. Which two words are both unpleasant and activated? See [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en).",
        },
    )
    quick_plane
    return (quick_plane,)


@app.cell(hide_code=True)
def quick_check_index():
    quick_index = L.choice(
        "quick-index",
        question="What does `\"Sad!\"[0]` give?",
        options={
            "second": "`\"a\"`",
            "right": "`\"S\"`, the first character",
            "last": "`\"!\"`, the last character",
            "error": "An error, since only a list has an index, and a text does not",
        },
        correct="right",
        why={
            "right": "Right: index 0 is the first character, and a text has an index for each character, as a list has for each item. What would you do with the `!` at the end, to look the word up?",
            "second": "Index 0 is the first character, not the second. Which character comes first? See [Text: strings](/course/open/py-strings?lang=en).",
            "last": "The last character has index -1, or 3 here. Which index does the first character have? See [Text: strings](/course/open/py-strings?lang=en).",
            "error": "A text has an index for each character, just as a list has for each item. Which index does the first character have? See [Text: strings](/course/open/py-strings?lang=en).",
        },
    )
    quick_index
    return (quick_index,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en), you saw that a face alone does not show what someone feels. Still, many systems try to read emotion: from a review, a chat message, a voice on the phone, or a watch on the wrist. This lesson shows how two simple methods work, a word list for a text and a limit for the heart rate, and where both go wrong. You work with texts as in [Text: strings](/course/open/py-strings?lang=en).

    **An everyday example.** A watch buzzes on your wrist: "Your stress level is high." You just ran up the stairs. The watch measured your heart, not your mind.
    """)
    return


@app.cell(hide_code=True)
def predict_readers():
    guess_readers = L.guess(
        "readers",
        question="Troiano, Padó and Klinger (2019) asked people to write about an event in which they felt a given emotion. Five other people read each text and chose the emotion that the writer most likely felt. For how many of the 1001 English texts did all five readers choose the writer's emotion? Answer before you read on.",
        options={
            "tenth": "About one in ten",
            "right": "About half",
            "most": "About three in four",
            "all": "Nearly all, since each text describes the event that caused the emotion",
        },
        reveal="**About half.** The paper says: \"half of the descriptions show perfect intersubjective validity (=5): 505 for German, 499 for English\". At least three of the five readers chose the writer's emotion for 782 of the English texts, and none of the five did for 74. Readers who label a text guess at what someone felt, and so does a system that learns from their labels.",
    )
    guess_readers
    return (guess_readers,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Affective computing.** Rosalind Picard (1997) described affective computing as "computing that relates to, arises from, or deliberately influences emotions." **Affective computing** is the field that builds systems that recognize, interpret or show human emotions, for example from text, voice, face or heart rate. One part of it is **emotion recognition**: estimating which emotion a person shows from signals such as text, voice, facial expression or heart rate; the link between such signals and what someone really feels is weak and differs between people and cultures.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **From text: word lists.** The simplest method counts words. The NRC Emotion Lexicon of Mohammad and Turney (2013) links 14,182 English words to eight emotions, such as anger, fear, joy and sadness, and to positive and negative. People on Mechanical Turk, a website for small paid tasks, gave the labels. Its terms of use say: "Do not redistribute the data." So this lesson uses a word list of its own. The manual of LIWC, a program that counts words by category, says it plainly: "It can only count words that are in its dictionaries." A word list does not read: "not happy" counts as happy.
        """),
        mo.md(r"""
        **From labeled examples.** A model can also learn from texts that people have labeled. GoEmotions (Demszky and others, 2020) holds 58,009 comments from Reddit, "labeled for 27 emotion categories or Neutral", each by three raters: "All raters are native English speakers from India." For 94% of the comments, at least two raters chose the same label. But the raters are readers: none of them wrote the comment, so each label is a guess at what someone felt.
        """),
        mo.md(r"""
        **From the body.** Picard, Vyzas and Healey (2001) measured four signals of one person, among them the pulse and how well the skin conducts electricity, once a day "for over twenty days of recordings", while the person tried to feel each of eight states, such as anger, grief, joy and reverence. A program told the eight apart with "81% recognition accuracy on eight classes of emotion, including neutral"; a random guess is right one time in eight. But "the features of different emotions on the same day tend to cluster more tightly than do the features of the same emotion on different days." A fast heartbeat says something about arousal, and little about which emotion: the heart beats faster on the stairs too.
        """),
        mo.md(r"""
        **The law.** In the European Union, the AI Act (Regulation (EU) 2024/1689) bans, since 2 February 2025, "the placing on the market, the putting into service for this specific purpose, or the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the use of the AI system is intended to be put in place or into the market for medical or safety reasons". The Act defines an emotion recognition system as one that works "on the basis of their biometric data", such as a face, a voice or a heartbeat, and the guidelines of the European Commission (February 2025) leave systems that read only written text outside the ban. The Act gives its reason: "There are serious concerns about the scientific basis of AI systems aiming to identify or infer emotions, particularly as expression of emotions vary considerably across cultures and situations, and even within a single individual." Checked on 1 December 2026; this is not legal advice. In Exercise 1, `count(text, words)` counts the emotion words in a text, and in Exercise 2, `raised(beats, rest)` finds the minutes of a raised heart rate.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **affective computing** | uh-FEK-tiv kum-PYOO-ting | the field that builds systems that recognize, interpret or show human emotions, for example from text, voice, face or heart rate | — |
        | **emotion recognition** | ih-MOH-shun rek-ug-NISH-un | estimating which emotion a person shows from signals such as text, voice, facial expression or heart rate; the link between such signals and what someone really feels is weak and differs between people and cultures | `count(text, words)`, `raised(beats, rest)` |
        """),
        L.watch_out("The word list of twelve words, the six messages to a web shop, the half hour of heart rate, the sentence of the worked example and the systems of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 58,009 comments of GoEmotions and the 81% of Picard, Vyzas and Healey."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find emotion words in a text, or a raised heart rate:

    1. Split the text into words, and write each word as the word list does: in lower case, without punctuation at its ends.
    2. Look each word up in the word list, and count the words of each emotion.
    3. For the heart, compare each minute with the person's own resting rate plus a margin, and not with one number for everyone.
    4. Name what you measured: emotion words in a text, or a raised heart rate, and not what someone felt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `text.split()` cuts a text into a list of words at the spaces. `word.lower()` gives a word in lower case, and `word.strip(".,!?")` takes the characters `.,!?` off both ends of a word. The `for` loop prints each word three times: as it is, in lower case, and without punctuation. Run the cell.
    """)
    return


@app.cell
def example_split():
    text = "So happy, so glad!"
    for word in text.split():
        print(word, word.lower(), word.strip(".,!?"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `split` keeps the punctuation with its word: `happy,` with its comma and `glad!` with its mark. `lower` changes only the capitals, and `strip` only the ends. In Exercise 1, you combine both, so that `Happy!` becomes `happy`, the word in the word list, and in Exercise 2, you go from words to heartbeats.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Counting emotion words

        `count(text, words)` counts how often the words of each emotion appear in a text. `text` is a text, and `words` is a word list: a dictionary from a word to its emotion, such as `{"happy": "joy"}`. The function goes through `text.split()`, word by word, makes `clean` from each `word`, and when `clean` is in `words`, it looks up its `emotion` and adds 1 to `counts` with `counts.get(emotion, 0) + 1`. Replace the `...` with `word` in lower case, without the characters `.,!?` at its ends.

        The check calls `count("so happy, so glad!", {"happy": "joy", "glad": "joy"})`, which should give `{"joy": 2}`. Then `count("i hate it. so angry, so sad.", {"hate": "anger", "angry": "anger", "sad": "sadness"})`, which should give `{"anger": 2, "sadness": 1}`, and `count("not scared at all", {"scared": "fear"})`, which should give `{"fear": 1}`: a word list does not see the `not`. Then more cases, with the six messages of the picture among them.
        """),
        L.task("Write the word as the word list does: in lower case, without punctuation at its ends."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=9)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "`word.lower()` gives `word` in lower case, and `.strip(\".,!?\")` takes the characters `.,!?` off the ends. A method can follow another method: the second works on what the first gives. `clean` gets the result.",
            "Check by hand with `count(\"Sad, so sad.\", {\"sad\": \"sadness\"})`: `Sad,` becomes `sad`, and `sad.` becomes `sad` too, two words of the list. So the check expects `{\"sadness\": 2}`.",
            "`        clean = ___`",
        ],
        why="`word.lower().strip(\".,!?\")` first makes every capital small, and then takes `.,!?` off both ends, so that `Happy!` becomes `happy`. The other order works just as well. In the cases that the check shows first, every word is in lower case, so a function without `lower()` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_raised():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A raised heart rate

        `raised(beats, rest)` gives the minutes in which the heart beats more than 20 beats above its resting rate. `beats` is a list of heart rates, one a minute, and `rest` is the resting rate of the same person. The function goes through the numbers of the minutes, `i`, with `range(len(beats))`, and adds `i` to `minutes` with `minutes.append(i)` when the condition holds. Replace the `...` with that condition: the heart rate in minute `i`, `beats[i]`, lies more than 20 above `rest`.

        The check calls `raised([70, 95, 88, 100], 70)`, which should give `[1, 3]`. Then `raised([60, 60, 85], 60)`, which should give `[2]`, and `raised([75, 80], 75)`, which should give `[]`. Then more cases, with the half hour of the picture among them.
        """),
        L.task("Compare the heart rate in minute i with the resting rate plus 20."),
    ])
    return


@app.cell(hide_code=True)
def exercise_raised():
    box_raised = L.code_box("raised", lines=7)
    box_raised
    return (box_raised,)


@app.cell(hide_code=True)
def check_raised(box_raised):
    result_raised = L.check("raised", box_raised.value)
    result_raised
    return (result_raised,)


@app.cell(hide_code=True)
def hints_raised():
    L.hints(
        "raised",
        [
            "`beats[i]` is the heart rate in minute `i`, and `rest + 20` lies 20 beats above the resting rate. `if` needs a comparison that is true or false, such as `a > b`.",
            "Check by hand with `raised([65, 90, 80], 65)`: 65 + 20 = 85, and only minute 1, with 90, lies above 85. So the check expects `[1]`.",
            "`        if ___:`",
        ],
        why="`beats[i] > rest + 20` compares the heart rate in minute `i` with the resting rate plus 20. With `>=`, a heart rate of exactly 85 counts too, while 85 is 20 above the rest, and not more. In the cases that the check shows first, no heart rate lies exactly 20 above the rest, so `>=` only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ban():
    mo.md(r"""
    ### Exercise 3. What does the law ban?

    Use what you read about the AI Act.
    """)
    return


@app.cell(hide_code=True)
def choice_ban_system():
    choice_ban = L.choice(
        "ban",
        question="Which of these made-up systems does the AI Act ban in the European Union, since 2 February 2025?",
        options={
            "words": "A word list that counts emotion words in the reviews of a web shop",
            "right": "A camera in a classroom that reads from faces whether pupils are sad",
            "therapy": "An app with which a therapist follows how a patient feels, for treatment",
            "none": "None of them, since the law only bans systems that read emotion from written words",
        },
        correct="right",
        why={
            "right": "Right: a face is biometric data, a school is an education institution, and the camera has no medical or safety reason. Would the camera be right about many of the faces anyway?",
            "words": "A word list reads written text, not biometric data such as a face, a voice or a heartbeat, and the guidelines of the Commission leave it outside the ban. Which system reads the body of people at school or at work?",
            "therapy": "The ban makes an exception for medical or safety reasons, such as therapy. Which system reads the body of people at school or at work?",
            "none": "It is the other way around: the ban is about biometric data, such as a face or a voice, and written text falls outside it. Which system reads the body of people at school or at work?",
        },
    )
    choice_ban
    return (choice_ban,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What is an emotion? Basic emotions, dimensions and construction](/course/open/hai-emotion-theories?lang=en), you saw that a face alone does not show what someone feels. Here, the same holds for words and for the heart. By your `count`, the made-up word list finds 10 emotion words in six messages, but counts "not happy" as joy, and by your `raised`, the heart rate rises for the stairs, a fright and good news alike, and not at all for sad news. As in [Text: strings](/course/open/py-strings?lang=en), you worked with the characters of a text, here to clean each word before looking it up. The AI Act bans emotion recognition from biometric data at work and at school. In *Can a machine be creative? Kinds of creativity and how to judge them*, you look at what AI makes, and at how people judge it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_ban, result_count, result_raised):
    L.wrap_up(result_count, result_raised, choice_ban)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
