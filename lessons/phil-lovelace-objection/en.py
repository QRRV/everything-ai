# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-lovelace-objection. Route: course/route/lessen/mens.yaml. Checks, the model's text and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-lovelace-objection", "en")
    C = L.checks   # the model's text, the plays and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en), and one about [Sampling: let the model write](/course/open/lm-sampling?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_lovelace_test():
    quick_lovelace_test = L.choice(
        "quick-lovelace",
        question="The Lovelace test of 2001 is named after Ada Lovelace. What does it ask of a machine?",
        options={
            "fool": "To fool a judge in a chat of five minutes",
            "right": "To make something its makers cannot explain",
            "see": "To see and act in the world, besides chatting",
            "captcha": "To show a website that it is a computer and not a person",
        },
        correct="right",
        why={
            "right": "The Lovelace test of Selmer Bringsjord, Paul Bello and David Ferrucci asks a machine for something its makers cannot explain. It turns the objection of this lesson into a test: Lovelace wrote that a machine originates nothing.",
            "fool": "That is Turing's own game, the imitation game. What did the test named after Lovelace ask instead? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
            "see": "That is the Total Turing Test of Stevan Harnad. What did the test named after Lovelace ask? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
            "captcha": "A CAPTCHA asks the opposite: whether you are a person. What did the test named after Lovelace ask? See [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en).",
        },
    )
    quick_lovelace_test
    return (quick_lovelace_test,)


