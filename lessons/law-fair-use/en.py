# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-fair-use. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-fair-use", "en")
    C = L.checks   # runs, shared and longest_run, the source text, the outputs, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en) and [Text: strings](/course/open/py-strings?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ross():
    quick_ross = L.choice(
        "quick-ross",
        question="On 29 September 2026, the Court of Appeals for the Third Circuit rejected fair use for ROSS, which copied 2,243 Westlaw headnotes to train a search tool. What did the court stress about that tool?",
        options={
            "generative": "It was generative AI, like a chatbot",
            "abroad": "It was trained outside the US",
            "right": "It was not generative AI, so it wrote no new text",
            "money": "It was free for students and courts, so the court held that ROSS earned nothing from the headnotes it copied",
        },
        correct="right",
        why={
            "right": "Right: the court called it \"no more than an ordinary copyright case\", since ROSS's AI \"would not create any new expression\". How would a court judge a model that does write new text?",
            "generative": "The court stressed the opposite: \"ROSS's AI was not a generative AI\". It found passages in court opinions. What did it not do? See [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en).",
            "abroad": "Where the copying took place was the point in Getty v. Stability AI in London, not in this case in the US. What did the court say about the kind of AI? See [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en).",
            "money": "The point the court stressed was about the kind of AI, not about money. What kind of AI was the tool of ROSS? See [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en).",
        },
    )
    quick_ross
    return (quick_ross,)


