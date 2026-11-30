# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-language-debates. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-language-debates", "en")
    C = L.checks   # the made-up words a day of a child, heard and orders, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Language in the brain: Broca, Wernicke and the language network](/course/open/cog-language-in-the-brain?lang=en), and one about [Log scales and power laws](/course/open/math-log-scales?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_double():
    quick_double = L.choice(
        "quick-double",
        question="In a made-up group, patient A has speaking impaired and understanding intact, and patient B has understanding impaired and speaking intact. What do A and B show together?",
        options={
            "harder": "That speaking is the harder task",
            "right": "A double dissociation of speaking and understanding",
            "one": "A single dissociation, since each patient has one ability impaired",
            "where": "Exactly where in the brain speaking and understanding each sit, down to the area",
        },
        correct="right",
        why={
            "right": "Right: each patient alone is a single dissociation, and the two have the reverse patterns, so \"speaking is harder\" cannot explain both. In this lesson, you ask a question about language that patients cannot answer: how much of it comes with the genes.",
            "harder": "Then B would have speaking impaired too, and B speaks well. What do the two reverse patterns show together? See [Language in the brain: Broca, Wernicke and the language network](/course/open/cog-language-in-the-brain?lang=en).",
            "one": "Each patient alone is a single dissociation; with the reverse patterns, the two together show more. What do they show? See [Language in the brain: Broca, Wernicke and the language network](/course/open/cog-language-in-the-brain?lang=en).",
            "where": "A double dissociation shows that two abilities do not rest on exactly the same parts of the brain, not where each one sits. What do A and B show? See [Language in the brain: Broca, Wernicke and the language network](/course/open/cog-language-in-the-brain?lang=en).",
        },
    )
    quick_double
    return (quick_double,)