@app.cell(hide_code=True)
def quick_check_sampling():
    quick_sampling = L.choice(
        "quick-sampling",
        question="The bigram model draws the next character with `rng.choice(len(chars), p=P[i])`, where row `i` of `P` holds the probabilities after the last character. Which characters can it write next?",
        options={
            "any": "Any of the 65 characters, each just as likely",
            "most": "Only the most likely character of the row",
            "new": "Mostly characters that never followed it, so that the text is new",
            "right": "Only characters that followed it somewhere in the plays",
        },
        correct="right",
        why={
            "right": "A character that never followed the last one in the plays has a count of 0, so a probability of 0, and `rng.choice` never draws it. So every pair of characters the model writes comes from the plays: in this lesson, you check what that means for longer pieces.",
            "any": "`p=P[i]` gives each character the probability of its row: some are likely, many are 0. Which ones can it draw, then? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
            "most": "That is greedy decoding, with `np.argmax(P[i])`; `rng.choice` draws with the probabilities of the row. Which characters have a probability above 0? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
            "new": "A pair that never came by in the plays has a count of 0, and so a probability of 0. Can `rng.choice` draw it? See [Sampling: let the model write](/course/open/lm-sampling?lang=en).",
        },
    )
    quick_sampling
    return (quick_sampling,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A language model writes text that nobody wrote before. Is that making something new, or only reshuffling what it was given? Ada Lovelace took up this question in 1843, about Charles Babbage's design for a calculating machine, and Alan Turing answered it in 1950. In this lesson, you put the bigram model of your project to the test: you count how much of what it writes is new.

    **An everyday example.** A kaleidoscope holds a handful of pieces of colored glass and two or three mirrors, nothing more. Turn it, and it shows a pattern you have most likely never seen. Everything in the pattern was put in by the maker, and yet nobody planned this pattern.
    """)
    return


@app.cell(hide_code=True)
def predict_pieces():
    guess_pieces = L.guess(
        "pieces",
        question="With seed 1843, the course's bigram model wrote 80 characters. Every pair of characters in them comes from the plays. Of its 73 pieces of 8 characters, how many appear somewhere in the plays?",
        options={
            "all": "All 73, since every pair of characters in them comes from the plays",
            "half": "About half of them, as with a coin",
            "right": "None of the 73: every piece of 8 characters is new",
            "few": "Most of them, apart from a few made-up names",
        },
        reveal="**None of the 73: every piece of 8 characters is new.** The pairs are all old, and so are the single characters, but of the 78 pieces of 3 characters, 9 are new already, and from 8 characters on, all of them are. The model glues old pairs into new strings.",
    )
    guess_pieces
    return (guess_pieces,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Lovelace's objection.** In 1843, Ada Lovelace translated a paper by Luigi Menabrea about Charles Babbage's Analytical Engine from French into English, and added notes, signed A. A. L. In Note A, Lovelace wrote that if the relations of musical sounds could be expressed for it, "the engine might compose elaborate and scientific pieces of music of any degree of complexity or extent." In Note G, Lovelace warned against exaggerated ideas about the engine: "The Analytical Engine has no pretensions whatever to *originate* anything. It can do whatever we know how to order it to perform." The italics are Lovelace's.

        **Turing's answer.** In 1950, Turing gave the objection a section of its own in "Computing Machinery and Intelligence", as "Lady Lovelace's Objection". To the variant that a machine can "never do anything really new", Turing answered with an old saying: "There is nothing new under the sun." Turing found a better variant in the claim that a machine can never "take us by surprise", and answered it directly: "Machines take me by surprise with great frequency." Surprises come, Turing wrote, because nobody works out all the consequences of what they know; it is a fallacy to assume that "as soon as a fact is presented to a mind all consequences of that fact spring into the mind simultaneously with it."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Old pairs, new words.** The bigram model of [Sampling: let the model write](/course/open/lm-sampling?lang=en) can only do what its table orders: after each character, it draws the next one with the probabilities of the table, and a pair that never came by in the plays has a probability of 0. So every pair it writes is old. Yet with seed 1843, it wrote Yorckeit, a word in none of the plays. Whether a text is new depends on the size of the pieces you look at: the pairs are old, the words and the lines are new.

        **New, surprising, valuable.** Is new enough? The researcher Margaret Boden defines creativity as "the ability to come up with ideas or artefacts that are new, surprising, and valuable." Boden tells two kinds of new apart: an idea is P-creative when it is new to the one who comes up with it, and H-creative when "(so far as we know) no-one else has had it before". One way to get there, Boden writes, "involves making unfamiliar combinations of familiar ideas". The bigram model makes such combinations of pairs of characters, but with no sense of which ones are valuable.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Lovelace objection** | LUV-lace ob-JEK-shun | the objection, going back to Ada Lovelace (1843), that a machine can only do what we tell it to and so can never create anything truly new; Turing answered it in 1950 | `C.new_share(C.SAMPLE, C.plays(), 8)` |
        """),
        L.watch_out("Turing restated the objection as \"the machine can only do what we tell it to do\", and added in a footnote that Lovelace's own statement \"does not contain the word 'only'\". Lovelace wrote what the engine can do, not that it can do nothing else."),
        L.watch_out("Surprise in this lesson is the everyday word: something you did not expect. Information theory uses the same word for a number, minus the log of a probability; that is another idea."),
        L.watch_out("The course's text of the plays is about 1.1 MB, not everything Shakespeare wrote: a word that is new to this text may still occur in a play that is not in the file."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Check how new a text is:

    1. Choose a length `n` for the pieces.
    2. Take every piece of `n` characters of the text, one starting at each position.
    3. Count the pieces that appear nowhere in the training text.
    4. Divide by the number of pieces: the share of new pieces. Do the same for several lengths, and for the words of the text.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SAMPLE` holds the 80 characters that the course's bigram model wrote from `T` with seed 1843, and `C.plays()` gives the text of the plays it learned from. With two strings, `in` tells whether the first one appears somewhere in the second. Run the cell.
    """)
    return


@app.cell
def example_york():
    print(C.SAMPLE)
    _plays = C.plays()
    print("York" in _plays, "Yorck" in _plays, "Yorckeit" in _plays)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    York is in the plays, but Yorck and Yorckeit are not, while each of their pairs is: Yo, or, rc, ck, ke, ei and it. In Exercise 1, you count this for every piece of a text; in Exercise 2, you do it for its words.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_new_share():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How new are the pieces?

        `new_share(text, training, n)` gives the share of the pieces of `n` characters of `text` that appear nowhere in `training`. `new` and `total` start at 0; the `for` loop goes through every position `i` at which a piece of `n` characters still fits, `range(len(text) - n + 1)`. `piece not in training` is `True` when `piece` appears nowhere in `training`. At the end, `new / total` is the share. Replace the `...` with the piece of `n` characters of `text` that starts at `i`.

        The check calls `new_share("chats", "the cat sat", 2)`, which should give `0.75`: of `ch`, `ha`, `at` and `ts`, only `at` is in `the cat sat`. And `new_share("chats", "the cat sat", 1)`, which should give `0.0`. Then other texts. The picture shows your share for the model's 80 characters against the plays, for pieces of 1 to 10 characters.
        """),
        L.task("Take the piece of `n` characters that starts at `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_new_share():
    box_new_share = L.code_box("new_share", lines=10)
    box_new_share
    return (box_new_share,)


@app.cell(hide_code=True)
def check_new_share(box_new_share):
    result_new_share = L.check("new_share", box_new_share.value)
    result_new_share
    return (result_new_share,)


@app.cell(hide_code=True)
def hints_new_share():
    L.hints(
        "new_share",
        [
            "`piece` should hold `n` characters of `text`, starting at position `i`. A slice `text[a:b]` gives the characters from position `a` up to, but not including, `b`. Which `a` and which `b` give `n` characters from `i` on?",
            "Work out a small case: in `chats`, the piece of 2 characters at position 1 is `ha`. Which slice of `chats` gives those 2 characters?",
            "`        piece = ___`",
        ],
        why="`text[i:i + n]` takes the `n` characters from `i` on. For the model's 80 characters, no piece of 1 or 2 characters is new, 9 of the 78 pieces of 3 characters are, and from 8 characters on, every piece is: the pairs are old, the longer pieces new.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_new_words():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which words are new?

        `new_words(words, known)` gets `words`, a list of words, and `known`, a set of words, such as every word of the plays. `new` starts as an empty list; the `for` loop goes through `words` with `word`, and `new.append(word)` adds a word to `new`. Replace the `...` with the condition for a new word.

        The check calls `new_words(["the", "cat", "zorp", "sat"], {"cat", "on", "sat", "the"})`, which should give `["zorp"]`, and `new_words(["blim", "the", "blim"], {"the"})`, which should give `["blim", "blim"]`: a new word that comes by twice counts twice. Then other words. The picture shows the 15 words of the model's text, from `C.words(C.SAMPLE)`, with the ones your function calls new against the words of the plays.
        """),
        L.task("Keep the words that are not in the set of known words."),
    ])
    return


@app.cell(hide_code=True)
def exercise_new_words():
    box_new_words = L.code_box("new_words", lines=7)
    box_new_words
    return (box_new_words,)


@app.cell(hide_code=True)
def check_new_words(box_new_words):
    result_new_words = L.check("new_words", box_new_words.value)
    result_new_words
    return (result_new_words,)


@app.cell(hide_code=True)
def hints_new_words():
    L.hints(
        "new_words",
        [
            "`word` is a word of `words`, and `known` holds the words that are not new. `in` tells whether a value is in a set, and `not in` gives the opposite. Which of the two do you write after `if`, and between which two names?",
            "Work out `new_words([\"blim\", \"the\", \"blim\"], {\"the\"})`: which of the three words are missing from `{\"the\"}`? Keep each of them, the second `blim` as well.",
            "`        if ___:`",
        ],
        why="`word not in known` keeps the words that the plays never use. Of the 15 words of the model's text, 8 are new: somel, hi, pon, yorckeit, phase, leild, hororshthurstr and orisonor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creative():
    mo.md(r"""
    ### Exercise 3. Is new enough?

    Your functions show that the model writes words that nobody wrote before. Whether that is creative is another question.
    """)
    return


@app.cell(hide_code=True)
def choice_creative_cell():
    choice_creative = L.choice(
        "creative",
        question="With seed 1843, the model wrote 8 words that appear nowhere in the plays, such as yorckeit. Is that creative, by Margaret Boden's definition?",
        options={
            "right": "Not by itself: the words are new, but creative also asks for surprising and valuable",
            "copy": "No: the words are copied from the plays, so nothing in them is new",
            "yes": "Yes: anything that nobody wrote before is creative, by definition",
            "disobey": "No: only a machine that disobeys its makers can be creative, according to Boden's own definition",
        },
        correct="right",
        why={
            "right": "Boden calls creative what is \"new, surprising, and valuable\". The words are new to the plays, and perhaps surprising, but they mean nothing, so they are hardly valuable. The bigram model combines familiar pairs into unfamiliar words, with no sense of which ones are worth keeping.",
            "copy": "Your `new_words` found 8 words that appear in none of the plays, while every pair of characters in them does. Is a word new when its pairs are old?",
            "yes": "Boden names three things a creative idea has. Is new the only one?",
            "disobey": "Boden's definition says nothing about obeying or disobeying. Which three things does it ask of a creative idea?",
        },
    )
    choice_creative
    return (choice_creative,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Beyond the imitation game: Blockhead, CAPTCHAs and the Lovelace test](/course/open/phil-turing-test-variants?lang=en), you met the Lovelace test, which turns this objection into a test; in this lesson, you read the objection itself and Turing's answer. With the bigram model of [Sampling: let the model write](/course/open/lm-sampling?lang=en), you saw that a machine that only does what its table orders still writes words nobody wrote. In *Where do symbols get their meaning? Symbol grounding*, you look at the next question: what the words of a machine mean to the machine itself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_creative, result_new_share, result_new_words):
    L.wrap_up(result_new_share, result_new_words, choice_creative)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