@app.cell(hide_code=True)
def quick_check_len():
    quick_len = L.choice(
        "quick-len",
        question="What does `len(\"fair use\")` give?",
        options={
            "seven": "7: a space is not counted",
            "two": "2: one for each word",
            "error": "An error, since a string with a space in it has to be cut into words before `len` can count it",
            "right": "8: the space counts too",
        },
        correct="right",
        why={
            "right": "Right: `len` counts every character of a string, the space included. In this lesson, `.split()` first cuts a text into words: what would `len` count then?",
            "seven": "`len` counts every character, and a space is a character too: f, a, i, r, the space, u, s and e. How many is that? See [Text: strings](/course/open/py-strings?lang=en).",
            "two": "`len` of a string counts characters, not words. How many characters does `\"fair use\"` have? See [Text: strings](/course/open/py-strings?lang=en).",
            "error": "`len` works on any string, spaces and all. How many characters does it count? See [Text: strings](/course/open/py-strings?lang=en).",
        },
    )
    quick_len
    return (quick_len,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en), you saw that an AI copyright case can be about the copies made to train, the copies inside the model, and the copies in the output. In the US, most of these cases come down to one question: is the use fair use? In June 2025, two judges in California answered it for language models trained on books, two days apart. Both rulings were about training; an output that gives a text back word for word is another question. In this lesson, you write functions that cut a text into runs of words, count the runs that an output shares with a source, and find the longest run that the output copies.

    **An everyday example.** A book review that quotes two sentences to make a point is one thing; a website that prints the whole book for free is another. Both copy, but the review adds something of its own and does not take the place of the book.
    """)
    return


@app.cell(hide_code=True)
def predict_bartz():
    guess_bartz = L.guess(
        "bartz",
        question="In June 2025, Judge William Alsup ruled on Anthropic, which trained its model Claude on millions of books, some bought and some downloaded from pirate libraries. Was that fair use? Answer before you read on.",
        options={
            "never": "No: copying whole books is never fair use",
            "right": "Training yes; keeping pirated copies no",
            "all": "Yes, all of it, pirated copies included",
            "court": "The judge did not decide, since only the Supreme Court can rule on fair use for AI, and no case had reached it",
        },
        reveal="**Training yes, pirated copies no.** On 23 June 2025, Judge Alsup found that training Claude on books was \"exceedingly transformative\", and that scanning print books that Anthropic had bought was fair use too: \"Anthropic purchased its print copies fair and square.\" But Anthropic had also downloaded over seven million copies of books from pirate libraries, and \"Creating a permanent, general-purpose library was not itself a fair use excusing Anthropic's piracy.\" Anthropic then settled with the authors: on 20 July 2026, Judge Araceli Martínez-Olguín approved 1.5 billion dollars for about 482,000 works, about 3,000 dollars per work. Two days after Judge Alsup's ruling, Judge Vince Chhabria found for Meta, for another reason.",
    )
    guess_bartz
    return (guess_bartz,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Fair use.** Fair use is a US legal doctrine that allows using copyrighted work without permission in some cases, judged on four factors such as the purpose of the use and its effect on the market for the original. Section 107 of the US Copyright Act names purposes "such as criticism, comment, news reporting, teaching (including multiple copies for classroom use), scholarship, or research", and a court weighs four factors: the purpose and character of the use, including whether it is commercial; the nature of the copyrighted work; the amount used, compared with the whole work; and the effect of the use on the market for the original. A use is transformative when it adds something new, with another purpose, and does not take the place of the original; that weighs in the first factor. The picture shows the four factors, and how two judges weighed them in June 2025.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Two judges, two days apart.** In Bartz v. Anthropic, three authors sued over the books used to train Claude. On 23 June 2025, Judge William Alsup found the training "exceedingly transformative", and scanning print books that Anthropic had bought was fair use too. But, in the words of the order, "Anthropic had no entitlement to use pirated copies for its central library." That library held over seven million copies of books from Books3, LibGen and PiLiMi. Anthropic settled that part for 1.5 billion dollars, approved on 20 July 2026, and must destroy the files from LibGen and PiLiMi. In Kadrey v. Meta, authors sued over books that Meta downloaded from "shadow libraries" to train Llama. On 25 June 2025, Judge Vince Chhabria found the use "highly transformative" too, and held that "absent evidence of market dilution, “on balance” the factors favored fair use and Meta was entitled to summary judgment.", as the US Copyright Office summarizes it. The judge saw the effect on the market as the key factor, and wrote that Judge Alsup was "blowing off the most important factor in the fair use analysis". A claim about sharing the books through BitTorrent goes on.
        """),
        mo.md(r"""
        **Output that copies.** Neither ruling was about output. In Bartz, "Authors do not allege that any infringing copy of their works was or would ever be provided to users", and in Kadrey, "Llama did not output a meaningful amount of Plaintiffs’ works in response to user prompts." A model that has memorized a text can give it back, and such an output is a copy of its own: in Munich, answers that gave song lyrics infringed. The settlement in Bartz left that open: "Claims based on AI outputs are not released, and neither are any claims of any kind about future conduct." How much does an output copy? A simple measure is the longest run of words in a row that the output shares with a source. Short runs, such as `along the`, are ordinary language; a long run in a row rarely happens by chance.
        """),
        mo.md(r"""
        **Runs of words.** `text.split()` cuts a text into a list of words, at every space: `"light the lamp".split()` gives `["light", "the", "lamp"]`. A run of `n` words is a slice of that list, the `n` words from a place `i` on. A text of 8 words has 8 − 3 + 1 = 6 runs of 3 words, and the last one starts at place 5. `run in some_runs` asks whether a list of runs holds a run, as `in` asks whether a dictionary holds a key. `C.SOURCE` is a short text made up by the course, and `C.OUTPUTS` holds five outputs made up by the course as if a model gave them for that text: no model wrote them. The texts have no capitals and no punctuation, so `.split()` gives the words as they are.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **fair use** | FAIR yoos | a US legal doctrine that allows using copyrighted work without permission in some cases, judged on four factors such as the purpose of the use and its effect on the market for the original | `longest_run(output, source)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026. Both rulings came from one judge each, and other courts may weigh the four factors differently. For Kadrey v. Meta, the course read the summaries of the US Copyright Office and of law firms, not the ruling itself."),
        L.watch_out("A long shared run is evidence of copying, not a ruling. A court still asks which work was copied, whether it is protected, and whether fair use allows the copy. The outputs of this lesson are made up and short; real tests of what a model memorized use far longer texts."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read a US fair use case about AI, as the course simplifies it:

    1. What was copied, and where did the copies come from: bought or pirated?
    2. The purpose: does the use add something new, with another purpose, or does it take the place of the original? Is it commercial?
    3. The work: is it creative, like a novel, or mostly facts?
    4. The amount: how much of the work was used, compared with the whole work?
    5. The market: does the use take sales or licenses away from the original?
    6. The output: does what the model gives reproduce the work? Measure the longest run it copies.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SOURCE` is the course's text, and `C.OUTPUTS` the five outputs. The cell cuts the text into words, shows the first six, the number of words and of outputs, the first two runs of 3 words, and the second output. Run the cell.
    """)
    return