@app.cell(hide_code=True)
def quick_check_factor():
    quick_factor = L.choice(
        "quick-factor",
        question="On a log scale, the ticks 1, 10, 100 and 1,000 lie at equal steps. One bar ends three steps further than another. How many times as large is the amount it shows?",
        options={
            "three": "3 times, one for each step",
            "thirty": "30 times, ten for each step",
            "right": "1,000 times: a factor of 10 per step",
            "start": "That depends on where the bars begin, so the steps alone do not tell",
        },
        correct="right",
        why={
            "right": "Right: each step is a factor of 10, so three steps are 10 × 10 × 10 = 1,000. In this lesson, you count such steps between the words a child hears and the tokens a language model reads.",
            "three": "On a log scale, a step does not add 1; it multiplies. By how much? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
            "thirty": "Ten for each step would add the factors up; on a log scale, they multiply. What is 10 × 10 × 10? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
            "start": "On a log scale, equal steps are equal factors, wherever they begin. What is the factor for three steps? See [Log scales and power laws](/course/open/math-log-scales?lang=en).",
        },
    )
    quick_factor
    return (quick_factor,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A child learns a language in a few years, without lessons, from what the people around the child say. How can that work? Noam Chomsky argued that what a child hears is far too little to learn grammar from, so part of grammar must be innate. Others think a child can learn far more from what it hears than that argument assumes. Language models give the debate a new turn: they learn grammar from text alone, but from much more text than any child hears. And a second old question asks the reverse: does the language you speak shape how you think? In this lesson, you meet universal grammar, the poverty of the stimulus, the critical period and linguistic relativity. With Python, you add up the words a child hears in ten years, and count the steps of 10 between that and what a language model reads.

    **An everyday example.** A toddler says "I goed" or "two mouses". Nobody said those words to the child: the child made a rule for the past tense and for plurals, and used it too widely. Children do not only copy what they hear; they build rules.
    """)
    return


@app.cell(hide_code=True)
def predict_gap():
    guess_gap = L.guess(
        "gap",
        question="A child hears 2 to 7 million words a year. Qwen3, the family of Qwen3-0.6B, the course's chat model, read about 36 trillion tokens. How many times as much is that as a child hears in ten years? Answer before you read on.",
        options={
            "ten": "About 10 times as much",
            "thousand": "About 1,000 times as much",
            "right": "Hundreds of thousands of times as much, or more",
            "less": "Less: a child hears more words, because a child listens all day, every day",
        },
        reveal="**Hundreds of thousands of times as much, or more.** Ten years at 2 to 7 million words a year is 20 to 70 million words. 36 trillion divided by 70 million is about 514,000; divided by 20 million, 1.8 million. Michael Frank (2023) counts \"a difference of up to five orders of magnitude in language input between LLMs and human children\", with GPT-3 among the models; Qwen3 read more than 70 times as much as GPT-3.",
    )
    guess_gap
    return (guess_gap,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Universal grammar.** In the words of the English Wikipedia: "Universal grammar (UG), in modern linguistics, is the theory of the innate biological component of the language faculty", "usually credited to Noam Chomsky". The genes would not give a child English or Dutch, but a frame that every human language fits in; what the child hears fills in which language it is. "The theory of universal grammar remains a subject of debate among linguists."

        **The poverty of the stimulus.** Chomsky used the term in the book Rules and Representations (1980). The **poverty of the stimulus** is the claim "that children are not exposed to rich enough data within their linguistic environments" to learn every feature of their language without help that is built in. A classic example concerns yes–no questions in English. Take "The man who is tall is happy." (the lesson's own example). A rule on the order of the words, "move the first *is* to the front", gives "Is the man who tall is happy?", which is wrong. A rule on structure first sees *the man who is tall* as one part and moves the *is* after that part: "Is the man who is tall happy?". According to the argument, children "only make mistakes compatible with rules targeting hierarchical structure even though the examples which they encounter could have been generated by a simpler rule that targets linear order." From that, the argument concludes that "children are born knowing that grammatical rules involve hierarchical structure, even though they have to figure out what those rules are." The evidence is disputed: "The empirical basis of poverty of the stimulus arguments has been challenged by Geoffrey Pullum and others", and "some recurrent neural network architectures are able to learn hierarchical structure without an explicit constraint."

        **A critical period.** The critical period hypothesis "claims a person can achieve native-like fluency in a language only before a certain age." Wilder Penfield and Lamar Roberts proposed it in 1959, and Eric Lenneberg made it widely known in 1967, with the book Biological Foundations of Language: "if no language is learned by puberty, it cannot be learned in a normal, functional sense." And: "adult second-language learners nearly always retain an immediately identifiable foreign accent". In 2018, Joshua Hartshorne, Josh Tenenbaum and Steven Pinker measured the period for grammar with a quiz of 10 minutes online, "Which English?", which 669,498 people took: "grammar-learning ability remains strong until age 17 or 18, at which point it drops." For the grammar of a native speaker, you "should start by about 10 years old." Why the period ends is not known: "It's possible that there's a biological change. It's also possible that it's something social or cultural." A clock in the brain would fit a program for language in the genes; a change in how adults live and learn would not need one.

        **What language models add.** A language model learns from text alone, without a grammar built in. BLiMP, a benchmark of Alex Warstadt and colleagues (2020), tests whether it learns grammar anyway: it "consists of 67 individual datasets, each containing 1,000 minimal pairs", such as "The cats annoy Tim." and "The cats annoys Tim.". A model scores a pair when it "assigns a higher probability to the acceptable sentence". GPT-2 "performs 8 points below humans overall": a model without universal grammar learns much of English grammar. That does not settle the debate, because the model read far more. In the words of the BabyLM challenge, "Children are exposed to 2M-7M words per year", after an estimate of Gilkerson and colleagues (2017). GPT-3 read 500 billion tokens, and Qwen3 about 36 trillion. "Training datasets are typically measured in tokens, a metric that includes words but also punctuation", so tokens and words compare only roughly, in orders of magnitude:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The child's bar is faint up to 20 million and solid from 20 to 70 million: 2 to 7 million words a year, for ten years. Each grid line is a step of 10. Michael Frank (2023) counts "a difference of up to five orders of magnitude in language input between LLMs and human children". A model that needed that much shows that grammar can be learned from text; whether it can be learned from what a child hears, the model does not show. The BabyLM challenge therefore asks models to learn from about 100 million words, or from 10 million.

        **Linguistic relativity.** The second question goes the other way: not where language comes from, but what it does to thinking. "Linguistic relativity asserts that language influences worldview or cognition." It is named after Edward Sapir and Benjamin Lee Whorf, as the Sapir–Whorf hypothesis. In its strong form, *linguistic determinism*, your language determines what you can think; that form "has fallen out of acceptance by contemporary linguists". For a weaker form, "research has produced positive empirical evidence". An example: "Unlike English, Russian makes an obligatory distinction between lighter blues ("goluboy") and darker blues ("siniy")." Jonathan Winawer and colleagues (2007) showed 26 Russian and 24 English speakers three squares of blue, and asked as fast as possible which of the bottom two matched the top one. Russian speakers were faster when the two blues had different Russian names; English speakers, tested on the same squares, showed no such advantage in any version of the task. While the Russian speakers kept eight digits in mind, their advantage was gone; while they kept a pattern in a grid of 4 by 4 in mind, it stayed: the advantage "was eliminated by a verbal, but not a spatial, dual task." Both groups told the blues apart; the names made the Russian speakers faster, while the words were free to use.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **universal grammar** | YOO-nih-VUR-sul GRAM-er | the theory that part of the ability for grammar is innate and the same in all people, so that a child only has to learn what differs between languages | — |
        | **poverty of the stimulus** | POV-er-tee uv thuh STIM-yuh-lus | the argument that the language a child hears is too little and too poor to learn its grammar from, so that part of the grammar must be innate | — |
        | **linguistic relativity** | ling-GWIS-tik rel-uh-TIV-ih-tee | the idea that the language you speak influences how you think and perceive; in its strong form, that it determines it | — |
        """),
        L.watch_out("A language model that learns grammar from text alone shows that much of grammar can be learned from text. It does not show how a child learns it: the model read hundreds of thousands of times as much as a child hears."),
        L.watch_out("The weak form of linguistic relativity says that a language makes some tasks faster or slower. It does not say that you cannot think what your language has no word for: the English speakers told the two blues apart as well."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare the words a child hears with what a language model reads:

    1. For each year, multiply the words a day by 365: the words of that year.
    2. Add the years up: the words heard by that age.
    3. Divide what the model read by what the child heard: how many times as much.
    4. Take the log with base 10 of that factor: the number of steps of 10 between the two on a log scale, the orders of magnitude.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1, 3 and 4 for one year at 10,000 words a day, against the 500 billion tokens of GPT-3. Python lets you write `500_000_000_000` for 500 billion: the underscores only make the number easier to read. `math.log10` gives the log with base 10 of one number, as `np.log10` does. Run the cell.
    """)
    return


@app.cell
def example_year():
    import math

    year = 365 * 10000
    gpt3 = 500_000_000_000
    print(year)
    print(gpt3 / year)
    print(math.log10(gpt3 / year))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    One year at 10,000 words a day is `3650000` words. GPT-3 read about 137,000 times as much, which is `5.13...` steps of 10. In Exercise 1, you add up the years of a child whose words a day change from year to year; in Exercise 2, you write the count of steps of 10 as a function.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_heard():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Ten years of words

        `heard(per_day)` gets a list with the words a child hears a day, one number for each year of age, such as the made-up `PER_DAY`: 5,000 words a day in the first year, 8,000 in the second, up to 16,000 in the tenth. It gives back how many words the child hears in all those years together. `total` starts at 0, and the loop `for words in per_day` goes through the years one by one: `words` is the words a day of that year. Replace the `...` with the words the child hears in that year.

        The check calls `heard(STEADY)`, ten years of 10,000 words a day, which should give `36500000`. Then `heard([20000, 20000])` and `heard([7000])`, and then `heard(PER_DAY)` and other lists, among them an empty list.
        """),
        L.task("Write the words of one year, and let the loop add them up."),
    ])
    return


