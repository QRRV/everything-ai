# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-forgetting-curve. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-forgetting-curve", "en")
    C = L.checks   # the course's savings and recall, Ebbinghaus's savings, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en) and [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_memory():
    quick_memory = L.choice(
        "quick-memory",
        question="Which memory keeps the events you lived through, such as your last birthday?",
        options={
            "working": "Working memory",
            "right": "Episodic memory",
            "semantic": "Semantic memory, for facts and meanings",
            "priming": "Priming, since an event you lived through comes back faster without your noticing",
        },
        correct="right",
        why={
            "right": "Right: episodic memory keeps events with when and where. In this lesson, you see how fast what you learned fades, and what helps to keep it.",
            "working": "Working memory holds a few chunks while you use them, not last year's events. Which memory keeps events with when and where? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
            "semantic": "Semantic memory keeps facts and meanings, without the moment you learned them. Which memory keeps events with when and where? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
            "priming": "Priming works without your noticing, for words and objects. Which memory keeps the events you lived through? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
        },
    )
    quick_memory
    return (quick_memory,)


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="What does `np.log2(8)` give?",
        options={
            "half": "`4.0`",
            "right": "`3.0`, since 2 × 2 × 2 is 8",
            "square": "`64.0`",
            "natural": "`2.079…`, the log with base e, since a log always uses base e",
        },
        correct="right",
        why={
            "right": "Right: `np.log2` asks which power of 2 gives 8, and that is 3. In this lesson, the number of halvings is such an exponent.",
            "half": "`4.0` is 8 divided by 2. How many times do you multiply 2 by itself to get 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "square": "`64.0` is 8 times 8. Which exponent of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "natural": "`np.log` uses base e, and `np.log2` uses base 2. Which exponent of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    You study for an exam, and a month later much of it is gone. How fast memory fades, and what slows that down, has been measured since 1885. Apps that teach languages use such measurements to decide when you see a word again, and language models show a pattern that psychologists know from lists of words: what stands in the middle gets missed. In this lesson, you meet the forgetting curve, the serial position effect, and two ways to remember for longer: spreading your study out and testing yourself. With Python, you compute savings as Ebbinghaus did, and the chance to recall a word in a model that Duolingo used.

    **An everyday example.** The night before a test, you read your notes three times. The next morning, you know them; a month later, little is left.
    """)
    return


@app.cell(hide_code=True)
def predict_tests():
    guess_tests = L.guess(
        "tests",
        question="In 2006, Henry Roediger and Jeffrey Karpicke gave 180 participants a short text in four rounds. One group read the text four times (SSSS), one group read it three times and then wrote down what it remembered (SSST), and one group read it once and then wrote down what it remembered three times (STTT). Which group remembered the most a week later? Answer before you think it through.",
        options={
            "ssss": "SSSS, reading four times",
            "ssst": "SSST",
            "right": "STTT, reading once and recalling three times",
            "same": "All three about the same, since all three groups read the same text",
        },
        reveal="**STTT.** A week later, the STTT group recalled 61% of the text, the SSST group 56% and the SSSS group 40%. After 5 minutes, the order was the other way round: SSSS 83%, SSST 78% and STTT 71%. Asked how well they would remember the text a week later, on a scale from 1 (not very well) to 7 (very well), the SSSS group gave 4.8 and the STTT group 4.0. In the words of the authors: \"Testing is a powerful means of improving learning, not just assessing it.\"",
    )
    guess_tests
    return (guess_tests,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Learning and relearning.** Hermann Ebbinghaus learned lists of nonsense syllables, made of consonants and vowels. The only subject was Ebbinghaus: "The tests were all made upon myself and have primarily only individual significance." A list counted as learned when "a series could be recited at the first attempt, without hesitation, at a certain rate, and with the consciousness of being correct." After a delay, Ebbinghaus learned the same list again: "The second learning requires noticeably less time or a noticeably smaller number of repetitions than the first." The time saved shows what memory kept. In the words of Jaap Murre and Joeri Dros (2015): "Savings is defined as the relative amount of time saved on the second learning trial as a result of having had the first." Take a list that costs 25 minutes to learn and 20 minutes to relearn: 5 of the 25 minutes are saved, so the savings are 0.2, or 20%. And: "If it takes just as long to relearn the list as it took to learn it originally, then savings is 0."

        **The curve.** Murre and Dros list Ebbinghaus's savings: 0.582 after 20 minutes, 0.442 after 1 hour, 0.358 after 9 hours, 0.337 after 1 day, 0.278 after 2 days, 0.254 after 6 days and 0.211 after 31 days. The savings drop fast in the first hour and then more and more slowly: that shape is the **forgetting curve**. In 1885, Ebbinghaus described it with a formula, with the time `t` in minutes and the logarithm with base 10; in Python, `1.84 / (np.log10(t) ** 1.25 + 1.84)`. In 2015, Murre and Dros repeated the experiment: "One subject spent 70 hours learning lists and relearning them", and "The results are similar to Ebbinghaus' original data." Both sets of savings are high after a day: "savings after 1 day (or 2 days) seems higher than expected."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **First and last.** Which words of a list do you recall? In the words of the English Wikipedia article, the **serial position effect** is "the tendency of a person to recall the first and last items in a series best, and the middle items worst." The article goes on: "people tend to begin recall with the end of the list, recalling those items best (the recency effect)." And: "Among earlier list items, the first few items are recalled more frequently than the middle items (the primacy effect)." One suggested reason: the first items "are most effectively stored in long-term memory", and the last items "are still present in working memory when recall is solicited." A task in between, such as sums, "if exceeding 15 to 30 seconds in duration, can cancel out the recency effect." (Bjork and Whitten, 1974).

        Language models show a similar curve. In *Lost in the Middle: How Language Models Use Long Contexts* (2024), Nelson Liu and colleagues put the information that answers a question at different places in a long prompt: "performance is often highest when relevant information occurs at the beginning or end of the input context", and it "significantly degrades when models must access relevant information in the middle of long contexts". The authors make the link themselves: "The U-shaped curve we observe in this work has a connection in psychology known as the serial-position effect". In the lesson's own reading, the shape is alike and the causes need not be: a model does not rehearse, and nothing in its prompt fades with time.

        **Spreading it out.** In the words of the English Wikipedia article: "The spacing effect demonstrates that learning is more effective when study sessions are spaced out." That is the **spacing effect**. Nicholas Cepeda and colleagues (2006) gathered the research: "This review found 839 assessments of distributed practice in 317 experiments located in 184 articles." According to the Wikipedia article, in that review "participants who used spaced practice on memory tasks outperformed those using massed practice in 259 out of 271 cases." How long should the gap be? In 2008, Cepeda and colleagues taught "more than 1,350 individuals" a set of facts, gave a review "after a gap of up to 3.5 months", and a final test up to a year later. "The optimal gap increased as test delay increased.": the best gap was about 20 to 40% of the delay for a test a week later, and about 5 to 10% for a test a year later.

        **Testing yourself.** Recalling something makes it last longer than reading it again: the **testing effect**. In the first experiment of Roediger and Karpicke (2006), with 120 participants, a week later "The tested group recalled 56% of the material, whereas the restudy group recalled only 42%". In their words: "Testing has a powerful effect on long-term retention."

        **A forgetting curve in an app.** Burr Settles and Brendan Meeder (2016) built a model for Duolingo: "We present half-life regression (HLR), a novel model for spaced repetition practice". They wrote: "Central to the theory of memory is the Ebbinghaus model, also known as the forgetting curve (Ebbinghaus, 1885)." In their model, the chance to recall a word `days` days after the last practice is 2 to the power minus `days` divided by `half_life`, the half-life of that word for that learner. After one half-life, the chance is 0.5; after two, 0.25. The model estimates the half-life from how often a learner saw a word and got it right or wrong. The data: "12.9 million student-word lesson and practice session traces". In a test with users, "HLR was able to improve Duolingo daily student engagement by 12% in an operational user study."

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **forgetting curve** | for-GET-ing KURV | a graph of how much of what was learned is still kept as time since learning passes: it drops steeply at first and then levels off | `savings(first, second)` |
        | **serial position effect** | SEER-ee-ul puh-ZISH-un ih-FEKT | the finding that people recall the first and the last items of a list best, and the items in the middle worst | — |
        | **spacing effect** | SPAY-sing ih-FEKT | the finding that study spread over several sessions with time between them is remembered longer than the same amount of study in one session | — |
        | **testing effect** | TES-ting ih-FEKT | the finding that recalling something from memory, as in a test, makes it last longer than studying it again for the same time | — |
        """),
        L.watch_out("Savings are not the share of a list that you still know. After 31 days, Ebbinghaus's savings were 0.211: relearning took 21% less time than the first learning. How many syllables were still there, the savings do not say."),
        L.watch_out("In AI, *catastrophic forgetting* means something else: a network that is trained on a new task and loses its skill on earlier tasks. The forgetting curve is about people, and about time."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure a forgetting curve with savings, as Ebbinghaus did:

    1. Learn a list until you can say it once without a mistake, and note the time it took.
    2. Wait for a fixed delay, such as 20 minutes, a day or a month.
    3. Learn the same list again, to the same standard, and note the time again.
    4. Divide the time saved by the time of the first learning: those are the savings.
    5. Repeat with new lists for other delays, and draw the savings against the delay, on an axis in factors of ten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 4 of the recipe for Ebbinghaus's point after 20 minutes, and the formula of 1885 at three delays. The times of 1000 and 418 seconds are made up for this lesson, chosen so that the savings match Ebbinghaus's. `np.log10` gives the logarithm with base 10, and `**` raises it to the power 1.25. Run the cell.
    """)
    return


@app.cell
def example_savings():
    import numpy as np

    learn = 1000
    relearn = 418
    print(learn - relearn, (learn - relearn) / learn)
    for minutes in [19, 1440, 44640]:
        curve = 1.84 / (np.log10(minutes) ** 1.25 + 1.84)
        print(minutes, round(curve, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Of the `1000` seconds, `582` are saved: savings of `0.582`, Ebbinghaus's value after 20 minutes. The formula gives `0.575` after 19 minutes, `0.304` after a day, `1440` minutes, and `0.212` after 31 days, `44640` minutes; Ebbinghaus measured 0.337 after a day and 0.211 after 31 days. In Exercise 1, you write the savings as a function.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_savings():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Savings

        `savings(first, second)` gets the time of the first learning, `first`, and the time of relearning, `second`, in the same unit, and gives back the savings: the share of the first learning time that relearning saved. `saved` is the time saved. Replace the `...` with the savings.

        The check calls `savings(25, 20)`, which should give `0.2`, `savings(1000, 418)`, which should give `0.582`, and `savings(900, 900)`, which should give `0.0`. Then other times, among them one in which relearning takes longer than the first learning. The picture runs your function with a first learning of 1000 seconds and the seven made-up relearning times, and puts each result at its delay.
        """),
        L.task("Write the savings."),
    ])
    return


