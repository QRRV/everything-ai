# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-reading-predictions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-reading-predictions", "en")
    C = L.checks   # the made-up bigram counts, the sentences, surprisals and stumble, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en) and [How good is a language model?](/course/open/lm-nll?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expect():
    quick_expect = L.choice(
        "quick-expect",
        question="With violation of expectation, babies look longer at a screen that turns through the place of a hidden box than at one that stops at the box. What does the longer look suggest?",
        options={
            "bored": "That the babies got bored with the event",
            "right": "That the event went against what the babies expected",
            "likes": "That the babies liked the event more",
            "words": "That the babies understood how the screen works, since a longer look shows what a baby thinks",
        },
        correct="right",
        why={
            "right": "Right: a longer look suggests that the babies expected something else. In this lesson, you see that readers too spend longer on what they did not expect: on a word.",
            "bored": "Bored babies look less: the studies first showed the screen until each baby looked at it less. What does a longer look suggest, then? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
            "likes": "The method does not ask what babies like: it compares a possible and an impossible event. What makes the impossible one different for a baby? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
            "words": "A longer look shows that an event differs for the baby, not what the baby thinks about it. What does the look suggest, then? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
        },
    )
    quick_expect
    return (quick_expect,)


@app.cell(hide_code=True)
def quick_check_nll():
    quick_nll = L.choice(
        "quick-nll",
        question="A language model gave the two pairs of a short text the probabilities 0.5 and 0.125. What is the average negative log-likelihood of the text?",
        options={
            "mean_p": "0.3125, the mean of the probabilities",
            "right": "About 1.39, the mean of the surprises 0.69 and 2.08",
            "sum": "About 2.77, the sum of the surprises",
            "logs": "About −1.39, the mean of the logs themselves, without the minus sign in front of each log",
        },
        correct="right",
        why={
            "right": "Right: minus the log of 0.5 is about 0.69, of 0.125 about 2.08, and their mean is about 1.39. In this lesson, the surprise of a single word gets a name of its own.",
            "mean_p": "The NLL does not average the probabilities: it averages their surprises, minus their logs. What are those? See [How good is a language model?](/course/open/lm-nll?lang=en).",
            "sum": "That is the total surprise of the two pairs. What does the average divide it by? See [How good is a language model?](/course/open/lm-nll?lang=en).",
            "logs": "The log of a probability below 1 is negative, so the surprise puts a minus sign in front. What is the mean of the surprises, then? See [How good is a language model?](/course/open/lm-nll?lang=en).",
        },
    )
    quick_nll
    return (quick_nll,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    While you read, you guess the next word all the time, mostly without noticing. A word you did not see coming costs you a moment, and psychologists can measure that moment with an eye tracker. How unexpected a word is, they measure with a language model: the same kind of model that writes text, used as a model of a reader. In this lesson, you meet surprisal, a measure of how unexpected a word is, and garden-path sentences, which lead a reader down the wrong path. With Python, you compute the surprisal of every word of a sentence with a small bigram model, and find the word at which the model would expect a reader to stumble.

    **An everyday example.** When someone says "Could you pass me a cup of", you already hear coffee or tea before it comes. "A cup of gravel" makes you pause.
    """)
    return


@app.cell(hide_code=True)
def predict_horse():
    guess_horse = L.guess(
        "horse",
        question="Read this sentence once, at your usual speed: \"The horse raced past the barn fell.\" At which word do most readers stumble? Answer before you think it through.",
        options={
            "horse": "At horse",
            "raced": "At raced",
            "right": "At fell",
            "nowhere": "Nowhere: readers take fell for a typo and read on without a pause",
        },
        reveal="**At fell.** In the words of the English Wikipedia: \"when they encounter fell, they are forced to re-analyze the sentence\". The sentence is correct: the horse that was raced past the barn, fell.",
    )
    guess_horse
    return (guess_horse,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Surprisal.** In [How good is a language model?](/course/open/lm-nll?lang=en), the surprise of an outcome was minus the log of its probability. Psycholinguistics uses the same measure for a word in its context, under a name of its own: the **surprisal** of a word is minus the log of its probability after the words before it. In the words of Cory Shain and colleagues (2024): "the surprisal (negative log probability, also known as Shannon information)". With the natural log, as in their paper, surprisal is measured in nats. A word with a probability of 0.1 has a surprisal of about 2.3 nats, a word with a probability of 0.01 about 4.6, and one with a probability of 0.001 about 6.9: each time the probability gets 10 times smaller, the surprisal grows by the same 2.3.

        **Surprisal and reading time.** Nathaniel Smith and Roger Levy (2013) compared how predictable words are with how long people read them. Their eye-tracking data "records eye movements of 10 native speakers each reading 51,502 words of British newspaper text"; in a second dataset, "35 UCSD undergraduate native speakers" read texts word by word, pressing a key for each next word. They estimated the probability of each word with a trigram model, which looks at the two words before, and found that "the relationship between word predictability and reading time is, in fact, logarithmic": "logarithmic over six orders of magnitude in estimated predictability." A logarithmic effect of the probability is a straight line in surprisal: in the words of Shain and colleagues, "a logarithmic effect of contextual predictability (or, equivalently, a linear effect of surprisal)". Shain and colleagues tested it on "six large-scale public English-language datasets with a combined total of over 2.2 million data points", and concluded: "Results support a logarithmic effect of word predictability on processing difficulty".

        **Garden paths.** A **garden-path sentence** leads the reader down a wrong reading. In the words of the English Wikipedia, "the reader is lured into a parse that turns out to be a dead end or yields a clearly unintended meaning". The sentence of the guess "is attributed to Thomas Bever" (1970). "Readers initially interpret raced as the main verb in the simple past": the horse raced past the barn, and that seems to be the whole sentence. Then fell has no place left, and the reader has to start over. In the second reading, "the horse raced past the barn" is the horse that was raced past the barn, and fell is what it did:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In "The old man the boat.", "readers tend to interpret old as an adjective", and when no verb follows for the old man, "they are forced to re-analyze the sentence." It means: "Those who man the boat are old." The repair shows in the eyes. The English Wikipedia cites Meseguer, Carreiras and Clifton (2002): "intensive eye movements are observed when people are recovering from a mild garden-path sentence." And the first reading leaves a trace: "the original misinterpretation of the sentence remains even after the re-analysis is done".

        **A bigram model as a reader.** A bigram model predicts each word from the one word before it, as the model of [How good is a language model?](/course/open/lm-nll?lang=en) did with characters. The lesson's `COUNTS` are made up: for each word, how often each next word followed it in a small made-up text, 20 times for every word, with "." for the end of a sentence. After "barn", the text had "." 16 times, "and" 3 times and "fell" once. The probability of "fell" after "barn" is thus 1 in 20, and its surprisal about 3.0 nats: the largest of the sentence. In "the old man the boat .", the bigram model is most surprised at the second "the": in the made-up text, "man" was followed by "the" only 2 times in 20, a surprisal of about 2.3. That the largest surprisals fall where these sentences go wrong comes from the lesson's own counts. A bigram model sees one word back; Smith and Levy write of their trigram model: "our model relies primarily on local context for estimating predictabilities".

        **In AI.** Shain and colleagues estimated the probabilities with several models, from "an n-gram model that predicts the next word from a table of counts of word sequences in a text corpus", as in this lesson, to "three pre-trained deep neural network language models based on the transformer architecture". In their words, "The numerically best performing language model overall is GPT-2(-small)". Language models are thus a tool of psycholinguistics: they give the probabilities from which surprisal is computed, word by word.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **surprisal** | ser-PRY-zul | minus the log of the probability of a word after the words before it: how unexpected the word is in its context; a word with a higher surprisal takes longer to read | `-math.log(p)` |
        | **garden-path sentence** | GAR-dun-path SEN-tuns | a sentence that sends the reader down a wrong reading halfway through, such as "The old man the boat"; such sentences show that people predict the structure of a sentence while they read | — |
        """),
        L.watch_out("Surprisal belongs to a model, not to a word alone. A bigram model sees only the word before, so for it, \"fell\" after \"barn\" is merely rare: it does not see that \"the horse raced past the barn\" leaves no place for fell. A model that sees more of the sentence gives the same words other surprisals."),
        L.watch_out("A word that never followed the word before in the counts has a probability of 0, and minus the log of 0 is infinite: `math.log(0)` stops with an error. Every pair of words in the sentences of this lesson is in `COUNTS`, so that does not happen here."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find where a bigram model would expect a reader to stumble:

    1. Take the sentence as a list of words, with "." as its last word.
    2. For each word after the first, look up the counts of the words that followed the word before it.
    3. Divide the count of this word by the total of those counts: its probability.
    4. Take minus the log of the probability: the surprisal of the word, in nats.
    5. The word with the largest surprisal is where the model is most surprised; when two are equally large, take the first.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 4 for two words after "barn", with the counts of the made-up text written out in `after_barn`. `values()` gives the counts of a dict, `sum` adds them up, and `math.log` is the natural log. Run the cell.
    """)
    return


@app.cell
def example_barn():
    import math
    after_barn = {".": 16, "and": 3, "fell": 1}
    total = sum(after_barn.values())
    p_fell = after_barn["fell"] / total
    p_end = after_barn["."] / total
    print(total, p_fell, p_end)
    print(-math.log(p_fell), -math.log(p_end))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `total` is `20`: in the made-up text, "barn" was followed 20 times. "fell" came once, a probability of `0.05`, and the end of the sentence 16 times, `0.8`. Their surprisals are about `3.0` and `0.22` nats: after "barn", the bigram model expects the sentence to end, and "fell" surprises it. In Exercise 1, you compute the surprisal of every word of a sentence in a function; in Exercise 2, you find the word with the largest surprisal.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_surprisals():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Surprisal, word by word

        `surprisals(words, counts)` gets a sentence as a list of words and the bigram counts, and gives back a list with the surprisal of each word after the first. The loop `for i in range(1, len(words))` goes through the words from the second one on. `after` holds the counts of the words that followed the word before, `counts[words[i - 1]]`, and `total` their sum, with `sum` and `values`. The surprisal `-math.log(p)` goes into `out` with `append`; `import math` makes `math.log` available. Replace the `...` with the probability `p` of `words[i]`.

        The check calls `surprisals(["the", "barn", "fell"], {"the": {"barn": 10, "dog": 10}, "barn": {"fell": 5, ".": 15}})`, which should give `[0.6931471805599453, 1.3862943611198906]`. Then the two sentences of the picture, "the horse raced past the barn fell ." and "the old man the boat .", with the lesson's `COUNTS`, and other sentences, among them sentences of one word and of none, and counts with totals other than 20.
        """),
        L.task("Write the probability of the word at place i."),
    ])
    return


