# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-concepts-categories. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-concepts-categories", "en")
    C = L.checks   # the 5-4 structure, the course's similarity and chance_a, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Forgetting and remembering: Ebbinghaus, spacing and testing](/course/open/cog-forgetting-curve?lang=en) and [Ask the neighbors: k-nearest neighbors](/course/open/ml-knn?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_spacing():
    quick_spacing = L.choice(
        "quick-spacing",
        question="You have four hours to learn 40 words for a test in a month. What does the spacing effect advise?",
        options={
            "cram": "One session of four hours, the day before the test",
            "right": "Four sessions of an hour, spread over the weeks",
            "today": "Four hours today",
            "total": "Read the words again and again in one long evening, since only the total time counts",
        },
        correct="right",
        why={
            "right": "Right: study spread over several sessions is remembered longer than the same time in one session. In this lesson, memory keeps examples, and you see how people use them to sort new things.",
            "cram": "One long session just before the test is massed practice. What lasts longer: the same time in one go, or spread out? See [Forgetting and remembering: Ebbinghaus, spacing and testing](/course/open/cog-forgetting-curve?lang=en).",
            "today": "Four hours in one go, a month before the test, leave the whole month for forgetting. What does spreading the hours do? See [Forgetting and remembering: Ebbinghaus, spacing and testing](/course/open/cog-forgetting-curve?lang=en).",
            "total": "With the same total time, the way it is spread makes a difference. Which way lasts longer? See [Forgetting and remembering: Ebbinghaus, spacing and testing](/course/open/cog-forgetting-curve?lang=en).",
        },
    )
    quick_spacing
    return (quick_spacing,)


