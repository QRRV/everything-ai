# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-statistical-turn. Route: course/route/lessen/mens.yaml. Checks, the sentences and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-statistical-turn", "en")
    C = L.checks   # the example sentences, the course's rule and counter, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en) and [A bigram model by counting](/course/open/lm-bigram-counts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_networks():
    quick_networks = L.choice(
        "quick-networks",
        question="In the 1980s, the connectionists put something else in the place of rules written by hand. What?",
        options={
            "right": "Networks of simple units, with weights learned from examples",
            "logic": "Rules in logic, which the computer proves step by step",
            "bigger": "Bigger lists of rules, written by more experts",
            "brain": "Copies of real brains, neuron by neuron, grown in a lab and read out by a computer",
        },
        correct="right",
        why={
            "right": "That is connectionism: knowledge in the weights between simple units, and learning by adjusting those weights. In this lesson, AI leaves the rules by a second road: counting in data.",
            "logic": "Rules in logic were the road of the expert systems, the road the connectionists turned away from. Where did a network keep what it knew? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
            "bigger": "More rules made the bottleneck worse, since every rule still came from a person. Where did a network keep its knowledge instead? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
            "brain": "The connectionists built models with simple units on computers; nobody grew brains. What did their networks learn, and from what? See [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en).",
        },
    )
    quick_networks
    return (quick_networks,)


