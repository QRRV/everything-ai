# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-divide. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-divide", "en")
    C = L.checks   # behind, speaker_share and reach, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en), and one about [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_through():
    quick_through = L.choice(
        "quick-through",
        question="In `through(people, limit)`, `people` holds three minors guessed at `19.0`, `21.0` and `16.5`, and one adult guessed at `24.0`. What does `through(people, 20)` give?",
        options={
            "all": "`0.5`: two of the four people",
            "right": "`0.33`: one of the three minors",
            "count": "`1`",
            "eighteen": "`0.67`, as the check lets in every minor whose guess is 18 or more, and two of the three minors look at least 18",
        },
        correct="right",
        why={
            "right": "Right: of the three minors, only the one guessed at `21.0` is at or above 20, and the adult does not count. What would `refused(people, 20)` give for the adult guessed at `24.0`?",
            "all": "`0.5` counts everyone at or above 20, the adult too. Which people does `through` look at? See [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en).",
            "count": "`1` is the number of minors who get in, not a share. Out of how many minors? See [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en).",
            "eighteen": "The limit here is 20, not 18, and the minor guessed at `19.0` is below it. How many minors are at or above 20? See [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en).",
        },
    )
    quick_through
    return (quick_through,)


@app.cell(hide_code=True)
def quick_check_contrast():
    quick_contrast = L.choice(
        "quick-contrast",
        question="Gray text with a relative luminance of `0.2` sits on white, with a relative luminance of `1`. What does `contrast(1, 0.2)` give, and is that enough for normal text under WCAG?",
        options={
            "plain": "`5`: enough",
            "flip": "`0.24`: not enough",
            "right": "`4.2`: not enough for normal text, which needs 4.5",
            "large": "`4.2`, and that is enough, as WCAG asks 3 to 1 of every text on a page, whatever its size, the same as for large text",
        },
        correct="right",
        why={
            "right": "Right: `(1 + 0.05) / (0.2 + 0.05)` is `4.2`, under the 4.5 to 1 of normal text. Would the same gray pass as large text?",
            "plain": "`5` divides `1` by `0.2` without the `0.05` that WCAG adds to both. What do you get with it? See [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en).",
            "flip": "`0.24` divides the darker luminance by the lighter one. Which one goes on top? See [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en).",
            "large": "3 to 1 is the rule for large text; normal text needs 4.5 to 1. Does `4.2` reach that? See [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en).",
        },
    )
    quick_contrast
    return (quick_contrast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en), you saw that AI can help people with a disability, with captions, descriptions and reading aloud, and that it can shut people out when it learns only from typical speech. In [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en), you saw a group that products had not kept in mind, and rules that now make companies think of it. This lesson asks the same question of the whole world: who gets the benefits of AI, and who is left out? To use a chatbot, you need to be online, to pay for the data and the device, and to speak a language the model knows well. A quarter of the world is not online, and most of the thousands of languages have almost no digital text for a model to learn from. Then you measure it yourself: in which languages a model falls behind, what share of the speakers of the world speak a language with many digital resources, and how far down the classes of languages technology has to reach to serve most people.

    **An everyday example.** Two students get the same homework. One asks a chatbot in English, on a laptop at home with fast internet. The other has a phone with a small prepaid bundle of data, and asks in Yoruba, the language of home. Who gets the better help, and what would it take to close the gap?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_online = L.guess(
        "online",
        question="In 2025, ITU, the agency of the United Nations for digital technology, counted who uses the internet. In the low-income countries of the world, what share of the people used it? Answer before you read on.",
        options={
            "half": "About half",
            "right": "About a quarter",
            "most": "About three quarters, as in the world as a whole",
            "all": "Nearly everyone: phones with internet are so cheap now that almost every adult in every country has one",
        },
        reveal="**About a quarter.** In Facts and Figures 2025, ITU counts 23% of the people of low-income countries online, against 94% in high-income countries and 74% for the world as a whole. Below, you see that the gap between languages is just as wide, and what both gaps mean for AI.",
    )
    guess_online
    return (guess_online,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The digital divide.** The **digital divide** is the gap between people who have good access to digital technology and the skills to use it, and people who do not. AI sits on top of that gap: a chatbot, a caption or a translation helps only someone who is online, can pay for it and knows how to use it. In 2025, according to ITU, the agency of the United Nations for digital technology, about 6 billion people used the internet, 74% of the world, and 2.2 billion did not. High-income countries come close to everyone, with 94%, while "only 23 per cent of the population of low-income countries are using the Internet." The gap runs inside countries as well: "85 per cent in urban areas are online versus 58 per cent in rural areas", and "77 per cent of men are online compared to 71 per cent of women". Price is one reason: mobile internet "access remains unaffordable in around 60 per cent of low- and middle-income countries." Skills are another: ITU finds that most users have basic skills, and that more advanced skills grow more slowly.

        **The language gap.** Even online, a model serves some languages far better than others: that is the **language gap**. Models learn from text, and most digital text is in a few languages. In 2020, Pratik Joshi and others sorted 2,485 languages into six classes by how much digital text and labeled data exist for them, from class 0, *The Left-Behinds*, to class 5, *The Winners*. Class 5 holds 7 languages, such as English, Spanish, German, Japanese and French, with 2.5 billion speakers: "Running strong and fast, these languages have been in the lead for quite a while". Class 4, with Dutch, Russian and Korean among its 18 languages, has 1.6 billion speakers. Class 0 holds 2,191 languages, 88.17% of all, such as Dahalo and Warlpiri, with 1.0 billion speakers together and almost no digital text. In the words of the paper, "only a very small number of the over 7000 languages of the world are represented in the rapidly evolving" language technologies. You can see the gap in models too. On its page about multilingual support, read in December 2026, Anthropic shows how its four current models answer the questions of Global-MMLU, the test MMLU in 42 languages, as a percentage of their score in English: Spanish gets 98.1% to 99.8%, and Yoruba, from West Africa, 87.0% to 98.5%, depending on the model. The page warns: "Use the table to compare languages within a model, not to rank models." And the table covers 15 languages, out of more than 7,000.

        **AI as a way in.** The same technology can narrow the gaps. For the about 1 in 6 people with a significant disability, captions, descriptions of images and reading aloud open doors, as in [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en). For small languages, Meta released NLLB-200 in 2022, from its project No Language Left Behind: one model that translates between 200 languages, open for anyone to use. "Fewer than 25 African languages are currently supported by widely used translation tools", while NLLB-200 supports 55. Meta reports that "NLLB-200 exceeds the previous state of the art by an average of 44 percent." in its scores for translation. Such tools help only people who are online, though, and only as far as speakers of each language check them.

        **What it means.** The two gaps can stack up: a person in the countryside of a low-income country is less likely to be online, and may speak a language with little digital text. Counting who is served takes care: a share of the languages and a share of the speakers tell different stories, and a score on a test made in English says little about the questions people ask in their own language. A company that says its model speaks a language should show how well, and test it with people who speak it.

        **From research to code.** `behind(scores, limit)` gives the names of the languages in `scores` whose score is below `limit`, as a percentage of the score in English. `speaker_share(classes, lowest)` gives the share of the speakers whose language is in a class from `lowest` up. `reach(classes, share)` gives the highest class from which the classes up hold at least a share `share` of the speakers: how far down technology has to reach.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, for each class of Joshi and others, the share of all languages and the share of all speakers: class 5 has 0.28% of the languages and a third of the speakers, and class 0 has 88.17% of the languages and 13% of the speakers. Under it, who used the internet in 2025, according to ITU.

        **The data in code.** `C.SCORES` holds the scores of the smallest model in the table of Anthropic, as pairs of a language and a percentage of its score in English, such as `["Yoruba", 87.0]`, with English itself at `100.0`. `C.CLASSES` holds the six classes of Table 1 of Joshi and others, each as a list of the class, its number of languages and its number of speakers in millions, such as `[5, 7, 2500]`. The paper rounds the speakers, so the shares you work out are rounded too. `C.behind`, `C.speaker_share` and `C.reach` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **digital divide** | DIJ-ih-tl dih-VYD | the gap between people who have good access to digital technology and the skills to use it, and people who do not; AI can widen it or narrow it | |
        | **language gap** | LANG-gwij gap | the gap between the few languages that AI models serve well and the thousands they serve poorly or not at all, mostly because of how much digital text exists in each | `C.CLASSES` |
        """),
        L.watch_out("A share of the languages and a share of the speakers tell different stories: class 0 holds 88% of the languages and 13% of the speakers."),
        L.watch_out("A score on a test made in English measures that test, not the questions people ask; check a model with speakers of the language."),
        L.watch_out("Being online is not enough: people need to afford the data and know how to use the tools."),
        L.watch_out("The speakers of Table 1 are rounded and the classes date from 2020; the table of Anthropic covers 15 languages."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To find out whom a model leaves out:

        1. List the languages people use, with how many people speak each.
        2. For each language, find out how well the model does, on a test and with people who speak it.
        3. Mark the languages below a limit you choose, such as 95% of the score in English.
        4. Add up the speakers of the languages at or above the limit, and divide by all speakers: the share served.
        5. Find out who is not online at all, and why: the price, the skills, or no network.
        6. Work with speakers of the languages left behind, to test, to build data, or to keep a person within reach.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Which languages fall behind below 95% of the score in English, what share of the speakers speak a language of class 4 or 5, and how far down must technology reach for three quarters of the speakers? The cell shows `C.behind` of `C.SCORES` at `95`, `C.speaker_share` of `C.CLASSES` from class `4`, rounded to two decimals, and `C.reach` of `C.CLASSES` with a share of `0.75`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.behind(C.SCORES, 95))
    print(round(C.speaker_share(C.CLASSES, 4), 2))
    print(C.reach(C.CLASSES, 0.75))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `['Swahili', 'Yoruba']`: below 95% of its score in English, the smallest model falls behind in Swahili and Yoruba. `0.55`: the languages of classes 4 and 5, 25 of the 2,485, have 0.55 of the speakers. `1`: to serve at least three quarters of the speakers, technology has to reach class 1, with its 222 languages, and the 2,191 languages of class 0 are still left. In Exercise 1, you write `behind`; in Exercise 2, `speaker_share`; and in Exercise 3, `reach`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_behind():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which languages fall behind?

        `behind(scores, limit)` gives the names of the languages in `scores` whose score is below `limit`. `scores` is a list of pairs, such as `C.SCORES`, and each pair holds the name of a language and the score of a model in that language, as a percentage of its score in English. `names = [...]` should hold the name of each language whose score is below the limit. In a comprehension, `for name, score in scores` gives the two values of each pair a name. Replace the `...` with a comprehension that gives those names.

        The check calls `behind(C.SCORES, 95)`, which should give `["Swahili", "Yoruba"]`. Then `behind(C.SCORES, 90)`, which should give `["Yoruba"]`. Then more cases, with other limits, a score right at the limit and an empty list, such as `behind(C.SCORES, 97)`, among them.
        """),
        L.task("Make `names` hold the name of each language in `scores` whose score is below `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_behind():
    box_behind = L.code_box("behind", lines=4)
    box_behind
    return (box_behind,)


@app.cell(hide_code=True)
def check_behind(box_behind):
    result_behind = L.check("behind", box_behind.value)
    result_behind
    return (result_behind,)


@app.cell(hide_code=True)
def hints_behind():
    L.hints(
        "behind",
        [
            "`names` should hold one name for each language below the limit. Go through `scores` with `for name, score in scores`, so that `name` is the language and `score` its score. Which of the two do you compare with `limit`, and which of the two do you keep?",
            "Check by hand: in `behind(C.SCORES, 90)`, only Yoruba, at `87.0`, is below 90, so it should give `[\"Yoruba\"]`. A hidden case is `behind(C.SCORES, 97)`: Arabic and Hindi at `96.6`, Bengali, Swahili and Yoruba are below 97, and Korean, at exactly `97.0`, is not, so it should give five names.",
            "`    names = [name for name, score in scores if ___]`",
        ],
        why="`name for name, score in scores if score < limit` keeps the name of each language whose score is below the limit; a score right at the limit is not below it.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speaker_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What share of the speakers?

        `speaker_share(classes, lowest)` gives the share of the speakers whose language is in a class from `lowest` up. `classes` is a list such as `C.CLASSES`, and each item holds a class, its number of languages and its number of speakers. `total = sum(speakers for group, languages, speakers in classes)` adds up the speakers of all classes: `for group, languages, speakers in classes` gives the three values of each item a name, and `sum` adds up what comes before `for`. This is a generator expression: a list comprehension without its square brackets, whose values go straight into `sum`. `served = ...` should add up the speakers of the classes whose class is at least `lowest`, and `served / total` gives their share. Replace the `...` with a `sum` like the one of `total`, with a test after `if`.

        The check calls `speaker_share(C.CLASSES, 5)`, which should give about `0.3333`. Then `speaker_share([[0, 300, 40], [1, 20, 60]], 1)`, a made-up list, which should give `0.6`. Then more cases, with lower classes, classes out of order and a class above all the classes in the list, such as `speaker_share(C.CLASSES, 4)`, among them.
        """),
        L.task("Make `served` add up the speakers of each class in `classes` whose class is at least `lowest`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speaker_share():
    box_speaker_share = L.code_box("speaker_share", lines=5)
    box_speaker_share
    return (box_speaker_share,)


@app.cell(hide_code=True)
def check_speaker_share(box_speaker_share):
    result_speaker_share = L.check("speaker_share", box_speaker_share.value)
    result_speaker_share
    return (result_speaker_share,)


@app.cell(hide_code=True)
def hints_speaker_share():
    L.hints(
        "speaker_share",
        [
            "`served` should add up the `speakers` of the classes from `lowest` up. Write a `sum` like the one of `total`: go through `classes` with `for group, languages, speakers in classes`, keep `speakers`, and add an `if` that compares `group` with `lowest`. Which comparison keeps the class `lowest` itself?",
            "Check by hand: in `speaker_share([[0, 300, 40], [1, 20, 60]], 1)`, only class 1 is at least 1, with 60 of the 100 million speakers, so it should give `0.6`. A hidden case is `speaker_share(C.CLASSES, 4)`: classes 4 and 5 have 1,600 and 2,500 million speakers, out of 7,500 million, so it should give about `0.5467`.",
            "`    served = sum(speakers for group, languages, speakers in classes if ___)`",
        ],
        why="`sum(speakers for group, languages, speakers in classes if group >= lowest)` adds up the speakers of each class from `lowest` up; with `>=`, the class `lowest` counts as well.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How far down?

        `reach(classes, share)` gives the highest class from which the classes up hold at least a share `share` of the speakers. `groups = sorted([group for group, languages, speakers in classes], reverse=True)` keeps the class of each item, sorted from high to low, and `for group in groups` goes through them. The function returns the first class that passes the test after `if`; when none passes, it returns `None`. The box knows the course's `speaker_share`, so `speaker_share(classes, group)` gives the share of the speakers in the classes from `group` up. Replace the `...` after `if` with a test of whether that share is at least `share`.

        The check calls `reach(C.CLASSES, 0.5)`, which should give `4`. Then `reach(C.CLASSES, 0.75)`, which should give `1`. Then more cases, with a share that no class reaches, classes out of order and a share that is reached exactly, such as `reach([[0, 100, 50], [1, 10, 50]], 0.5)`, among them.
        """),
        L.task("Make the test after `if` say whether the share of the speakers in the classes from `group` up is at least `share`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reach():
    box_reach = L.code_box("reach", lines=7)
    box_reach
    return (box_reach,)


@app.cell(hide_code=True)
def check_reach(box_reach):
    result_reach = L.check("reach", box_reach.value)
    result_reach
    return (result_reach,)


@app.cell(hide_code=True)
def hints_reach():
    L.hints(
        "reach",
        [
            "The test should say whether the classes from `group` up hold enough speakers. Call `speaker_share` with `classes` and `group` to get that share. Which comparison with `share` says that it is at least `share`?",
            "Check by hand: with `C.CLASSES`, `speaker_share` gives about `0.33` from class 5, `0.55` from class 4 and `0.87` from class 1. In `reach(C.CLASSES, 0.5)`, class 5 alone holds too few speakers, and from class 4 the share is at least `0.5`, so it should give `4`. A hidden case is `reach([[0, 100, 50], [1, 10, 50]], 0.5)`: from class 1, the share is exactly `0.5`, which is at least `0.5`, so it should give `1`.",
            "`        if ___ >= share:`",
        ],
        why="`speaker_share(classes, group) >= share` holds at the first class, from high to low, from which the classes up hold at least a share `share` of the speakers; with `>=`, a share of exactly `share` counts as well.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_test():
    mo.md(r"""
    ### Exercise 4. A chatbot in Yoruba

    A public health service wants its chatbot to answer questions in Yoruba as well as in English. In the table of Anthropic, the models reach 87.0% to 98.5% of their score in English when they answer the questions of Global-MMLU in Yoruba.
    """)
    return


@app.cell(hide_code=True)
def choice_test_cell():
    choice_test = L.choice(
        "test",
        question="What should the service do before it relies on the chatbot in Yoruba?",
        options={
            "score": "Nothing more: 98.5% of the English score is close enough",
            "english": "Answer only in English",
            "right": "Test the chatbot with speakers of Yoruba on the questions people really ask, and keep a way to reach a person",
            "big": "Nothing more, as a model that does this well on a test in 42 languages has been checked for every language and every subject, health among them, so a test of its own adds little",
        },
        correct="right",
        why={
            "right": "Right: a test of multiple-choice questions says little about questions on health in everyday Yoruba, and people catch what a score misses. Who could take part in such a test?",
            "score": "98.5% is the best of the four models, on the questions of a test. Does that say how well the chatbot answers questions about health in everyday Yoruba?",
            "english": "Then the people who speak Yoruba and little English are left out. Who was the chatbot meant for?",
            "big": "Global-MMLU asks the questions of one test, and the table covers 15 languages. Does it hold the questions that people ask a health service?",
        },
    )
    choice_test
    return (choice_test,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI as an aid: accessibility](/course/open/hai-accessibility?lang=en), you saw that AI can open doors for people with a disability, and shut people out when it does not fit them. In [Protecting minors: lawsuits, age checks and companion laws](/course/open/soc-protecting-minors?lang=en), you saw rules for a group that products had not kept in mind. Here, the same question covers the world: a quarter of it is not online, and models serve a few languages far better than the thousands of others. Your `behind` showed Swahili and Yoruba below 95% of the English score, and five languages below 97%. Your `speaker_share` showed that the 7 languages of class 5 have 0.33 of the speakers, and classes 4 and 5 together 0.55. And your `reach` showed that serving three quarters of the speakers takes technology down to class 1, and nine in ten down to class 0, with its 2,191 languages. Next on the route of this domain comes *Ghost work: the people behind the data*: the people who label data, rate answers and check content for AI, often far from where the models are used.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_test, result_behind, result_reach, result_speaker_share):
    L.wrap_up(result_behind, result_speaker_share, result_reach, choice_test)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
