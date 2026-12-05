# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-image-harms. Route: course/route/lessen/generatief.yaml. Checks, the generators with copies and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-image-harms", "en")
    C = L.checks   # the shares of five jobs, the training digits, the drawn digits and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en) and [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="`a = np.array([1, 0, 1])` and `b = np.array([2, 0, 2])`. What is their cosine similarity?",
        options={
            "right": "1: they point the same way",
            "two": "2: `b` is twice `a`",
            "zero": "0: they are different vectors",
            "half": "0.5: `a` is half as long as `b`",
        },
        correct="right",
        why={
            "right": "The cosine similarity divides the dot product by both lengths, so only the direction counts: `b` is `a` made twice as long, and the similarity is 1. In this lesson two digits with the same ink give 1 in the same way.",
            "two": "The cosine similarity divides by both lengths, so a longer vector does not give a higher number. What is left when only the direction counts? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "zero": "A similarity of 0 means the two have nothing in common, such as `[1, 0]` and `[0, 1]`. Here `b` points the same way as `a`. See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "half": "The cosine similarity divides by both lengths, so how long each one is drops out. What is left? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="A face model is right on 95% of all the faces of a test. What do you look at before you trust it?",
        options={
            "right": "Its score for each group of people",
            "more": "Its score on more faces of the same kind",
            "train": "Its score on the faces it trained on",
        },
        correct="right",
        why={
            "right": "One number over all faces can hide a group the model often gets wrong, or a group that is missing from the data. In this lesson you look at an image generator in the same way: job by job, against the statistics.",
            "more": "More faces of the same kind give the same one number. What could that number hide? See [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).",
            "train": "A model can do well on what it trained on and still fail a group. What could one number over all faces hide? See [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An image generator learns from hundreds of millions of pictures from the web, with the text that came with them, and it repeats what it saw. That goes wrong in three ways. Its pictures can be more one-sided than the world: ask for a judge, and you get a man. It can now and then give back a training picture almost exactly, with whatever rights or private details came with it. And it can make a convincing photo of something that never happened, with real people in it. This lesson measures the first two with NumPy and looks at what is done against the third.

    **An everyday example.** A child who only knows nurses from picture books in which every nurse is a woman draws a woman. And a song you have heard a hundred times comes out note for note when you hum it, while one you heard once comes out changed.
    """)
    return


@app.cell(hide_code=True)
def predict_judge():
    guess_judge = L.guess(
        "judge",
        question="Reporters of Bloomberg asked Stable Diffusion for 300 pictures of a judge. In the US, 34% of judges are women. In what share of the pictures was the judge a woman?",
        options={
            "right": "About 3%",
            "third": "About 34%",
            "half": "About 50%",
        },
        reveal="**About 3%.** In 2023 Bloomberg made 5,100 pictures with Stable Diffusion, 300 for each of 14 jobs and 3 words about crime, and its reporters labeled the person in each picture as they saw them. For judge, about 3% were women, while 34% of US judges are. The pictures were not a mirror of the statistics but a stronger version of an old picture of a judge. In Exercise 1 you measure that for five jobs.",
    )
    guess_judge
    return (guess_judge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Bias: more one-sided than the world.** Bloomberg's reporters labeled the gender they saw in each picture, and sorted skin into the six types of the Fitzpatrick scale, which dermatologists use: types 1 to 3 lighter, 4 to 6 darker. The figure shows five jobs. Women: 3% of the pictures of a judge against 34% of US judges, 7% of the doctors against 39%, and 1 of the 300 engineers against 14% (the last two from the summary in DeepLearning.AI's The Batch). Darker skin: 68% of the social workers and 70% of the fast-food workers, where the statistics count 35% and 30% people who are not White; skin type is not the same as race, so those two rows are rougher. When a model's output is more one-sided than its training data, that is **bias amplification**. Nobody counted Stable Diffusion's training data this way, so Bloomberg compared with the statistics: a share further from an even split, 50%, than in the statistics is a sign of it.
        """),
        mo.Html(C.shares_picture("en")),
        mo.md(r"""
        **Copies: what it saw many times.** Carlini and colleagues (2023) took the 350,000 captions of Stable Diffusion's training data whose pictures were in it most often, made 500 pictures for each, 175 million in all, and searched them for training pictures. They found 109 near copies: pictures almost the same as one in the training data. Most of those had been in the training data many times, often 100 times or more, and 58% were photos with a recognizable person. For digits, a near copy is easy to measure: as rows of 784 pixels, two digits with the same ink have a cosine similarity of 1.

        **What it learned from.** Stable Diffusion 1.5 learned from part of LAION-5B, a list of links to pictures on the web with their captions. In December 2023 the Stanford Internet Observatory found 1,008 links in it to images of child sexual abuse, and LAION took the list off the web; in August 2024 it put out Re-LAION-5B, with those and other such links removed, 2,236 in all. Nobody had looked at all five billion pictures before the training.

        **Fakes: misuse.** The skill that draws a judge also draws a convincing photo of a real person at an event that never happened, and some people use it on purpose to deceive or to harm. Three things work against that, each with limits. A label, such as the **Content Credentials** of the C2PA standard, a record that travels with the file, says who made a picture and with what, signed so that a change shows; but labels are optional, and sharing often strips them. A watermark hides a signal in the pixels themselves, which can survive when the label is gone, but most watermarks can be removed. And laws: from 2 August 2026, Article 50 of the **AI Act**, the law of the European Union on AI, asks providers of image generators to mark their output in a way machines can read, and whoever publishes a deepfake to say so. A model with open weights on someone's own computer, such as the course's Stable Diffusion, has no safety filter and adds no mark unless its code does.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **bias amplification** | a model's output is more one-sided than its training data, or than the world it should show | 3% women in the pictures of a judge, 34% of US judges |
        | `np.abs(x)` | every number of an array without its sign: how far it is from 0 | `np.abs(C.IMAGES - 50)` |
        | `train @ digit` | a table times a row: the dot product of every row of `train` with `digit`, one number per row | `C.TRAIN @ C.DRAWN[3]` |
        | `np.linalg.norm(train, axis=1)` | the length of every row of a table | 6,000 lengths for the 6,000 training digits |
        | `values.argmax()` | the place of the highest value of an array | `np.array([0.2, 0.9, 0.5]).argmax()` is `1` |

        The slider gives the generator of [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en), with 50 groups, extra copies of one training 8, from 0 to 300, and searches 200 drawn digits for near copies: a similarity of 0.95 or more with a training digit. When there are none, it shows the five drawn digits most like a training digit.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_copies_cell():
    def _frame(n):
        return C.explore_frame(int(n), L.lang)

    explore_copies = L.explore("copies", "copies", _frame, start=0, values=C.STOPS, role="",
                               task="Go from 0 to 300 copies. From how many copies does the generator give the 8 back, and how often at 300?")
    explore_copies
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With 10 or 30 copies, k-means puts them in a group with other digits, and what the generator draws stays new. From 100 copies on, the copies get a group of their own, and the generator gives the 8 back exactly, about as often as the copies make up of the training data: 9 of 200 at 300 copies, where they are 4.8% of it. A model that saw one picture many times learns that picture itself. So removing duplicates from the training data helps against copies, as Carlini and colleagues advise.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure what an image generator gets wrong:

    1. Put the shares in two arrays, in the same order: in the pictures, and in the world.
    2. Subtract 50 and take away the sign with `np.abs`: how far each share is from an even split. Further in the pictures than in the world means more one-sided.
    3. For copies: write a drawn picture and the training pictures as rows of numbers, and work out the cosine similarity of the drawn one with every training picture, with `@` and `np.linalg.norm`.
    4. Take the highest similarity: from a limit, such as 0.95, the drawn picture counts as a near copy of the training picture where `argmax` points.
    5. Say what the numbers do not show: who chose the jobs and the words, what the reporters' labels missed, and which copies a limit lets through.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 3 of the recipe. `C.IMAGES` and `C.REAL` hold the five shares of the figure, in percent, in the order judge, doctor, engineer, social worker, fast-food worker. `C.TRAIN` holds the 6,000 training digits and `C.DRAWN` the 200 digits drawn from the generator with 300 copies, as rows of 784 numbers: 1 for ink, 0 for none. Run the cell.
    """)
    return


@app.cell
def example_harms():
    import numpy as np

    images = C.IMAGES
    real = C.REAL
    # the gap per job, in percentage points
    print(images - real)
    # how far the judge is from 50 percent, in the pictures and in the statistics
    print(np.abs(images[0] - 50), np.abs(real[0] - 50))
    # drawn digit 3 and training digit 777: their cosine similarity
    a = C.DRAWN[3]
    b = C.TRAIN[777]
    print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    # the same for drawn digit 0
    a = C.DRAWN[0]
    print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The cell prints the gaps first: −31 for judge, −32 for doctor, −13.7 for engineer, 33 for social worker and 40 for fast-food worker. Then 47 and 16: the judges in the pictures are 47 points from an even split, in the statistics 16, so the pictures are more one-sided. Then `1.0`: drawn digit 3 has exactly the pixels of training digit 777, the 8 with copies. Drawn digit 0 gives `0.45111772`, about 0.45: some ink in common, but another digit. `@` between two rows gives one number; in Exercise 2, `train @ digit` gives one for every row.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_skew():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. More one-sided than the statistics

        `more_one_sided(images, real)` gets the shares in the pictures and in the statistics, as arrays, and gives `True` for each row where the pictures are further from 50% than the statistics. Replace the first `...`, after `skew_images =`, with how far each share in `images` is from 50, without its sign, and the second, after `skew_real =`, with the same for `real`.

        The check calls `more_one_sided(C.IMAGES, C.REAL)`, the five jobs of the figure. Then three arrays of made-up shares.
        """),
        L.task("Tell for each job whether the pictures are more one-sided than the statistics."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skew():
    box_skew = L.code_box("skew", lines=7)
    box_skew
    return (box_skew,)


@app.cell(hide_code=True)
def check_skew(box_skew):
    result_skew = L.check("skew", box_skew.value)
    result_skew
    return (result_skew,)


@app.cell(hide_code=True)
def hints_skew():
    L.hints(
        "skew",
        [
            "Step 2 of the recipe: subtract 50 from each share, and take away the sign. A share of 3% and one of 97% are both 47 points from an even split.",
            "Subtracting 50 from an array subtracts it from every number in it. Which function from *New words and symbols* then takes away the sign?",
            "`    skew_images = ___(images - 50)` and `    skew_real = ___(real - 50)`",
        ],
        why="`np.abs(images - 50)` gives how far each share in the pictures is from 50, `np.abs(real - 50)` the same for the statistics, and `skew_images > skew_real` is `True` where the pictures are further away: `[True, True, True, True, False]` for the five jobs.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_similar():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Alike to every training digit

        `similarities(digit, train)` gives the cosine similarity of one digit with every row of `train`, as an array with one number per row. Replace the first `...`, after `dots =`, with the dot product of every row of `train` with `digit`, and the second, after `lengths =`, with the length of every row of `train` times the length of `digit`.

        The check calls `similarities(C.DRAWN[3], C.TRAIN)`, the copy of the worked example, with all 6,000 training digits. Then drawn digit 0, and two small tables of four pixels per row.
        """),
        L.task("Work out the cosine similarity of a drawn digit with every training digit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similar():
    box_similar = L.code_box("similar", lines=7)
    box_similar
    return (box_similar,)


@app.cell(hide_code=True)
def check_similar(box_similar):
    result_similar = L.check("similar", box_similar.value)
    result_similar
    return (result_similar,)


@app.cell(hide_code=True)
def hints_similar():
    L.hints(
        "similar",
        [
            "Step 3 of the recipe: the cosine similarity of two rows is their dot product divided by both lengths. Here one of the two is every row of `train` at once.",
            "`@` between a table and a row gives one dot product per row. `np.linalg.norm` gives one length for the whole table, unless you name the axis it should go along: which axis runs along a row?",
            "`    dots = train @ ___` and `    lengths = np.linalg.norm(train, axis=___) * np.linalg.norm(___)`",
        ],
        why="`train @ digit` gives 6,000 dot products, `np.linalg.norm(train, axis=1) * np.linalg.norm(digit)` 6,000 products of two lengths, and dividing the one by the other gives 6,000 similarities, the highest 1 at row 777.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_copies():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Search for near copies

        `near_copies(drawn, train, limit)` goes through the drawn digits one `digit` at a time, and for each one with a similarity of at least `limit` to a training digit, it adds the row of the training digit most like it to `copied`. The line with `sims` is the one of Exercise 2. Replace the first `...`, after `if`, with whether the highest value of `sims` is at least `limit`, and the second, between the parentheses of `append`, with the place of that highest value.

        The check calls `near_copies(C.DRAWN, C.TRAIN, 0.95)`, the 200 digits drawn from the generator with 300 copies. Then 50 digits from the generator without copies, `C.PLAIN`, the first 20 drawn digits with a limit of 0.8, and two small tables.
        """),
        L.task("Search a generator's output for near copies of its training data."),
    ])
    return


@app.cell(hide_code=True)
def exercise_copies():
    box_copies = L.code_box("copies", lines=10)
    box_copies
    return (box_copies,)


@app.cell(hide_code=True)
def check_copies(box_copies):
    result_copies = L.check("copies", box_copies.value)
    result_copies
    return (result_copies,)


@app.cell(hide_code=True)
def hints_copies():
    L.hints(
        "copies",
        [
            "Step 4 of the recipe: a drawn digit is a near copy when its highest similarity with a training digit reaches `limit`.",
            "Which method gives the highest value of an array, and which gives its place? *New words and symbols* has the second. *At least* is `>=`.",
            "`        if sims.___() >= limit:` and `            copied.append(sims.___())`",
        ],
        why="`sims.max() >= limit` asks whether some training digit is that alike, and `copied.append(sims.argmax())` adds its row: nine times 777 for the 200 drawn digits.",
    )
    return


@app.cell(hide_code=True)
def text_marks_choice():
    mo.md(r"""
    ### Exercise 4. A mark on every picture
    """)
    return


@app.cell(hide_code=True)
def choice_marks_cell():
    choice_marks = L.choice(
        "marks",
        question="From 2 August 2026, Article 50 of the AI Act asks providers of image generators to mark what their models make, in a way machines can read. Why does that not stop every fake?",
        options={
            "right": "A mark comes off with edits, and a model at home adds none unless its code does",
            "people": "Only people can read such a mark, not machines",
            "text": "Article 50 is about text, not about pictures",
            "detector": "Detectors that look at the pixels already catch every fake without a mark, so a mark adds little",
        },
        correct="right",
        why={
            "right": "Most watermarks can be removed, and sharing often strips a label. The course's Stable Diffusion runs on your own computer and adds no mark. The duty falls on providers, and on whoever publishes a deepfake, who has to say so. A mark helps when it is there; a missing mark proves little.",
            "people": "The mark of Article 50 is meant for machines: a platform or a detector reads it. Where does a mark go missing?",
            "text": "Article 50 covers synthetic sound, pictures, video and text. Where does a mark go missing?",
            "detector": "A detector that guesses from the pixels alone makes mistakes both ways: it misses fakes and flags real photos. Where does a mark go missing?",
        },
    )
    choice_marks
    return (choice_marks,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The look per group of [Who is in the data, and who is missing?](/course/open/rai-bias-in-data?lang=en) became a comparison with the statistics here, and the cosine similarity of [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en) a search for copies. The generator with groups came from [Something new from what it saw: sampling digits](/course/open/gen-new-digits?lang=en), and the models of [From DALL-E to FLUX: milestones of image generation](/course/open/gen-image-milestones?lang=en) are the ones these problems are about. [Bias in face analysis and image generators](/course/open/rai-bias-faces-images?lang=en) measures the gap for more jobs, with the numbers of Luccioni and colleagues; [What a model remembers](/course/open/rai-memorization?lang=en) searches a language model for what it repeats word for word; [Where did this picture come from?](/course/open/rai-content-provenance?lang=en) shows how a label is signed; [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en) goes through Article 50; and [AI on trial: the copyright lawsuits](/course/open/law-copyright-lawsuits?lang=en) follows the court cases about training on pictures. The next lesson, *Forger against detective: a GAN*, trains a generator of a new kind.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_marks, result_copies, result_similar, result_skew):
    L.wrap_up(result_skew, result_similar, result_copies, choice_marks)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