@app.cell(hide_code=True)
def exercise_heard():
    box_heard = L.code_box("heard", lines=6)
    box_heard
    return (box_heard,)


@app.cell(hide_code=True)
def check_heard(box_heard):
    result_heard = L.check("heard", box_heard.value)
    result_heard
    return (result_heard,)


@app.cell(hide_code=True)
def hints_heard():
    L.hints(
        "heard",
        [
            "`words` is how many words the child hears on one day of this year, and `total` should grow by the words of the whole year. A year has 365 days, and `*` multiplies.",
            "Check by hand with `heard([7000])`: one year at 7,000 words a day. What should `total` be after the loop? The check expects `2555000`.",
            "`        total = total + ___`",
        ],
        why="`365 * words` is the words of one year: 365 days of `words` words. The loop adds the years up.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_orders():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Steps of 10

        `orders(child, model)` gets how many words a child heard and how many words or tokens a model read, and gives back how many orders of magnitude lie between them: the number of steps of 10 on a log scale. `ratio` is how many times as much the model read. Replace the `...` with the log with base 10 of `ratio`; `import math` gives you `math.log10`.

        The check calls `orders(1000000, 1000000000)`, which should give `3.0`: a thousand times as much is three steps of 10. Then `orders(10, 1000000)`, which should give `5.0`, and `orders(100, 100)`, which should give `0.0`. Then `orders(CHILD, QWEN3)` and other amounts: `CHILD` is the 45,260,000 words of `PER_DAY`, `QWEN3` the 36 trillion tokens of Qwen3, `GPT3` the 500 billion of GPT-3 and `BABYLM` the 100 million words of the BabyLM dataset.
        """),
        L.task("Write the number of steps of 10 between the child and the model."),
    ])
    return


@app.cell(hide_code=True)
def exercise_orders():
    box_orders = L.code_box("orders", lines=7)
    box_orders
    return (box_orders,)


@app.cell(hide_code=True)
def check_orders(box_orders):
    result_orders = L.check("orders", box_orders.value)
    result_orders
    return (result_orders,)


@app.cell(hide_code=True)
def hints_orders():
    L.hints(
        "orders",
        [
            "`ratio` is how many times as much the model read, and `math.log10` gives how many steps of 10 make a number: 3 for 1,000. `math` is imported at the top of the box.",
            "Check by hand with `orders(1000000, 1000000000)`: `ratio` is 1,000, three steps of 10. Which call on `ratio` gives `3.0`?",
            "`    return ___`",
        ],
        why="`math.log10(ratio)` counts the steps of 10 in `ratio`: the orders of magnitude between the child and the model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_relativity():
    mo.md(r"""
    ### Exercise 3. What do the blues show?

    Use what Winawer and colleagues found.
    """)
    return


@app.cell(hide_code=True)
def choice_relativity_cell():
    choice_relativity = L.choice(
        "relativity",
        question="Winawer and colleagues (2007) found that Russian speakers told a light and a dark blue apart faster when the two had different names, goluboy and siniy; a task with words took that advantage away, and English speakers had no such advantage. Which form of linguistic relativity does this support?",
        options={
            "strong": "The strong form: without the two names, people cannot see the two blues as different",
            "right": "A weak form: names for colors speed up telling them apart, while the words are in use",
            "eyes": "Neither: Russian speakers simply have sharper eyes for blue",
            "grammar": "Universal grammar: all languages divide the colors the same way, so the effect is the same everywhere",
        },
        correct="right",
        why={
            "right": "Right: the names gave Russian speakers an advantage, and a task with words took it away; English speakers told the blues apart too, without the advantage. Language influences thinking here without limiting it. Could a language model, which learns only from words, help to test such ideas?",
            "strong": "English speakers, with one word for both blues, did the same task; they were only not faster across the boundary. What does that leave of the strong form?",
            "eyes": "Sharper eyes would not depend on a task with words: while Russian speakers kept digits in mind, the advantage was gone, and with a grid in mind it stayed. What does the advantage depend on?",
            "grammar": "Russian and English divide the blues differently: Russian has two names where English has one. Which form of linguistic relativity fits a difference between the two groups?",
        },
    )
    choice_relativity
    return (choice_relativity,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Language in the brain: Broca, Wernicke and the language network](/course/open/cog-language-in-the-brain?lang=en), you saw where language works in the brain; here, you asked where it comes from, and what it does to thinking. With [Log scales and power laws](/course/open/math-log-scales?lang=en), the gap between a child and a language model fits in one picture: almost six steps of 10. In *Senses, and combining them*, you leave language for the senses: how the brain combines seeing, hearing and touch.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_relativity, result_heard, result_orders):
    L.wrap_up(result_heard, result_orders, choice_relativity)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