@app.cell(hide_code=True)
def quick_check_knn():
    quick_knn = L.choice(
        "quick-knn",
        question="How does k-nearest neighbors with k = 3 classify a new example?",
        options={
            "rule": "With a rule it learned for each class",
            "mean": "By the class whose mean is nearest",
            "right": "By a vote of the 3 nearest training examples",
            "all": "It compares the example with all training examples and takes the class with the most examples, near or far",
        },
        correct="right",
        why={
            "right": "Right: k-NN keeps every training example and lets the nearest ones vote. In this lesson, a model of how people sort things works the same way.",
            "rule": "k-NN learns no rules: it keeps the training examples. Which of them decide? See [Ask the neighbors: k-nearest neighbors](/course/open/ml-knn?lang=en).",
            "mean": "A mean per class is another method, and it comes back in this lesson. Which examples get a vote in k-NN? See [Ask the neighbors: k-nearest neighbors](/course/open/ml-knn?lang=en).",
            "all": "Only the k nearest examples vote; the far ones do not count. Which examples are they with k = 3? See [Ask the neighbors: k-nearest neighbors](/course/open/ml-knn?lang=en).",
        },
    )
    quick_knn
    return (quick_knn,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    You have never seen this exact chair, and yet you know at once that it is a chair. People sort things into kinds all day, and a classifier does the same. How do people do it? Not with a list of rules, it turns out: some members of a kind are better examples than others, and one level of a kind, such as chair, comes more easily than furniture. Psychology has two answers to how a new thing gets its kind: compare it with one typical example, the prototype, or with every example you remember. Both answers return in AI. In this lesson, you meet prototypes, the basic level and exemplars, and with Python you compute both models on an experiment of 1978.

    **An everyday example.** A penguin is a bird, and a sparrow still seems a better example of one.
    """)
    return


@app.cell(hide_code=True)
def predict_furniture():
    guess_furniture = L.guess(
        "furniture",
        question="In 1975, Eleanor Rosch asked 200 American college students to rate, on a scale of 1 to 7, how good an example of furniture each item on a list was. Chair and sofa came out on top. Which of these came last, at number 60? Answer before you think it through.",
        options={
            "seat": "A love seat, a small sofa for two",
            "lamp": "A lamp",
            "right": "A telephone",
            "same": "They all ranked about the same, since all of them stand in a house",
        },
        reveal="**A telephone.** In the words of the English Wikipedia article: \"These items ranged from chair and sofa, ranked number 1, to a love seat (number 10), to a lamp (number 31), all the way to a telephone, ranked number 60.\" Some members of a kind are better examples than others.",
    )
    guess_furniture
    return (guess_furniture,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Rules or resemblance.** In the classical view, a kind is a list of rules: a thing belongs to it when it meets all of them. Ludwig Wittgenstein doubted that for games: "Don't say, 'There must be something common, or they would not be called "games"'". Instead, Wittgenstein saw "a complicated network of similarities overlapping and criss-crossing". The English Wikipedia article calls this family resemblance: grouping "based on a series of overlapping features, rather than by one feature which exists throughout all members of the category."

        **Better and worse examples.** Eleanor Rosch found that the members of a kind are not equal, as in the guess above: for furniture, chair and sofa came first and a telephone last. With Carolyn Mervis (1975), Rosch asked people to list the attributes of items from six kinds, such as furniture, fruit and weapons. "Each attribute received a score, ranging from 1-20, representing the number of items in the category which had been credited with that attribute." The family resemblance of an item was "the sum of the weighted scores of each of the attributes that had been listed for that item." The order by family resemblance matched the order by rating closely: the rank correlation, where 1 means the same order, was between 0.84 for vegetables and 0.94 for weapons. Good examples share many attributes with the other members. In **prototype theory**, people store a kind as one typical example with average properties, and judge a new thing by how much it resembles that example.

        **The basic level.** Rosch and colleagues (1976) looked at levels, such as furniture, chair and kitchen chair: "there is one level of abstraction at which the most basic category cuts are made." 200 students listed attributes. The attributes that all members share numbered 3 for furniture, 9.0 on average for the level of chair, table and lamp, and 10.3 for the level below, such as kitchen chair. From furniture to chair, the count triples; from chair to kitchen chair, it hardly grows. Chair is a **basic-level category**: basic objects are "at the most inclusive level at which there are attributes common to all or most members of the category." And: "A picture of a chair is easy to draw (or visualize), but drawing furniture would be more difficult." In one experiment, people had to detect a picture after hearing a name: they were right 90% of the time after the basic name, 88% after the more specific name, 81% without a name and 69% after the general name. One result surprised the authors: "what we had taken to be the superordinate level for the biological items showed all the signs of being basic level objects". For these students, tree, bird and fish were the basic level, not maple, sparrow and salmon. According to Rosch and Mervis, "basic objects were shown to be the first categorizations made by young children".

        **Exemplars.** Douglas Medin and Marguerite Schaffer (1978) proposed a model without a summary: people keep every example they have seen, and compare a new item with all of them. The similarity of two items is a product of one number per feature. For a feature that is the same, "the similarity parameter is set at 1 when the two values are identical."; for a feature that differs, it is "a similarity parameter whose value can range between 0 and 1, with 1 representing maximum similarity." The features combine "in an interactive, specifically multiplicative, manner". With one number `s` for every feature, as in this lesson, two items that differ in 2 features have a similarity of `s` × `s`, or `s ** 2`; Medin and Schaffer gave each feature its own number. Then the choice: "the evidence favoring a category j response to probe i is equal to the sum of the similarities of probe i to the stored j exemplars divided by the sum of the similarities of probe i to all stored exemplars." That is **exemplar theory**: much like k-nearest neighbors with every example as a neighbor, where a near example counts more than a far one.

        **A test between the two.** In their second experiment, people learned to sort shapes that differed in color, form, size and number. Write each shape as four digits: 1 for the value that usually went with A, and 0 for the value that usually went with B, in their words "likely to be associated with Category A and the value 0 with Category B". There were five examples of A and four of B: "The first category consists of five elements, while the second category has four elements, hence it is commonly referred to as the 5-4 structure". The prototype of A is 1111 and that of B is 0000, and neither was among the examples:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Compare 1110 (A1) and 1010 (A2). 1110 is closer to the prototype: "Since the modal prototype is 1111, Stimulus 4 must be at least as close as 7 is to the prototype." Stimulus 4 is 1110 and Stimulus 7 is 1010, in the lesson's own reading of their figure. So "all independent cue models will predict that Stimulus 4 will be easier to learn than 7". The exemplar model said the opposite: "the context model predicts that Stimulus 7 should be easier to learn than Stimulus 4." The result: "Contrary to the independent cue models and consistent with the context model, Stimulus 4 proved to be more difficult than Stimulus 7." In the test afterwards, people called 1110 an A 78% of the time, and 1010 88% of the time. The English Wikipedia article sums it up: the exemplar model "worked better than a class of theories that included prototype theory." The debate goes on: Smith and Minda found that "participants used more prototypes than they used exemplars".

        **In AI.** k-nearest neighbors keeps every training example, as the exemplar model does. The nearest centroid, in *Learn now or later: the nearest centroid*, keeps one mean per class: a prototype. In *Prototypical Networks for Few-shot Learning* (2017), Jake Snell, Kevin Swersky and Richard Zemel do this in a space that a network learns: "Prototypical networks learn a metric space in which classification can be performed by computing distances to prototype representations of each class.", and "Each prototype is the mean vector of the embedded support points belonging to its class". The paper does not refer to Rosch; the name and the idea are alike.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **prototype theory** | PROH-tuh-type THEER-ee | the theory that people store a concept as one typical example with average properties, such as a robin for "bird", and judge new things by how much they resemble it | `chance_a(item, ["1111"], ["0000"], s)` |
        | **basic-level category** | BAY-sik LEV-ul KAT-uh-gor-ee | the level of a hierarchy of categories, such as chair between furniture and kitchen chair, at which people name, picture and learn things most easily: the most general level whose members still share many attributes | — |
        | **exemplar theory** | ig-ZAM-plar THEER-ee | the theory that people store a concept as many remembered examples and judge a new thing by how similar it is to all of them, much like k-nearest neighbors | `chance_a(item, group_a, group_b, s)` |
        """),
        L.watch_out("A prototype need not be an example anyone has seen. 1111 was not among the nine examples people learned, and still the exemplar model with `s` = 0.5 gives it a chance of A of 0.766, higher than four of the five examples of A. A typical item can come out well from examples alone."),
        L.watch_out("A prototype means three things. In psychology, a typical example of a kind; in machine learning, often the mean of a class; and in software and design, an early version of a product."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compute the chance of A with the exemplar model:

    1. Write each item as a row of features, here four digits of 0 or 1.
    2. For the item and one stored example, count the features in which they differ.
    3. The similarity is `s` to the power of that count: 1 for equal items, and `s` times smaller with each difference.
    4. Add up the similarities to all examples of A, and to all examples of B.
    5. Divide the sum for A by the sum for both. For the prototype model, take one example per kind: its prototype.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 2 to 5 of the recipe for the item 1110, with one example per kind, the prototypes 1111 and 0000, and `s` = 0.5: the prototype model. `!=` is true when two digits differ, and `**` raises a number to a power. Run the cell.
    """)
    return


@app.cell
def example_prototype():
    item = "1110"
    proto_a = "1111"
    proto_b = "0000"
    s = 0.5
    apart_a = 0
    apart_b = 0
    for i in range(4):
        if item[i] != proto_a[i]:
            apart_a = apart_a + 1
        if item[i] != proto_b[i]:
            apart_b = apart_b + 1
    print(apart_a, apart_b)
    sim_a = s ** apart_a
    sim_b = s ** apart_b
    print(sim_a, sim_b, sim_a / (sim_a + sim_b))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    1110 differs from 1111 in `1` feature and from 0000 in `3`: similarities of `0.5` and `0.125`, and a chance of A of `0.8`. For 1010, both counts are 2, both similarities are 0.25, and the chance is 0.5: the prototype model is sure about 1110 and unsure about 1010. In Exercise 1, you write the similarity as a function; in Exercise 2, you add it up over all nine examples.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_similarity():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Similarity

        `similarity(a, b, s)` gets two items `a` and `b`, texts of 0s and 1s of the same length, and the number `s`, and gives back their similarity. The loop `for i in range(len(a))` goes through the places, and `differ` counts the places where the digits differ. Replace the `...` with the similarity.

        The check calls `similarity("1110", "1111", 0.5)`, which should give `0.5`, `similarity("1010", "0000", 0.5)`, which should give `0.25`, and `similarity("1110", "1110", 0.3)`, which should give `1.0`. Then other items and other values of `s`, among them items of other lengths. The picture runs your function on 1110 and on 1010 against each of the nine examples, with `s` = 0.5.
        """),
        L.task("Write the similarity."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similarity():
    box_similarity = L.code_box("similarity", lines=7)
    box_similarity
    return (box_similarity,)


@app.cell(hide_code=True)
def check_similarity(box_similarity):
    result_similarity = L.check("similarity", box_similarity.value)
    result_similarity
    return (result_similarity,)


@app.cell(hide_code=True)
def hints_similarity():
    L.hints(
        "similarity",
        [
            "Each difference multiplies the similarity by `s`: with `differ` differences, that is `s` multiplied by itself `differ` times. `**` raises a number to a power.",
            "Check by hand with `similarity(\"1010\", \"0000\", 0.5)`: the items differ in 2 places, and 0.5 × 0.5 is 0.25. With equal items, `differ` is 0: what is any number to the power 0?",
            "`    return ___`",
        ],
        why="`s ** differ` is 1 for equal items and gets `s` times smaller with each difference: the multiplicative similarity of Medin and Schaffer, with one `s` for all features.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The chance of A

        `chance_a(item, group_a, group_b, s)` gives the chance that the model calls `item` an A: `group_a` and `group_b` are lists of the stored examples of A and of B. `total_a` and `total_b` add up the similarities of `item` to each `example` of a group. `similarity` is given: the course's version of Exercise 1. Replace the `...` with the chance of A.

        The check calls `chance_a("1110", ["1111"], ["0000"], 0.5)`, which should give `0.8`, `chance_a("1010", ["1111"], ["0000"], 0.5)`, which should give `0.5`, and `chance_a("1010", ["1010", "1110"], ["1100", "0110"], 0.5)`, which should give `0.75`. The first two are the prototype model of the worked example. Then the nine examples of Medin and Schaffer, and other groups, among them groups of different sizes. The picture runs your function with both models, on the nine examples and on 1111.
        """),
        L.task("Write the chance of A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=9)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "In the words of Medin and Schaffer: the sum of the similarities to the examples of A, divided by the sum of the similarities to all examples. Write it with `total_a` and `total_b`, with parentheses around the sum below the line.",
            "Check by hand with the first case: the sum for A is 0.5 and the sum for B is 0.125, and 0.5 of 0.625 is 0.8. Which sum goes above the line, and which below it?",
            "`    return ___`",
        ],
        why="`total_a / (total_a + total_b)` is the share of all similarity that goes to A: 0.5 when the item resembles both groups equally, close to 1 when it resembles only A. With one example per group, the prototypes, it is the prototype model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_close():
    mo.md(r"""
    ### Exercise 3. Close to the prototype, and still hard

    Use your picture of Exercise 1.
    """)
    return


@app.cell(hide_code=True)
def choice_close_cell():
    choice_close = L.choice(
        "close",
        question="The exemplar model gives 1010 a higher chance of A than 1110, although 1110 is closer to the prototype 1111. Why does 1110 come out lower?",
        options={
            "ones": "1010 has more features with the value 1 than 1110",
            "right": "1110 differs in one feature from two examples of B, 1100 and 0110",
            "seen": "1110 is not one of the five examples of A",
            "only_a": "The exemplar model compares an item with the examples of A only, and those lie closer to 1010, since B plays no part",
        },
        correct="right",
        why={
            "right": "Right: 1100 and 0110 each give 1110 a similarity of 0.5, so its sum for B is 1.1875 against 0.875 for 1010, while both sums for A are 2.25. Which items did people find harder to learn?",
            "ones": "1010 has two features with the value 1, and 1110 has three. What makes the sum for B of 1110 larger?",
            "seen": "1110 is A1, the first example of A. What makes its sum for B larger than that of 1010?",
            "only_a": "Both sums count: the chance is the sum for A as a share of the sum for both groups, and the sums for A are equal, 2.25. Where does the difference come from?",
        },
    )
    choice_close
    return (choice_close,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Forgetting and remembering: Ebbinghaus, spacing and testing](/course/open/cog-forgetting-curve?lang=en), memory kept and lost what was learned; the exemplar model assumes that each example stays in memory, and the prototype model keeps only a summary. With [Ask the neighbors: k-nearest neighbors](/course/open/ml-knn?lang=en), the nearest examples voted; here, every example counts, the near ones more than the far ones. In *Learning like a child: core knowledge, Piaget and Vygotsky*, you see what babies already seem to know, and how children learn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_close, result_chance, result_similarity):
    L.wrap_up(result_similarity, result_chance, choice_close)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