@app.cell(hide_code=True)
def exercise_savings():
    box_savings = L.code_box("savings", lines=4)
    box_savings
    return (box_savings,)


@app.cell(hide_code=True)
def check_savings(box_savings):
    result_savings = L.check("savings", box_savings.value)
    result_savings
    return (result_savings,)


@app.cell(hide_code=True)
def hints_savings():
    L.hints(
        "savings",
        [
            "Savings are a share: the time saved, divided by the time it is a share of. Write the division with `saved` and `first`.",
            "Check by hand with `savings(25, 20)`: `saved` is 5, and 5 of the 25 minutes is 0.2. Which time goes below the line?",
            "`    return ___`",
        ],
        why="`saved / first` is the time saved as a share of the first learning time: 0 when relearning takes just as long, 1 when the list is still known at once, and below 0 when relearning takes longer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The chance to recall

        `recall(days, half_life)` gives the chance to recall a word `days` days after the last practice, in the model of Settles and Meeder: the chance halves with every `half_life` days that pass. `halvings` is the number of half-lives that have passed. Replace the `...` with the chance after `halvings` halvings, with `**`.

        The check calls `recall(0, 5)`, which should give `1.0`, `recall(7, 7)`, which should give `0.5`, and `recall(10, 5)`, which should give `0.25`. Then other days and half-lives, some of them not a whole number of half-lives. The picture runs your function on the lesson's own schedule: reviews on days 0, 1, 3, 7 and 15, with a half-life that starts at 1 day and doubles after each review.
        """),
        L.task("Write the chance after the halvings."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recall():
    box_recall = L.code_box("recall", lines=4)
    box_recall
    return (box_recall,)


@app.cell(hide_code=True)
def check_recall(box_recall):
    result_recall = L.check("recall", box_recall.value)
    result_recall
    return (result_recall,)


@app.cell(hide_code=True)
def hints_recall():
    L.hints(
        "recall",
        [
            "Halving once is multiplying by 0.5; halving several times is a power of 0.5, or a power of 2 with a minus sign. `**` raises a number to a power, and `halvings` counts the halvings.",
            "Check by hand with `recall(10, 5)`: `halvings` is 2, and 1 halved twice is 0.25. With `recall(0, 5)`, `halvings` is 0, and any number to the power 0 is 1. Which power of 2 is 0.25?",
            "`    return ___`",
        ],
        why="`2 ** -halvings` is 1 divided by 2 to the power `halvings`: 1 right after practice, 0.5 after one half-life, 0.25 after two, and values in between for parts of a half-life. `0.5 ** halvings` gives the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_middle():
    mo.md(r"""
    ### Exercise 3. First, middle and last

    Use the serial position effect on a language model.
    """)
    return


@app.cell(hide_code=True)
def choice_middle_cell():
    choice_middle = L.choice(
        "middle",
        question="Liu and colleagues put the information that answers a question at different places in a long prompt. Where did the models use it worst?",
        options={
            "start": "At the start of the prompt",
            "right": "In the middle",
            "end": "At the end of the prompt",
            "nowhere": "Nowhere in particular, since a model reads its whole prompt at once",
        },
        correct="right",
        why={
            "right": "Right: performance \"significantly degrades when models must access relevant information in the middle of long contexts\". Which words of a list do people recall worst?",
            "start": "At the start, performance was often highest, as with the first items of a list. Where in the prompt did it drop?",
            "end": "At the end, performance was often highest, as with the last items of a list. Where in the prompt did it drop?",
            "nowhere": "The place made a large difference, with a U-shaped curve. Where is the bottom of a U?",
        },
    )
    choice_middle
    return (choice_middle,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en), working memory and long-term memory were stores; here, the serial position effect shows both at work in one list, and the forgetting curve shows how long-term memory fades. With [Exponents and logarithms](/course/open/math-exp-log?lang=en), you used logs and powers; here, an axis in factors of ten shows a month in one picture, and a power of 2 gives the chance to recall. In *Concepts and categories: prototypes and exemplars*, you see how people sort things into kinds.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_middle, result_recall, result_savings):
    L.wrap_up(result_savings, result_recall, choice_middle)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