@app.cell
def example_fair_use():
    _words = C.SOURCE.split()
    print(_words[:6])
    print(len(_words), len(C.OUTPUTS))
    print(_words[0:3], _words[1:4])
    print(C.OUTPUTS[1])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.SOURCE.split()` gives a list of `36` words, starting with `['the', 'old', 'lighthouse', 'keeper', 'climbed', 'the']`. `_words[0:3]` is the run of 3 words from place 0 on, and `_words[1:4]` the next one, one word further. A text of 36 words has 36 − 3 + 1 = 34 runs of 3 words. The second output starts with `the ships passed safely along the`, six words in a row that `C.SOURCE` has too. In Exercise 1, `runs` gives every run of `n` words; in Exercise 2, `shared` counts the runs of an output that the source has too; in Exercise 3, `longest_run` gives the length of the longest run copied.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_runs():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Every run of n words

        `runs(text, n)` gives every run of `n` words in a row of the text `text`, in order: for each place `i` where a run of `n` words fits, the list of the `n` words from place `i` on. The first line, `words = text.split()`, cuts `text` into words already. Replace the `...` with a list comprehension that gives the runs.

        The check calls `runs("every night the ships", 2)`, which should give `[["every", "night"], ["night", "the"], ["the", "ships"]]`. Then `runs("light the lamp", 2)`, which should give `[["light", "the"], ["the", "lamp"]]`. Then more cases, with runs of 1, 3, 4 and 5 words, and a run longer than the text, among them.
        """),
        L.task("Make `runs` give, for each place where `n` words fit, the `n` words from that place on."),
    ])
    return


@app.cell(hide_code=True)
def exercise_runs():
    box_runs = L.code_box("runs", lines=4)
    box_runs
    return (box_runs,)


@app.cell(hide_code=True)
def check_runs(box_runs):
    result_runs = L.check("runs", box_runs.value)
    result_runs
    return (result_runs,)


@app.cell(hide_code=True)
def hints_runs():
    L.hints(
        "runs",
        [
            "A run is a slice of `words` that starts at place `i` and holds `n` words. Which places `i` should `range` give, so that the last run still has `n` words? `len(words)` is the number of words.",
            "Check by hand with `\"every night the ships\".split()`: 4 words, so 4 − 2 + 1 = 3 runs of 2 words, from the places 0, 1 and 2. So the check expects `[[\"every\", \"night\"], [\"night\", \"the\"], [\"the\", \"ships\"]]`.",
            "`    return [words[i:i + ___] for i in range(len(___) - ___ + 1)]`",
        ],
        why="`[words[i:i + n] for i in range(len(words) - n + 1)]` gives a run for each place `i` from 0 up to `len(words) - n`, the last place where `n` words still fit. In the cases that the check shows first, every run has 2 words, so a `range` up to `len(words) - 1` only shows up as wrong in the other cases, such as `runs(\"light the lamp\", 3)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shared():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many runs did the output copy?

        `shared(output, source, n)` counts how many runs of `n` words of the text `output` are in the text `source` too. Each place in `output` counts, so a run that the output copies twice counts twice. `runs` is given: it is the course's solution of Exercise 1. Replace the `...` with the number of runs of `output` that are in the runs of `source`.

        The check calls `shared(C.OUTPUTS[0], C.SOURCE, 3)`, which should give `11`. Then `shared(C.OUTPUTS[1], C.SOURCE, 2)`, which should give `5`. Then more cases, with runs of 1 and 5 words, and an output that repeats a run, among them.
        """),
        L.task("Make `shared` count the runs of `n` words of `output` that are in the runs of `source` too."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shared():
    box_shared = L.code_box("shared", lines=3)
    box_shared
    return (box_shared,)


@app.cell(hide_code=True)
def check_shared(box_shared):
    result_shared = L.check("shared", box_shared.value)
    result_shared
    return (result_shared,)


@app.cell(hide_code=True)
def hints_shared():
    L.hints(
        "shared",
        [
            "Which runs do you go through: those of `output` or those of `source`? A comprehension can keep each `run` of `runs(output, n)` that is `in` the list of the runs of `source`, and `len` counts what it keeps.",
            "Check by hand with `C.OUTPUTS[0]`: its first 13 words, up to `light the lamp`, are in `C.SOURCE`, so its first 11 runs of 3 words are too, and its last three runs are not. So the check expects `11`.",
            "`    return len([run for run in runs(___, n) if run ___ runs(___, n)])`",
        ],
        why="`len([run for run in runs(output, n) if run in runs(source, n)])` counts each place in `output` where a run starts that `source` has too. In the cases that the check shows first, no run is there twice, so going through the runs of `source` instead only shows up as wrong in the other cases, such as `C.OUTPUTS[4]`, which repeats `the ships passed`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_longest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The longest run copied

        `longest_run(output, source)` gives the length of the longest run of words in a row that the texts `output` and `source` share, and `0` when they share no word. It starts with `n = 0`, and the `while` adds 1 to `n` as long as the two texts share a run of `n + 1` words. A shared run of 5 words holds shared runs of 4 words, so counting up one word at a time works. `shared` is given: it is the course's solution of Exercise 2, and `runs` is given too. Replace the `...` with that condition.

        The check calls `longest_run(C.OUTPUTS[0], C.SOURCE)`, which should give `13`. Then `longest_run(C.OUTPUTS[1], C.SOURCE)`, which should give `6`. Then more cases, with an output that copies from its third word on, an output that copies nothing, and the two texts the other way around, among them.
        """),
        L.task("Make the `while` of `longest_run` go on as long as `output` and `source` share a run of `n + 1` words."),
    ])
    return