@app.cell(hide_code=True)
def exercise_surprisals():
    box_surprisals = L.code_box("surprisals", lines=12)
    box_surprisals
    return (box_surprisals,)


@app.cell(hide_code=True)
def check_surprisals(box_surprisals):
    result_surprisals = L.check("surprisals", box_surprisals.value)
    result_surprisals
    return (result_surprisals,)


@app.cell(hide_code=True)
def hints_surprisals():
    L.hints(
        "surprisals",
        [
            "For the word at place `i`, `after` holds how often each word followed the word before it, and `total` is the sum of those counts. The probability `p` of `words[i]` is its own count, as a share of `total`.",
            "Check by hand with the first case: after \"the\", \"barn\" came 10 times in 20, a probability of 0.5, and minus its log is about 0.69. How do you look up the count of one word in a dict?",
            "`        p = ___`",
        ],
        why="`after[words[i]] / total` is the count of `words[i]` after the word before it, as a share of all words that followed that word: the bigram model's probability of `words[i]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stumble():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where would a reader stumble?

        `stumble(words, counts)` gives the word of a sentence with the largest surprisal. `surprisals` is given: the course's version of your function of Exercise 1, and `s` holds its list. `best` is the place in `s` of the largest surprisal so far, and the loop `for i in range(len(s))` goes through every place of `s`. The surprisal at place `i` of `s` belongs to `words[i + 1]`, since the first word has none. When two surprisals are equally large, `best` keeps the first. Replace the `...` with the condition under which place `i` becomes the new `best`.

        The check calls `stumble` on "the horse raced past the barn fell .", which should give `"fell"`, on "the horse raced past the barn .", which should give `"barn"`, and on "the old man the boat .", which should give `"the"`, each with the lesson's `COUNTS`. Then other sentences, among them one in which two words have the same largest surprisal. The picture runs your function on four sentences.
        """),
        L.task("Write the condition under which place i becomes the new best."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stumble():
    box_stumble = L.code_box("stumble", lines=8)
    box_stumble
    return (box_stumble,)


@app.cell(hide_code=True)
def check_stumble(box_stumble):
    result_stumble = L.check("stumble", box_stumble.value)
    result_stumble
    return (result_stumble,)


@app.cell(hide_code=True)
def hints_stumble():
    L.hints(
        "stumble",
        [
            "`s` holds the surprisals, `i` is the place the loop looks at now, and `best` the place of the largest surprisal so far. Compare the surprisals at those two places, not the places themselves; `>` is true when the left number is larger.",
            "Check by hand with \"the horse raced past the barn fell .\": the surprisals are about 1.6, 1.2, 0.8, 0.1, 1.9, 3.0 and 0.8, so `best` should end at place 5, the 3.0 of fell. When should `best` stay where it is?",
            "`        if ___:`",
        ],
        why="`s[i] > s[best]` moves `best` only to a place with a larger surprisal; with an equal one, `best` stays at the first.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.md(r"""
    ### Exercise 3. Three rare words

    Use the link between surprisal and reading time.
    """)
    return


@app.cell(hide_code=True)
def choice_steps_cell():
    choice_steps = L.choice(
        "steps",
        question="Three words have the probabilities 0.1, 0.01 and 0.001 in their context. If reading time grows in a straight line with surprisal, how do their reading times compare?",
        options={
            "rare": "The last two take about as long: both are rare",
            "right": "Each takes the same extra time more than the one before",
            "hundred": "The last takes 100 times as long as the first",
            "same": "All three take about as long, since readers only slow down at words they did not expect at all",
        },
        correct="right",
        why={
            "right": "Right: their surprisals are about 2.3, 4.6 and 6.9 nats, each 2.3 more than the one before, so each word takes the same extra time. What would a word with a probability of 0.0001 add?",
            "rare": "Their surprisals are about 4.6 and 6.9 nats: as far apart as 2.3 and 4.6. Does reading time follow the probability or the surprisal?",
            "hundred": "A probability 100 times as small does not give 100 times the surprisal: minus the log grows by about 2.3 for each factor of 10. How do 2.3, 4.6 and 6.9 compare?",
            "same": "Smith and Levy found the effect over six orders of magnitude in predictability, not only at the rarest words. What are the surprisals of the three words?",
        },
    )
    choice_steps
    return (choice_steps,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en), babies looked longer at what they did not expect; readers spend longer on a word they did not expect, and surprisal measures how unexpected it is. It is the surprise of [How good is a language model?](/course/open/lm-nll?lang=en), for one word in its context. In *Language in the brain: Broca, Wernicke and the language network*, you see which parts of the brain do this work, and what happens when one of them is damaged.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_steps, result_stumble, result_surprisals):
    L.wrap_up(result_surprisals, result_stumble, choice_steps)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