@app.cell(hide_code=True)
def quick_check_bigram():
    quick_bigram = L.choice(
        "quick-bigram",
        question="In a text of 1,000 letters, the letter `q` comes 50 times before another letter, and 30 of those times the next letter is `u`. What probability does a bigram model by counting give to `u` after `q`?",
        options={
            "count": "30",
            "flip": "50 / 30 ≈ 1.67",
            "right": "30 / 50 = 0.6",
            "all": "30 / 1000 = 0.03",
        },
        correct="right",
        why={
            "right": "The count of the pair, divided by the count of all pairs that start with `q`. In this lesson, you count pairs of words instead of letters.",
            "count": "30 is how often the pair came by, not yet a probability. What do you divide it by, so that all the probabilities after `q` add up to 1? See [A bigram model by counting](/course/open/lm-bigram-counts?lang=en).",
            "flip": "A probability is never above 1. Which count goes on top: the pair `qu`, or all pairs that start with `q`? See [A bigram model by counting](/course/open/lm-bigram-counts?lang=en).",
            "all": "That divides by every letter of the text, not by the pairs that start with `q`. Which letters can come right after a `q`? See [A bigram model by counting](/course/open/lm-bigram-counts?lang=en).",
        },
    )
    quick_bigram
    return (quick_bigram,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Nobody wrote the rules of a language model: it learned which words go together from a huge amount of text. That way of building AI is younger than it looks. Until the late 1980s, most AI ran on rules written by hand. Then, first in speech and in translation, systems that counted in data began to beat the rules, and they got better whenever they got more data. In this lesson, you solve one small task both ways, with a rule and by counting, and see which of the two gets better when you add examples.

    **An everyday example.** `then` or `than`? After `taller` it is `than`, and after `and` it is `then`: easy rules. But `see you later then` ends in `then`, while `later than usual` takes `than`. Someone who has read a lot of English just knows. Could a computer learn it the same way, by reading instead of from rules?
    """)
    return


@app.cell(hide_code=True)
def predict_data():
    guess_data = L.guess(
        "more-data",
        question="In 2001, Michele Banko and Eric Brill trained four different methods to choose between words that people mix up, such as `then` and `than`. They gave each method more and more example text, up to a billion words. What did they find?",
        options={
            "stop": "Every method stopped getting better after about ten million words",
            "right": "Every method kept getting better, and more text helped more than a better method",
            "complex": "Only the most complex method kept getting better; the others stayed where they were",
            "worse": "The simplest method got worse with more text, because it could not keep so many examples apart, and the others caught up",
        },
        reveal="**Every method kept getting better.** At a billion words, none of the curves had leveled off, and more text helped more than switching to another method. In Exercise 2, you see the same on a small scale: your counter makes fewer mistakes with every example it gets, and the rule of Exercise 1 stays where it is.",
    )
    guess_data
    return (guess_data,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Rules hit a limit.** As you saw in *Expert systems and the boom of the 1980s*, rules came out of the heads of experts, one by one, and every new case asked for a new rule. Language made this even harder: nearly every rule of grammar has exceptions, and the exceptions have exceptions of their own.

        **Counting speech at IBM.** From 1972 to 1993, Frederick Jelinek led the speech recognition group at IBM. Instead of asking linguists for rules, the group treated recognizing speech as a question of probability: which words fit the sounds, and which words are likely to follow each other? Those probabilities came from counting in a lot of text, much as you counted pairs of letters in [A bigram model by counting](/course/open/lm-bigram-counts?lang=en). By 1984, the group had built Tangora, a system that typed out dictated words. A remark from the 1980s, often attributed to Jelinek, sums up the mood: "Every time I fire a linguist, the performance of the speech recognizer goes up" (the exact words vary).

        **Translation from pairs of sentences (1990).** Canada publishes the debates of its parliament, the Hansards, in English and in French, sentence by sentence. In 1990, Peter Brown and seven colleagues at IBM described how a computer can learn to translate from such pairs of sentences: count which words go together across the two languages, with no rules of grammar at all. From 2006, Google's translation service worked the same way, with statistics learned from texts in two languages, until it switched to neural networks in 2016.

        **Spam filters that count words.** In 1998, Mehran Sahami and three colleagues filtered junk email by counting how often each word turns up in junk mail and in normal mail. In 2002, the essay "A Plan for Spam" by Paul Graham made the idea famous: on Graham's own mail, the filter let through fewer than 5 in 1,000 spam messages, and marked no normal message as spam.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **More data, better systems.** A statistical system gets better by getting more data, not more rules. Banko and Brill showed it in 2001, and in 2009 three researchers at Google, Alon Halevy, Peter Norvig and Fernando Pereira, put it in one sentence: "simple models and a lot of data trump more elaborate models based on less data." This change, from the late 1980s on, is called the **statistical turn**: AI turned from rules written by hand to probabilities counted from data. It set the stage for what came next, when the networks of [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en) became the best way to learn from all that data.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **statistical turn** | stuh-TIS-ti-kul | the shift, from the late 1980s on, from AI built on rules written by hand to AI that learns probabilities from data | |
        | `(a, b) in counts` | | `True` when the dict `counts` has the pair `(a, b)` as a key | `("and", "then") in counts` |
        """),
        L.watch_out("Counting replaced rules, not people. People still chose the example text, what to count, and how to judge the answers."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Choosing between `then` and `than` by counting:

    1. Collect example sentences in which people used the two words the way they should be used.
    2. For each gap, write down the word before it and the word in it: a pair such as `("taller", "than")`.
    3. Count each pair in a dict.
    4. For a new gap, look up the word before it: has `than` come after it more often than `then`? Pick that word.
    5. Count the mistakes on new sentences, ones that were not among the examples. Add examples, and count again.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell counts the pairs of seven gaps: for each gap, the word before it and the word in it. It counts them the way you counted pairs of letters in [A bigram model by counting](/course/open/lm-bigram-counts?lang=en), and then looks up one pair. Run the cell.
    """)
    return


@app.cell
def example_pairs():
    _pairs = [("taller", "than"), ("and", "then"), ("more", "than"), ("and", "then"),
              ("later", "then"), ("later", "than"), ("later", "then")]
    _counts = {}
    for _pair in _pairs:
        if _pair in _counts:
            _counts[_pair] = _counts[_pair] + 1
        else:
            _counts[_pair] = 1
    print(_counts)
    print(_counts[("later", "then")])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Each pair is a key of the dict, and its value is how often the pair came by: `later` came twice before `then` and once before `than`. So for `see you later ___`, a counter with these examples would pick `then`. No one told it anything about `later`: it only counted. In Exercise 1, you write the rule; in Exercise 2, the counter.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rule():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A rule written by hand

        `rule(before)` gets the word before the gap, and gives back `"than"` or `"then"`. The first two `if` lines give `"than"` after `more` and after `less`. Replace the `...` with the last two letters of `before`, so that the third `if` gives `"than"` after every word that ends in `er`, such as `taller` and `bigger`. Every other word gets `"then"`.

        The check calls `rule("taller")`, which should give `"than"`, and `rule("and")`, which should give `"then"`. Then other words.
        """),
        L.task("Write the last two letters of `before`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rule():
    box_rule = L.code_box("rule", lines=9)
    box_rule
    return (box_rule,)


@app.cell(hide_code=True)
def check_rule(box_rule):
    result_rule = L.check("rule", box_rule.value)
    result_rule
    return (result_rule,)


@app.cell(hide_code=True)
def hints_rule():
    L.hints(
        "rule",
        [
            "`before` is a string, and a slice of a string gives some of its letters. The slice you need gives the last two, whatever the length of the word.",
            "A slice can count from the end: with a negative number before the colon and nothing after it, it starts that many letters from the end and goes on to the end.",
            "`    if ___ == \"er\":`",
        ],
        why="`if before[-2:] == \"er\":` takes the last two letters of the word: `\"er\"` for `taller`, `\"ss\"` for `less`. It works for a word of any length, and one line covers every word that ends in `er`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_guess():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Counting instead

        `guess(before, counts)` chooses by counting. `counts` is a dict like the one of the worked example: for each pair of a word and `then` or `than`, how often it came by in the examples. `then_count` starts at 0, and becomes how often `then` came after `before`; `than_count` does the same for `than`. A pair that never came by stays 0. Replace the `...` with a test that is true when `than` came after `before` more often than `then`. When the two counts are equal, as for a word the counter has never seen, the function gives back `"then"`.

        The check calls `guess` with `"taller"`, `"and"`, `"later"` and `"purple"`, each time with the counts `{("taller", "than"): 2, ("and", "then"): 3, ("later", "then"): 2, ("later", "than"): 1}`. That should give `"than"`, `"then"`, `"then"` and `"then"`, since `purple` never came by. Then other counts.
        """),
        L.task("Write the test that chooses `\"than\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guess():
    box_guess = L.code_box("guess", lines=11)
    box_guess
    return (box_guess,)


@app.cell(hide_code=True)
def check_guess(box_guess):
    result_guess = L.check("guess", box_guess.value)
    result_guess
    return (result_guess,)


@app.cell(hide_code=True)
def hints_guess():
    L.hints(
        "guess",
        [
            "`than_count` is how often `than` came after `before` in the examples, and `then_count` how often `then` did. The function should give back `\"than\"` only when `than` came more often.",
            "When both counts are 0, as for a word the counter never saw, the test should be false, so that the function goes on to `return \"then\"`. Which comparison of two numbers is false when they are equal?",
            "`    if ___:`",
        ],
        why="`if than_count > then_count:` picks the word that came more often after `before`. A tie, such as a word the counter never saw, goes to `\"then\"`. The counter knows nothing about `er`, and yet it learns `taller than` from the examples, and `later then` too.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_data():
    mo.md(r"""
    ### Exercise 3. Follow the data

    A sentence from 2009.
    """)
    return


@app.cell(hide_code=True)
def choice_data_cell():
    choice_data = L.choice(
        "data",
        question="In 2009, three researchers at Google wrote: \"simple models and a lot of data trump more elaborate models based on less data.\" What does that mean for a counter like yours?",
        options={
            "rules": "Add a rule for each word it gets wrong, such as `later`",
            "right": "Give it more example sentences before you make its method cleverer",
            "clever": "Make its method cleverer, since more sentences stop helping after a while",
            "less": "Give it fewer example sentences, so that each one counts for more, and let the method fill in the rest on its own",
        },
        correct="right",
        why={
            "right": "More examples are what took your counter past the rule, from 7 mistakes down to 1. A cleverer method can still help, as with `later`, where the word after the gap matters, but the data comes first.",
            "rules": "That is the old road: a new rule for every case, written by hand. What made your counter better in Exercise 2?",
            "clever": "In the study of Banko and Brill, more text kept helping, all the way up to a billion words. What helped your counter more?",
            "less": "With fewer examples, your counter made more mistakes, not fewer: it had seen fewer words. What does the sentence put first?",
        },
    )
    choice_data
    return (choice_data,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [A bigram model by counting](/course/open/lm-bigram-counts?lang=en), you counted pairs of letters to predict the next one; in this lesson, pairs of words choose between `then` and `than`, and the same kind of counting carried speech recognition, translation and spam filters from the late 1980s on. In [Neural networks come back: Hopfield, PDP and the prizes decades later](/course/open/hist-connectionist-revival?lang=en), knowledge sat in learned weights; here it sits in counts, and both are learned from data instead of written by hand. In the next lesson, *Hype, winters and bubbles*, you look at the waves of hope and disappointment that run through this whole history.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_data, result_guess, result_rule):
    L.wrap_up(result_rule, result_guess, choice_data)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