@app.cell(hide_code=True)
def exercise_longest():
    box_longest_run = L.code_box("longest_run", lines=6)
    box_longest_run
    return (box_longest_run,)


@app.cell(hide_code=True)
def check_longest(box_longest_run):
    result_longest_run = L.check("longest_run", box_longest_run.value)
    result_longest_run
    return (result_longest_run,)


@app.cell(hide_code=True)
def hints_longest():
    L.hints(
        "longest_run",
        [
            "The `while` goes on as long as its condition is `True`. `shared(output, source, k)` counts the shared runs of `k` words: which `k` should the condition ask about when `n` words in a row are shared already, and what should the count be more than?",
            "Check by hand with `C.OUTPUTS[1]`: `shared(C.OUTPUTS[1], C.SOURCE, 6)` gives `1`, for `the ships passed safely along the`, and `shared(C.OUTPUTS[1], C.SOURCE, 7)` gives `0`. So the check expects `6`.",
            "`    while shared(___, ___, ___) > 0:`",
        ],
        why="`shared(output, source, n + 1) > 0` is `True` as long as the two texts share a run of `n + 1` words, so the `while` stops at the length of the longest shared run. In the cases that the check shows first, both outputs start with the words they copy, so looking at the start of the output alone only shows up as wrong in the other cases, such as `C.OUTPUTS[2]`, which starts with `a quiet` and then copies 10 words.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Why Meta won

    Two days after Judge Alsup, Judge Chhabria ruled on the books that Meta used to train Llama.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="In Kadrey v. Meta, Judge Chhabria found on 25 June 2025 that training Llama on books was fair use. Why, by the summary of the US Copyright Office?",
        options={
            "bought": "Meta had bought every book it trained on",
            "always": "Training an AI model on books is always fair use in the US",
            "right": "The authors brought no evidence that Llama harmed the market for their books",
            "research": "Llama gave back long passages of the books, but only to researchers, which counts as research under the purposes that the law lists",
        },
        correct="right",
        why={
            "right": "Right: \"absent evidence of market dilution, “on balance” the factors favored fair use\", and Llama did not give back a meaningful amount of the books. What would an output that gives back long passages change?",
            "bought": "Meta downloaded the books from \"shadow libraries\", and still won on training. What was missing from the case of the authors?",
            "always": "The judge decided this one case on its evidence, and called harm to the market by a flood of similar works \"potentially cognizable and “highly relevant”\". What was missing here?",
            "research": "The summary says the opposite: \"Llama did not output a meaningful amount of Plaintiffs’ works in response to user prompts.\" What else was missing from the case of the authors?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en), you saw that the Third Circuit rejected fair use for a search tool that was not generative AI, and that the New York Times still waits for a ruling on its claims about outputs. In [Text: strings](/course/open/py-strings?lang=en), `len` counted the characters of a string; here, `.split()` cut a text into words, and slices of that list gave runs. In June 2025, two judges found training on books fair use: Judge Alsup not for keeping pirated copies, and Judge Chhabria because the authors brought no evidence of harm to the market. Neither ruling was about output that copies. By your `runs`, 8 words give 6 runs of 3 words. By your `shared`, the first output shares 11 of its 14 runs of 3 words with the source. By your `longest_run`, it copies 13 words in a row, and the fourth output none: a measure of copying, not a ruling. In *Text and data mining: the EU exceptions and opting out*, you see how the EU handles training, with exceptions and a way for rightholders to opt out.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_longest_run, result_runs, result_shared):
    L.wrap_up(result_runs, result_shared, result_longest_run, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
