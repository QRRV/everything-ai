# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-open-vs-closed. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-open-vs-closed", "en")
    C = L.checks   # score, open_count and openwashed, the seven made-up models and their claims, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en) and [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="A market has two firms, one with 60% and one with 40%. What is its Herfindahl index?",
        options={
            "sum": "100, the two shares added up",
            "right": "5,200: 3,600 plus 1,600 points",
            "product": "2,400, the two shares multiplied",
            "most": "10,000, as two firms are almost a monopoly, and the index is then at its highest",
        },
        correct="right",
        why={
            "right": "Right: 60 × 60 is 3,600 and 40 × 40 is 1,600, together 5,200: highly concentrated. Would it change much if one of the two firms gave its model away?",
            "sum": "The shares of a whole market always add up to 100. What does the index do with each share first? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "product": "The index does not multiply the shares with each other. What does it do with each share? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "most": "10,000 is the index of one firm with the whole market. What do a firm of 60% and a firm of 40% add? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_osaid():
    quick_osaid = L.choice(
        "quick-osaid",
        question="A release shares its weights under Apache-2.0, but no code and no information about its data. Does it meet the Open Source AI Definition?",
        options={
            "free": "Yes, as Apache-2.0 is a free license",
            "right": "No: the definition also asks for the code and the data information",
            "weights": "Yes, since anyone can download the weights",
            "money": "No, because Apache-2.0 allows use for money, and the definition only allows a model to be used without making money from it",
        },
        correct="right",
        why={
            "right": "Right: open weights alone do not meet the definition, which asks for the weights, the complete code and the data information. How many models called open share all three?",
            "free": "A free license is one of the conditions, not all of them. What else does the definition ask for? See [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en).",
            "weights": "Open weights mean that anyone can download the weights, and say nothing about the code or the data. What else does the definition ask for? See [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en).",
            "money": "The definition allows use for any purpose, for money too. What does the release lack? See [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en).",
        },
    )
    quick_osaid
    return (quick_osaid,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), a few firms held the compute, the data and the people needed for the largest models. In [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en), a license said what others may do with a model, and the Open Source AI Definition asked for its weights, its code and information about its data. So does releasing a model openly spread the power that a few firms hold? Some makers keep their models closed, behind an app or an API; others put the weights online for anyone. In this lesson, you see what open models make possible, how often a model called open is open in only one part, and how researchers score openness part by part.

    **An everyday example.** One bakery sells you a loaf, another gives away its recipe, and a third gives the recipe, says where its flour comes from and shows how it sets its oven. Only with what the third one gives can you bake the same loaf yourself.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_open = L.guess(
        "open",
        question="In 2024, researchers of Radboud University looked at 45 text and text-to-image models that their makers call open. Which makers shared the most of what openness asks for? Answer before you read on.",
        options={
            "big": "The largest firms, such as Meta, Microsoft and Mistral",
            "right": "Smaller players, such as AllenAI with OLMo and BigScience with BloomZ",
            "same": "All makers about the same",
            "none": "None of them: no model shared more than its weights, since sharing the data or the code would let competitors copy a model within weeks",
        },
        reveal="**Smaller players.** In the words of the researchers' university: \"smaller players like AllenAI (with OLMo) and BigScience Workshop + HuggingFace (with BloomZ) often go the extra mile\". Large firms such as Meta, Microsoft and Mistral, the page says, use the words open source for models that share far less.",
    )
    guess_open
    return (guess_open,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Open and closed.** A closed model runs only on its maker's computers: you reach it through an app or an API, and the maker decides who may use it, for what and at what price, and can change it or switch it off. An open model can be downloaded: its weights run on your own computer, where you can study and adapt it. David Gray Widder, Meredith Whittaker and Sarah Myers West name "three main affordances of 'open' AI, namely transparency, reusability, and extensibility": you can look inside, use the model again, and build on it.

        **Openness has parts.** Open is not one switch. Andreas Liesenfeld and Mark Dingemanse of Radboud University put it like this: "We don't see openness as an all-or-nothing phenomenon, but as composite". A model has weights, code, training data, papers and documentation, and a license, and a maker can open some of them and keep the rest closed. In 2023, comparing models that set out to rival ChatGPT, they found that "few share the all-important instruction-tuning", and that "careful scientific documentation is exceedingly rare."

        **Openwashing.** In 2024, they "surveyed 45 text and text-to-image models that bill themselves as open." Some makers, they write, are "claiming brownie points for openness while evading actual scrutiny.": calling a model open wins goodwill, while what others would need to check it stays closed. This is **openwashing**. A guide of their index puts it plainly: "This practice, sometimes called openwashing, goes against the very principles that true openness is meant to uphold." The AI Act gives makers a reason: it "provides special exemptions for 'open source' models, but doesn't offer a clear definition of the term", so "if models count as open, model providers face less onerous requirements".

        **Llama and BloomZ.** One guide compares two models that both share their weights. "The BloomZ source code is released under Apache 2.0", and the guide finds "the open source claim of BloomZ is well-founded." Of Llama, which shares no source code and comes with its own license, it says: "It is at best open weights, and is closed in almost all other aspects."

        **Openness indexes.** An **openness index** scores models part by part, instead of taking the maker's word. The European Open Source AI Index, part of Radboud University, "distinguishes 14 dimensions of maximal openness, from training datasets to scientific and technical documentation", in three areas: availability, documentation and access. In the words of its makers: "Openness is gradient." and "Openness is composite." The course builds a small index of its own: six parts, and for each part 1 point when it is open, half a point when it is partly open, and 0 when it is closed.

        **Open and power.** Does an open model spread the power that a few firms hold? Partly. With open weights, a hospital can run a model on its own computers, researchers can study it, and a small firm can adapt it: "maximally 'open' AI allows some forms of oversight and experimentation on top of existing models." But Widder, Whittaker and West also write that "openness alone does not perturb the concentration of power in AI.": in an earlier version of their paper, "the resources needed to build AI from scratch, and to deploy large AI systems at scale, remain 'closed'". And they warn that "rhetoric around 'open' AI is frequently wielded in ways that exacerbate rather than reduce concentration of power".

        **What it means.** Open weights move some power to everyone who downloads them: the power to run, study and adapt a model. Training a new model from scratch still takes the compute, the data and the people that few firms have. A word like open on a model says little; an index that looks at each part says more.

        **From research to code.** The course turns this into three functions. `score` gives the openness score of one model: the points of its parts. `open_count` counts the models that open one part fully. And `openwashed` gives the models whose makers call them open while they score under a bar.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Each column is a made-up model, most open first, and each row a part: a filled square is open, a half-filled square partial, and an empty square closed. Quartz opens every part and scores 6. Five of the seven models open their weights, and only quartz opens its data. Flint and opal, in the dashed box, are called open source and open, and score 2 and 1.5: under half. Mica scores 3.5 and calls itself open weights, which is what it is; jade, at 1, is called closed.

        **The data in code.** `C.MODELS` is a dict of the seven made-up models: the name of each model as a key, and as the value a dict with a level for each part, such as `C.MODELS["flint"]`, which is `{"weights": "open", "code": "closed", "data": "closed", "paper": "closed", "model card": "partial", "license": "partial"}`. `C.PARTS` lists the six parts, `C.POINTS` is `{"open": 1, "partial": 0.5, "closed": 0}`, and `C.CLAIMS` says what the maker of each model calls it, such as `"open source"` or `"closed"`. `C.OPEN_WORDS` is `["open", "open source"]`, the claims of openness, and `C.BAR` is `3`, half of the 6 points a model can score.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **openwashing** | OH-pun-wosh-ing | calling a model open to win goodwill or legal advantages, while key parts, such as the data or the code, stay closed | `openwashed(models, claims, bar)` |
        | **openness index** | OH-pun-ness IN-deks | a score of how open a model is, part by part: its weights, code, data, documentation and license | `score(model)` |
        """),
        L.watch_out("The seven models, their levels and the scale of 1, 0.5 and 0 points are made up by the course. The European Open Source AI Index judges real models on 14 dimensions, and its scores change as the models change."),
        L.watch_out("A high score does not make a model safe or good, and a low score does not make it bad. The score says how much others can see, use and build on."),
        L.watch_out("A part can be partly open in many ways: a paper without all the details, code without the training code, or a license with limits. The course puts all of that in one level: partial."),
        L.watch_out("Open weights let you run and adapt a model, but not rebuild it: without the data and the training code, nobody can repeat the training."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge how open a model is, and what that does for power:

        1. List the parts: weights, code, data, papers and model card, and the license.
        2. For each part, check what the maker actually shares, and give it a level: open, partial or closed.
        3. Add up the points of the levels, and compare the score with the most a model can score.
        4. Compare the score with the word the maker uses: open, open source or open weights.
        5. Ask what the open parts let others do: run, study, adapt or rebuild the model.
        6. Ask what stays closed: the compute and the data to train a model from scratch.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How does flint come out at 2? The cell prints the level of each part of flint and the points of each level, adds up the points of flint by hand, and prints what its maker calls it. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.MODELS["flint"])
    print(C.POINTS)
    print(1 + 0 + 0 + 0 + 0.5 + 0.5)
    print(C.CLAIMS["flint"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The weights of flint are open and add `1`, its model card and its license are partial and add `0.5` each, and the other three parts add `0`: together `2.0`, under the bar of 3. Yet its maker calls it `open source`. In Exercise 1, `score` adds up the points of any model; in Exercise 2, `open_count` counts the models that open one part; in Exercise 3, `openwashed` finds the models like flint.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. An openness score

        `score(model)` gives the openness score of one model. `model` is a dict with each part as a key and its level as the value, like `C.MODELS["flint"]`. In the box, `POINTS` is given: it is the same as `C.POINTS`. In the start code, `total` starts at `0`, and the `for` loop goes over the pairs of `model.items()`: `part` is the name of a part, and `level` its level. Each part adds the points of its level to `total`. Replace the `...` with what one part adds.

        The check calls `score(C.MODELS["quartz"])`, which should give `6`. Then `score(C.MODELS["flint"])`, which should give `2.0`. Then more cases, with a model without parts and a model with one partly open part among them.
        """),
        L.task("Make `score` add up the points of the level of each part."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=6)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "In the `for` loop, `level` holds the level of one part, a word such as `\"partial\"`. `POINTS` is a dict with the levels as keys and their points as values, and square brackets look up a value by its key: `POINTS[\"open\"]` is `1`. What does one part add to `total`?",
            "Check by hand: flint has one open part, two partial parts and three closed ones, and 1 + 0.5 + 0.5 is 2.0. A hidden case is `score({\"weights\": \"partial\"})`, a model with one part: it should give `0.5`.",
            "`        total = total + POINTS[___]`",
        ],
        why="`POINTS[level]` looks up the points of the level of one part, so each part adds 1, 0.5 or 0 to `total`, and the sum is the score. `POINTS[model[part]]` gives the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_count():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which parts are open?

        `open_count(models, part)` counts how many models of the dict `models` open the part `part` fully. `models` is like `C.MODELS`: the name of each model as a key, and its dict of parts and levels as the value. In the start code, `count` starts at `0`, and the `for` loop goes over the pairs of `models.items()`: `name` is the name of a model, and `model` its dict of parts. The `if` adds 1 to `count` for each model that counts. Replace the `...` with a condition that is true when `part` is `"open"` in `model`.

        The check calls `open_count(C.MODELS, "weights")`, which should give `5`. Then `open_count(C.MODELS, "data")`, which should give `1`. Then more cases, with an empty dict of models and a model whose weights are only partly open among them.
        """),
        L.task("Make `open_count` count the models whose part `part` is `\"open\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_count():
    box_open_count = L.code_box("open_count", lines=7)
    box_open_count
    return (box_open_count,)


@app.cell(hide_code=True)
def check_open_count(box_open_count):
    result_open_count = L.check("open_count", box_open_count.value)
    result_open_count
    return (result_open_count,)


@app.cell(hide_code=True)
def hints_open_count():
    L.hints(
        "open_count",
        [
            "`model` holds the parts of one model, so `model[part]` is the level of the part the check asks about, such as `\"partial\"`. In Python, `==` asks whether two values are equal. Which level should the part have to count?",
            "Check by hand: in `C.MODELS`, only quartz has `\"open\"` for its data; basalt has `\"partial\"`, which does not count. A hidden case is `open_count(C.MODELS, \"license\")`: quartz, basalt and mica open their license, so it should give `3`.",
            "`        if model[part] ___ \"open\":`",
        ],
        why="`model[part] == \"open\"` is true only when the part is fully open, so a partly open part does not count, and `count` ends with the number of models that open the part.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_openwashed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Openwashing

        `openwashed(models, claims, bar)` gives the names of the models whose makers call them open while they score under the bar `bar`, in the order of `models`. `claims` is like `C.CLAIMS`: what the maker of each model calls it. In the box, `score` is given, the course's solution of Exercise 1, and `OPEN_WORDS` is given: it is the same as `C.OPEN_WORDS`. The function starts with an empty list `found`, goes through each `name` and `model` of `models.items()`, and adds a name to `found` with `found.append`. The `if` already asks whether `claims[name]` is in `OPEN_WORDS`. Replace the `...` with a condition that is true when the score of `model` is under `bar`.

        The check calls `openwashed(C.MODELS, C.CLAIMS, 3)`, which should give `["flint", "opal"]`. Then `openwashed(C.MODELS, C.CLAIMS, 4)`, which should give `["slate", "flint", "opal"]`. Then more cases, with a model that scores exactly the bar among them.
        """),
        L.task("Make `openwashed` keep the models called open whose score is under `bar`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_openwashed():
    box_openwashed = L.code_box("openwashed", lines=7)
    box_openwashed
    return (box_openwashed,)


@app.cell(hide_code=True)
def check_openwashed(box_openwashed):
    result_openwashed = L.check("openwashed", box_openwashed.value)
    result_openwashed
    return (result_openwashed,)


@app.cell(hide_code=True)
def hints_openwashed():
    L.hints(
        "openwashed",
        [
            "The `if` already asks whether `claims[name]` is in `OPEN_WORDS`. `score` gives the score of a model from its dict of parts, so `score(model)` is the score of the model in the loop. In Python, `<` asks whether one number is smaller than another. How do you compare that score with `bar`?",
            "Check by hand: slate is called `\"open\"` and scores 3.5, under 4 but not under 3, so it is in the second list and not in the first. A hidden case gives quartz alone, with a bar of 6: quartz scores exactly 6, which is not under the bar, so it should give `[]`.",
            "`        if claims[name] in OPEN_WORDS and score(model) ___ bar:`",
        ],
        why="`score(model) < bar` is true when the model scores under the bar, so the function keeps the models called open whose score falls short. The check first shows cases where no model scores exactly the bar, and there `<=` gives the same; but quartz alone with a bar of 6 should give `[]`, not `[\"quartz\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A company puts the weights of its new model online and calls the model open source. Its license bans use by firms with many users, and the company says nothing about the training data or the code.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "osaid": "Open source, as anyone can download the weights",
            "right": "Openwashing: open weights under a limiting license, called open source",
            "closed": "A closed model, since nobody can use it",
            "fine": "A fully open model, as the weights are the part that matters, and the license and the data only matter to lawyers and researchers",
        },
        correct="right",
        why={
            "right": "Right: the weights are open, but the license limits use and the data and the code stay closed, while the words open source suggest all of it. What score would an openness index give this model?",
            "osaid": "Downloading the weights is one part of openness; the Open Source AI Definition also asks for the code, the data information and a license without such limits. What does the company keep closed?",
            "closed": "Anyone can download and run the weights, so the model is not closed. What does the company call it, and what does it share?",
            "fine": "A fully open model also shares its data and its code, under a license without such limits. What does the company keep closed?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), a few firms held the compute, the data and the people; here, open weights spread some of that power, the power to run, study and adapt a model, while the compute and the data to train one stay with the few. In [Licenses for models and data: open weights, RAIL and open source AI](/course/open/law-model-licenses?lang=en), a release met the Open Source AI Definition or not; here, an index scores openness part by part. By your `score`, quartz scores 6 and flint 2; by your `open_count`, five of the seven models open their weights and one opens its data; and by your `openwashed`, flint and opal are called open while they score under half. Next on the route of this domain comes *An investment wave or a bubble?*: the billions that firms put into AI, and whether the demand will ever match them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_open_count, result_openwashed, result_score):
    L.wrap_up(result_score, result_open_count, result_openwashed, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
