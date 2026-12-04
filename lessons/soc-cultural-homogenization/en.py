# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-cultural-homogenization. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-cultural-homogenization", "en")
    C = L.checks   # pairs, distinct and agree, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en), and one about [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_replica():
    quick_replica = L.choice(
        "quick-replica",
        question="In `replica_ok`, a use outside post-production keeps the rule when `use[\"consent\"] and use[\"paid\"] >= use[\"owed\"]`. The performer agreed, and is paid 1,199.50 of the 1,200 the work would have earned in person. What does `replica_ok` give?",
        options={
            "agreed": "`True`",
            "right": "`False`: 1,199.50 is less than what is owed",
            "error": "An error",
            "close": "`True`, as the performer agreed, and a pay that falls only 50 cents short of the full amount still counts as paid",
        },
        correct="right",
        why={
            "right": "Right: `>=` asks for at least what is owed, and 1,199.50 is less than 1,200, so the pay breaks the rule. What would the performer have to be paid to keep it?",
            "agreed": "The consent is only one side of `and`: what does `1199.5 >= 1200` give? See [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en).",
            "error": "Both sides are plain values, a `True` and two amounts, so Python can work it out. What does `True and False` give? See [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en).",
            "close": "The contract says not less than the amount, and the code says the same with `>=`. Is 1,199.50 at least 1,200? See [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en).",
        },
    )
    quick_replica
    return (quick_replica,)


@app.cell(hide_code=True)
def quick_check_keep():
    quick_keep = L.choice(
        "quick-keep",
        question="What does `[w for w in [\"a\", \"b\", \"a\"] if w != \"b\"]` give?",
        options={
            "only": "`[\"b\"]`",
            "right": "`[\"a\", \"a\"]`: each `\"a\"` stays, and the `\"b\"` goes",
            "all": "`[\"a\", \"b\", \"a\"]`",
            "once": "`[\"a\"]`: a comprehension keeps each value only once, the way a set does, so the second `\"a\"` goes too",
        },
        correct="right",
        why={
            "right": "Right: the comprehension goes through the list in order, and keeps each value for which `w != \"b\"` is `True`. What would `[w for w in [\"a\", \"b\", \"a\"] if w == \"a\"]` give?",
            "only": "`if w != \"b\"` keeps the values that are not `\"b\"`, not the one that is. Which values are not `\"b\"`? See [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en).",
            "all": "The `if` at the end filters: a value gets in only when the condition is `True`. Is `\"b\" != \"b\"` `True`? See [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en).",
            "once": "A list comprehension builds a list, and a list keeps every value it gets, also twice. Which values pass the `if`? See [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en).",
        },
    )
    quick_keep
    return (quick_keep,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en), you looked at the makers whose works a model learned from, and what they may ask in return. In [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en), you built a list in one line. This lesson looks past the single maker, at culture as a whole. When millions of people write and make images with the help of the same few models, does everyone end up a little alike? Studies since 2023 give an uneasy answer: work made with a model can be better on its own and more alike as a whole, and models answer most like the people of some cultures. Then you measure it yourself: you cut texts into word pairs, count how varied a group of texts is, and compare the answers of a model with those of five made-up countries.

    **An everyday example.** Thirty students write an essay about a holiday they love, and all of them use the same writing assistant on their phone. Each essay reads well. But when the teacher reads all thirty, the same phrases keep coming back: an unforgettable experience, a time to come together. Would thirty students on their own have chosen the same words?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_alike = L.guess(
        "alike",
        question="In a study from 2024, 293 people each wrote a short story of eight sentences: some on their own, some with story ideas from a large language model. 600 other people judged the stories. What did the study find for the stories with ideas from the model? Answer before you read on.",
        options={
            "less": "Less creative, and more alike each other",
            "same": "No difference",
            "right": "More creative, and more alike each other",
            "wider": "More creative and less alike each other, as each writer took the ideas in a direction of their own, and the model gave every writer different ideas",
        },
        reveal="**More creative, and more alike.** By Anil Doshi and Oliver Hauser, in Science Advances on 12 July 2024: \"access to generative AI ideas causes stories to be evaluated as more creative\". With up to five ideas, the stories were judged 8.1% more novel and 9.0% more useful, and the less creative writers gained most, 10.7% more novel. But \"generative AI–enabled stories are more similar to each other than stories by humans alone.\" Below, you see how to put a number on that sameness, and which cultures a model resembles most.",
    )
    guess_alike
    return (guess_alike,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Homogenization.** **Homogenization** is when the work of many people grows more alike because they all use the same few models: each work can be good on its own, while the whole loses variety. Doshi and Hauser put it in one line: with ideas from a model, "collectively a narrower scope of novel content is produced". And: "Less creative writers experience greater uplifts for their stories", so the help is real, and so is the cost. Homogenization is a property of a group of works, not of one work. At the conference Creativity and Cognition in 2024, Barrett Anderson, Jash Shah and Max Kreminski analyzed the ideas of 33 people who worked with ChatGPT or with a deck of cards with creative prompts, the Oblique Strategies. With ChatGPT, people came up with more ideas, 8.39 against 7.32 on average, and "different users tended to produce less semantically distinct ideas with ChatGPT than with an alternative CST", a creativity support tool such as the cards. The ideas of each person were not less varied; the ideas of different people were more alike.

        **Measuring sameness.** How do you put a number on variety? A simple way counts groups of words. An n-gram is a group of n words in a row: in `the map showed a`, the 2-grams, or word pairs, are `the map`, `map showed` and `showed a`. **distinct-n** is the number of different n-grams in a group of texts, divided by the number of all n-grams in it: 1 when no group of words comes back, and close to 0 when the same few come back again and again. Jiwei Li and others introduced it in 2016, for models that hold a conversation: "distinct-1 and distinct-2 are respectively the number of distinct unigrams and bigrams" "divided by total number of generated words." Such models "tend to generate safe, commonplace responses", "often involving high-frequency phrases along the lines of I don’t know or I’m OK", 32% of all answers in their test. This lesson divides by the number of n-grams instead of words, as Vishakh Padmakumar and a co-author did, so that a value always lies between 0 and 1. At the conference ICLR in 2024, the two had 38 writers write 300 essays, on their own or with a model: "Writing with InstructGPT produces more similar content.", and "Essays written with InstructGPT are the least diverse across n-gram sizes." Writing with an earlier model of the same family did not make the essays more alike.

        **Whose culture?** Sameness has a direction. In 2023, Mohammad Atari and others compared the answers of a large language model to the questions of the World Values Survey with the answers of 94,278 people in 65 nations. The model "most resembles that of people from Western, Educated, Industrialized, Rich, and Democratic (WEIRD) societies". Over 49 nations, they found a "substantial inverse correlation between cultural distance from the United States" and how much the model answered like the people of a nation: r = −0.70, where −1 would be a perfect falling line. Their title asks Which Humans?, and they write: "“WEIRD in, WEIRD out” might be the answer". For CHI 2025, Dhruv Agarwal, Mor Naaman and Aditya Vashistha had 118 people, 60 in India and 58 in the United States, write about a favorite food, a celebrity and a festival, with or without suggestions that complete the sentence while you type. "AI provided greater efficiency gains for Americans compared to Indians." And "AI suggestions led Indian participants to adopt Western writing styles": "Indians lose cultural nuance and describe their own food and festivals from a Western gaze."

        **What it means.** Sameness can be measured, at least in part. distinct-n counts words, not meaning: two texts can tell the same idea in other words and still score as varied, so studies such as those of Doshi and Hauser and of Anderson and others also compare meaning, with numbers from another model. The two kinds of sameness ask different questions: are the works alike each other, and whose culture do they resemble? A model can make the work of each person better, and the whole poorer, at the same time.

        **From research to code.** `pairs(text)` gives the word pairs of a text, as tuples of two words in lower case. `distinct(texts, n)` gives distinct-n of a list of texts. `agree(model, people)` gives the share of questions on which the answers of a model are the same as those of people, in the way Atari and others compared a model with the people of a nation.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the twelve made-up stories of this lesson: in the six written alone, all 48 word pairs are different; in the six written with the same model, only 28 of the 48, a distinct-2 of 0.58. The pairs mysterious map and young sailor come back in all six. Under them, a timeline of the studies of this lesson, from distinct-n in 2016 to the study of writers in India and the United States in 2025.

        **The data in code.** `C.ALONE` holds six made-up stories of nine words, each written by a person on their own, and `C.HELPED` six stories of nine words written with the suggestions of the same model, such as `"a young sailor found a mysterious map on deck"`. `C.SENTENCE` is one of those stories with a capital: `"The mysterious map showed a young sailor the way"`. `C.MODEL` holds the made-up answers of a model to ten survey questions, each a choice from 1 to 4, and `C.PEOPLE` the most common answer in each of five made-up countries, such as `C.PEOPLE["A"]`. `C.DISTANCE` says how far each country lies from the United States in culture, from `0.03` for `"A"` to `0.24` for `"E"`, made up too. `C.pairs`, `C.distinct` and `C.agree` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **homogenization** | huh-MAH-juh-nuh-ZAY-shun | when the work of many people grows more alike because they all use the same few models; each work can be good while the whole loses variety | `C.distinct(C.HELPED, 2) < C.distinct(C.ALONE, 2)` |
        | **distinct-n** | dis-TINKT EN | the number of different groups of n words in a row in a group of texts, divided by the number of all such groups; 1 means that no group comes back | `C.distinct(C.HELPED, 2)` |
        """),
        L.watch_out("distinct-n counts words, not meaning: two stories can tell the same tale in other words and still score 1.00."),
        L.watch_out("distinct-n depends on length: compare groups of texts of about the same length, as the stories of this lesson, each of nine words."),
        L.watch_out("Homogenization belongs to a group: each story written with the model scores 1.00 on its own, and only together do they score 0.58."),
        L.watch_out("The stories, the answers and the countries of this lesson are made up; the studies used real writers and real surveys."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To measure whether texts made with a model grow alike:

        1. Collect texts of about the same length, from a group with the model and a group without.
        2. Bring each text to the same form: lower case, cut into words.
        3. Cut each text into groups of n words in a row.
        4. Count the different groups of a whole group of texts, and divide by all groups.
        5. Compare the two groups of texts, and each text on its own, to see whether the sameness lies within texts or between them.
        6. Ask whose texts and answers the model resembles: compare its answers with those of people from different places.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How varied are the stories written alone, how varied are those written with the model, and how often does the model answer like country A? The cell shows `C.distinct` of `C.ALONE` and of `C.HELPED` with word pairs, `n` of 2, and `C.agree` of `C.MODEL` and `C.PEOPLE["A"]`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.distinct(C.ALONE, 2))
    print(C.distinct(C.HELPED, 2))
    print(C.agree(C.MODEL, C.PEOPLE["A"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `1.0`: in the six stories written alone, all 48 word pairs are different. `0.5833333333333334`: in the six written with the model, 28 of the 48 are different, as young sailor and mysterious map come back in every story. `0.9`: the model gives the most common answer of country A on 9 of the 10 questions. In Exercise 1, you write `pairs`; in Exercise 2, `distinct`; and in Exercise 3, `agree`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_pairs():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Word pairs

        `pairs(text)` gives the word pairs of a text: each word with the word right after it, as a tuple of two strings in lower case. `words = text.split()` cuts the text into words at the spaces. `range(len(words) - 1)` gives the positions `i` of every word but the last, as the last word has no word after it. `words[i]` is word `i`, `words[i + 1]` the word after it, and `.lower()` writes a string in lower case, so that The and the count as the same word. A tuple is written with round brackets, such as `("a", "map")`. Replace the `...` with the pair of word `i` and the word after it.

        The check calls `pairs("we found a map")`, which should give `[("we", "found"), ("found", "a"), ("a", "map")]`. Then `pairs("the map the map")`, which should give `[("the", "map"), ("map", "the"), ("the", "map")]`. Then more cases, with capitals, an empty text, a single word and extra spaces, such as `pairs("Once upon a time")`, among them.
        """),
        L.task("Make `pairs` give each word with the word after it, in lower case."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pairs():
    box_pairs = L.code_box("pairs", lines=4)
    box_pairs
    return (box_pairs,)


@app.cell(hide_code=True)
def check_pairs(box_pairs):
    result_pairs = L.check("pairs", box_pairs.value)
    result_pairs
    return (result_pairs,)


@app.cell(hide_code=True)
def hints_pairs():
    L.hints(
        "pairs",
        [
            "`words` is the list of words, and `i` runs through the positions that `range(len(words) - 1)` gives. Word `i` is `words[i]`: which index has the word right after it? And which method writes a word in lower case?",
            "Check by hand: in `pairs(\"we found a map\")`, `words` is `[\"we\", \"found\", \"a\", \"map\"]`, and `i` runs from 0 to 2. For `i` 0, the pair is `(\"we\", \"found\")`. A hidden case is `pairs(\"Once upon a time\")`: its first pair should be `(\"once\", \"upon\")`, in lower case.",
            "`    return [(words[i].lower(), ___) for i in range(len(words) - 1)]`",
        ],
        why="`(words[i].lower(), words[i + 1].lower())` puts word `i` and the word after it in a tuple, both in lower case, so that The and the count as one word.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_distinct():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How varied are the texts?

        `distinct(texts, n)` gives distinct-n of a list of texts: the number of different groups of `n` words in a row, divided by the number of all such groups. `grams = []` starts an empty list, and `for text in texts:` goes through the texts. `words = text.lower().split()` writes a text in lower case and cuts it into words. A text of 5 words has 4 groups of 2, starting at positions 0 to 3: `range(len(words) - n + 1)` gives those starts `i`. `grams += [...]` adds the groups of one text to `grams`. A slice `words[a:b]` gives the words from position `a` up to, but not including, position `b`, and `tuple(...)` turns that list into a tuple, as a set can hold tuples but not lists. `if not grams:` catches a list without a single group, and gives `0.0` back; `len(set(grams))` counts the different groups, as a set keeps each value once. Replace the `...` with the group of `n` words from position `i` on, as a tuple.

        The check calls `distinct(["the map the map"], 2)`, which should give `0.6667`. Then `distinct(["a young sailor", "a young cook"], 2)`, which should give `0.75`. Then more cases, with the stories of the lesson for `n` from 1 to 3, an empty list and texts shorter than `n`, such as `distinct(C.HELPED, 1)`, among them.
        """),
        L.task("Make `distinct` count the groups of `n` words in a row."),
    ])
    return


@app.cell(hide_code=True)
def exercise_distinct():
    box_distinct = L.code_box("distinct", lines=9)
    box_distinct
    return (box_distinct,)


@app.cell(hide_code=True)
def check_distinct(box_distinct):
    result_distinct = L.check("distinct", box_distinct.value)
    result_distinct
    return (result_distinct,)


@app.cell(hide_code=True)
def hints_distinct():
    L.hints(
        "distinct",
        [
            "For each start `i` that `range(len(words) - n + 1)` gives, the group is the `n` words from position `i` on. A slice `words[i:...]` stops just before its end position: at which position does a group of `n` words end? And `tuple` turns the slice into a tuple for `grams`.",
            "Check by hand: in `distinct([\"the map the map\"], 2)`, the groups are `(\"the\", \"map\")`, `(\"map\", \"the\")` and `(\"the\", \"map\")`: 2 different of 3, which is `0.6667`. A hidden case is `distinct(C.HELPED, 1)`: with `n` 1, each group is one word, and 20 of the 54 words are different, so it should give `0.3704`.",
            "`        grams += [tuple(words[i:___]) for i in range(len(words) - n + 1)]`",
        ],
        why="`tuple(words[i:i + n])` takes the `n` words from position `i` up to, but not including, position `i + n`, as a tuple, so that the set can count it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Whose answers?

        `agree(model, people)` gives the share of survey questions on which a model gives the same answer as people, as Atari and others compared a model with the people of 65 nations. `model` and `people` are lists of answers, such as `C.MODEL` and `C.PEOPLE["A"]`. `same = [model[i] == people[i] for i in range(len(model))]` builds a list with `True` for each question `i` with the same answer, and `False` for the others. `sum` adds up a list, and counts `True` as 1 and `False` as 0, so `sum([True, False, True])` is `2`. Replace the `...` with the share of questions with the same answer.

        The check calls `agree(C.MODEL, C.PEOPLE["A"])`, which should give `0.9`. Then `agree(C.MODEL, C.PEOPLE["C"])`, which should give `0.5`. Then more cases, with a single question, answers as words and lists of other lengths, such as `agree([1], [1])`, among them.
        """),
        L.task("Make `agree` give the share of questions with the same answer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=4)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`same` holds one `True` or `False` for each question, and `sum(same)` counts the questions with the same answer. What do you divide that count by to get a share? `len` gives the length of a list.",
            "Check by hand: in `agree(C.MODEL, C.PEOPLE[\"A\"])`, the answers are the same on 9 of the 10 questions, so it should give `0.9`. A hidden case is `agree([3, 1, 4, 2], [3, 1, 4, 1])`: the same on 3 of 4 questions, so it should give `0.75`.",
            "`    return sum(same) / ___`",
        ],
        why="`sum(same) / len(same)` divides the questions with the same answer by all questions: a share from 0 to 1, for a survey of any length.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Alike, but where?

    A school gives 30 students the same writing assistant for an essay about a holiday they love. Each essay on its own is as varied as the essays of last year, word pair by word pair. But the teacher notices that the same phrases come back from essay to essay.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does distinct-2 show, for each essay on its own and for all 30 essays together?",
        options={
            "right": "Each essay scores as before, and all 30 together score lower",
            "each": "Each essay scores lower, and all together the same",
            "both": "Both lower",
            "neither": "Neither changes: distinct-2 only counts words, and the students still chose every word of their essay themselves, so it cannot see any sameness",
        },
        correct="right",
        why={
            "right": "Right: each essay on its own is as varied as before, and only when you put all 30 together do the same pairs come back, as with the stories of this lesson, 1.00 each and 0.58 together. How would you find out which phrases came from the assistant?",
            "each": "Each essay on its own is as varied as before. Where do the phrases that come back show up: within one essay, or across essays?",
            "both": "The essays on their own did not change. Does sameness between essays lower the score of one essay?",
            "neither": "distinct-2 over all essays together counts the pairs of all 30 at once, and there the same phrases come back. Does it matter who chose a word, when it is the same word?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Whose art is it? Authorship, consent and makers' livelihoods](/course/open/soc-makers-rights?lang=en), you looked at the single maker whose works a model learned from. In [Building lists and dictionaries in one line](/course/open/py-comprehensions?lang=en), you built lists in one line, as `pairs` and `distinct` do here. Here, you looked at culture as a whole: homogenization, where work made with the same few models grows alike even when each work gets better, and the cultures a model resembles most. Your `pairs` cut a story into word pairs, and showed two pairs that come back in all six stories written with the model. Your `distinct` measured distinct-n: 1.00 for the stories written alone and 0.58 for those written with the model, while each story on its own scores 1.00. And your `agree` showed the model answering like country A on 9 of 10 questions, and like country E on 2. Next on the route of this domain comes *AI companions and emotional dependence*: what happens when people turn to a model for friendship and comfort.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_agree, result_distinct, result_pairs):
    L.wrap_up(result_pairs, result_distinct, result_agree, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
