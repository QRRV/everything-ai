# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-copyright-lawsuits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-copyright-lawsuits", "en")
    C = L.checks   # open_claims, decided and share_won, the claims, the made-up claims, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_soft():
    quick_soft = L.choice(
        "quick-soft",
        question="Copyright is set out in national acts that courts enforce. A group of AI companies also signs a voluntary code about the rights of creators. Which of the two is soft law?",
        options={
            "copyright": "The copyright acts",
            "right": "The voluntary code of the companies",
            "both": "Both, since neither was written for AI",
            "neither": "Neither: soft law only means the guidelines that a regulator writes for one sector, so companies cannot make it",
        },
        correct="right",
        why={
            "right": "Right: a code that companies sign of their own accord guides behavior without binding them, while copyright acts are hard law that a court enforces. Which courts have ruled on AI and copyright so far?",
            "copyright": "Copyright acts bind everyone, and a court can enforce them with sanctions: that makes them hard law. Which of the two binds nobody? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
            "both": "What counts is whether a rule binds, not whether it was written for AI: copyright acts bind, and a voluntary code does not. Which one is soft law, then? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
            "neither": "Soft law is any rule that guides behavior without binding, even when a sector writes it itself, as in self-regulation. Which of the two binds nobody? See [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en).",
        },
    )
    quick_soft
    return (quick_soft,)


@app.cell(hide_code=True)
def quick_check_count():
    quick_count = L.choice(
        "quick-count",
        question="In a table `df`, the column `df[\"won\"]` has 7 rows, and 2 of them are `NaN`. What does `df[\"won\"].count()` give?",
        options={
            "seven": "7: count counts rows",
            "right": "5: count skips missing values",
            "two": "2: count counts the missing values",
            "error": "An error, since a column with missing values cannot be counted until you fill them in",
        },
        correct="right",
        why={
            "right": "Right: `.count()` counts only the values that are not missing, and `.size()` counts every row. What would a claim without a ruling look like in a table of lawsuits?",
            "seven": "That is what `.size()` or `len` gives: every row, missing or not. What does `.count()` leave out? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "two": "`.isna().sum()` counts the missing values; `.count()` counts the others. How many values are not missing? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "error": "pandas counts a column with missing values without trouble: it just leaves them out. How many are left? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_count
    return (quick_count,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Generative models are trained on texts, images and songs that people made, and some of them can give parts back. Since 2023, authors, photographers, news organizations and collecting societies have taken AI companies to court over it. In [Where does this data come from?](/course/open/data-provenance?lang=en), you wrote down where a dataset comes from and under which license; these lawsuits are about copies that nobody asked permission for. By 2 December 2026, courts in Germany, the UK and the US had ruled on parts of five of them, and they did not all agree. In this lesson, you put the claims of these cases in a table, and write functions that find the open claims, count the rulings per group, and give the share of the rulings that the rightholders won.

    **An everyday example.** Learning a song by ear is one thing; selling recordings of it is another; and singing it word for word on a stage is a third. The courts ask the same of AI: where the copy is, and what it is for.
    """)
    return


@app.cell(hide_code=True)
def predict_gema():
    guess_gema = L.guess(
        "gema",
        question="GEMA, the German society that manages the rights of songwriters, sued OpenAI over nine German song lyrics that ChatGPT could give almost word for word. Did the court in Munich find a copy of the lyrics inside the model itself? Answer before you read on.",
        options={
            "numbers": "No: a model holds only numbers, not texts",
            "right": "Yes: the lyrics were memorized, so the model holds copies",
            "output": "Only the answers held copies, not the model",
            "europe": "The court did not decide, and asked the Court of Justice of the European Union, since only that court can say what a copy in a model is",
        },
        reveal="**Yes.** On 11 November 2025, the Regional Court of Munich I held that the lyrics were \"reproducibly contained in the model\", as Taylor Wessing summarizes it, and that the exception for text and data mining does not cover a copy inside a model. A week earlier, on 4 November 2025, the High Court in London had reached another conclusion for Stable Diffusion and the photos of Getty Images: \"the model weights are not themselves an infringing copy and they do not store an infringing copy.\" In Exercise 2 and Exercise 3, you count such rulings per country.",
    )
    guess_gema
    return (guess_gema,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Copyright.** Copyright is the exclusive right of the maker of an original work, such as a text, an image, a song or a piece of code, to decide who may copy, share or adapt it. Whoever copies a protected work without permission infringes the copyright, unless an exception allows the copy: in the EU, for example, an exception for text and data mining, and in the US, fair use. Copyright is national: the courts of each country judge the copies made there. Getty Images abandoned its claim about training in London, since "the alleged copying of its images took place in the US and so the UK court did not have jurisdiction", as Bryan Cave Leighton Paisner reports.

        **Three places for a copy.** An AI copyright case can be about three places. Training: the copies made to build a dataset or to train a model. The model: whether the trained model itself holds a copy, as when a model has memorized a text so well that it can give the text back almost exactly. Output: whether what the model gives reproduces a work. The picture puts the five lawsuits of this lesson in those three places.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Training.** In Kneschke v. LAION, a stock photographer sued LAION, a non-profit in Hamburg that builds open datasets of images and their descriptions, over one photo that LAION downloaded in 2021. On 10 December 2025, the Higher Regional Court of Hamburg rejected the appeal: the exception for scientific research covered the download, and the exception for text and data mining too, since "a reservation of rights expressed in natural language was insufficient to meet the standard of machine-readability", as Bird & Bird summarizes it. In Thomson Reuters v. Ross, ROSS built a search tool for court opinions and trained it on memos written with the headnotes of Westlaw, the legal research service of Thomson Reuters; the ruling covers 2,243 headnotes. In February 2025, Judge Stephanos Bibas rejected fair use, and on 29 September 2026, the Court of Appeals for the Third Circuit affirmed, calling it "no more than an ordinary copyright case". The court stressed that "ROSS's AI was not a generative AI", so the question for generative models stays open.
        """),
        mo.md(r"""
        **The model and the output.** In GEMA v. OpenAI, the Regional Court of Munich I held on 11 November 2025 that nine song lyrics were "reproducibly contained in the model", that the exception for text and data mining does not cover that copy, and that answers giving the lyrics infringed too, with OpenAI responsible and not the users. As IRIS Merlin reports: "OpenAI was therefore ordered to refrain from reproducing the nine song lyrics at issue, both in the model and in outputs." In Getty Images v. Stability AI, Mrs Justice Joanna Smith of the High Court in London held on 4 November 2025 that Stable Diffusion was not an infringing copy: "the model weights are not themselves an infringing copy and they do not store an infringing copy." Getty won a limited part of its trade mark claim, over watermarks in some generated images, and appealed on copyright; the Court of Appeal heard the case in November 2026. The New York Times sued Microsoft and OpenAI on 27 December 2023 over training and outputs both. On 4 April 2025, Judge Sidney H. Stein let the claims of direct infringement go forward, and up to 2 December 2026, the course found no ruling on fair use.
        """),
        mo.md(r"""
        **The claims as a table.** `C.CLAIMS` holds one row per claim of these five cases, as the course reads them, with the columns `"case"`, `"country"`, `"year"`, `"work"`, `"stage"` and `"won"`. `"stage"` is `"training"`, `"model"` or `"output"`. `"won"` is `1.0` when the rightholders won at the latest ruling, `0.0` when they lost, and `NaN`, a missing value, when no court has ruled on the claim. Claims that were abandoned and claims outside copyright are left out. A missing value is not a loss: `.isna()` finds it, `.count()` counts only the values that are not missing while `.size()` counts every row, and `.mean()` skips the missing values, so the mean of `"won"` is the share of the rulings that the rightholders won. `C.MORE_CLAIMS` holds eight claims between made-up parties, made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **copyright** | KOP-ee-ryt | the exclusive right of the maker of an original work, such as a text, image, song or piece of code, to decide who may copy, share or adapt it; AI raises questions both about training on such works and about the output | `C.CLAIMS` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026, and most of these rulings can still change on appeal: Getty's appeal waits for a judgment, and the court in Hamburg allowed a further appeal. For the German cases and for Kneschke v. LAION, the course read summaries by law firms and the European Audiovisual Observatory, not the judgments."),
        L.watch_out("A share of rulings won is not a score of who is right. Each court ruled on its own works, its own law and its own evidence: the lyrics in Munich were memorized and given back almost word for word, while the court in London found that the weights of Stable Diffusion store no copy of the photos. Five cases are far too few to say where the law is going."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read an AI copyright case, as the course simplifies it:

    1. Which country's court rules, and on copies made where?
    2. Which place is the claim about: training, the model or the output?
    3. What kind of work is it, and is it original enough to be protected?
    4. Does an exception allow the copy, such as research or text and data mining in the EU, or fair use in the US?
    5. Has a court ruled on the claim yet, or is it still open?
    6. Can the ruling still change on appeal?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CLAIMS` holds the seven claims of the five cases, with the columns `"case"`, `"country"`, `"year"`, `"work"`, `"stage"` and `"won"`. The cell shows three of the columns, then the number of rows, the number of rulings, the wins and their mean, and the number of claims per country. Run the cell.
    """)
    return


@app.cell
def example_copyright():
    print(C.CLAIMS[["case", "stage", "won"]])
    print(len(C.CLAIMS), C.CLAIMS["won"].count(), C.CLAIMS["won"].sum(), C.CLAIMS["won"].mean())
    print(C.CLAIMS.groupby("country").size())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The table shows `NaN` for the two claims of the New York Times. `len(C.CLAIMS)` counts all `7` rows, `C.CLAIMS["won"].count()` only the `5` values that are not missing, and `.sum()` adds up the `3.0` wins. `.mean()` skips the missing values too: `3` wins of `5` rulings give `0.6`. `C.CLAIMS.groupby("country").size()` counts the rows per country: Germany `3`, UK `1` and US `3`, open claims included. In Exercise 1, `open_claims` gives the open claims; in Exercise 2, `decided` counts per group the claims with a ruling; in Exercise 3, `share_won` gives per group the share of the rulings that the rightholders won.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_open():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which claims are still open?

        `open_claims(claims)` gives the rows of the table `claims` that no court has ruled on yet: the rows whose value in `"won"` is missing. `claims` is a table like `C.CLAIMS`. Replace the `...` with an expression that keeps exactly those rows.

        The check calls `open_claims(C.CLAIMS)`, which should give the two rows of the New York Times; the check writes a table as a list of case and stage, `["New York Times v. OpenAI: training", "New York Times v. OpenAI: output"]`. Then more cases, with the eight made-up claims of `C.MORE_CLAIMS` and tables without an open claim among them.
        """),
        L.task("Make `open_claims` give the rows of `claims` whose value in `\"won\"` is missing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open():
    box_open_claims = L.code_box("open_claims", lines=3)
    box_open_claims
    return (box_open_claims,)


@app.cell(hide_code=True)
def check_open(box_open_claims):
    result_open_claims = L.check("open_claims", box_open_claims.value)
    result_open_claims
    return (result_open_claims,)


@app.cell(hide_code=True)
def hints_open():
    L.hints(
        "open_claims",
        [
            "An open claim has a missing value in `\"won\"`. Which method of a column gives `True` where a value is missing, and how do you keep the rows of `claims` where a column of `True` and `False` is `True`?",
            "Check by hand with `C.CLAIMS[\"won\"]`: the last two values, of the two claims of the New York Times, are `NaN`. So the check expects `[\"New York Times v. OpenAI: training\", \"New York Times v. OpenAI: output\"]`.",
            "`    return claims[claims[___].___()]`",
        ],
        why="`claims[claims[\"won\"].isna()]` keeps the rows whose value in `\"won\"` is missing. In the case that the check shows first, the open claims are the only ones of 2023, so picking the rows of 2023 only shows up as wrong in the other cases, such as the made-up claims of `C.MORE_CLAIMS`, whose open claims are of 2026.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decided():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many claims have a ruling?

        `decided(claims, by)` gives, per group of the column `by`, how many claims have a ruling: how many values `"won"` has that are not missing. `claims` is a table like `C.CLAIMS`, and `by` is the name of a column, such as `"country"`. Replace the `...` with an expression that gives a Series with a number for each group.

        The check calls `decided(C.CLAIMS, "country")`, which should give `{"Germany": 3, "UK": 1, "US": 1}`, as the check writes a Series. Then `decided(C.CLAIMS, "stage")`, which should give `{"model": 2, "output": 1, "training": 2}`. Then more cases, with the column `"work"` and the made-up claims of `C.MORE_CLAIMS` among them.
        """),
        L.task("Make `decided` give, per group of `by`, how many claims have a value in `\"won\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decided():
    box_decided = L.code_box("decided", lines=3)
    box_decided
    return (box_decided,)


@app.cell(hide_code=True)
def check_decided(box_decided):
    result_decided = L.check("decided", box_decided.value)
    result_decided
    return (result_decided,)


@app.cell(hide_code=True)
def hints_decided():
    L.hints(
        "decided",
        [
            "`groupby` splits the rows of `claims` into groups by the column in `by`, and a column name in square brackets picks that column in each group. Which method counts the values that are not missing, and which counts every row?",
            "Check by hand with `C.CLAIMS` per country: Germany has three claims with a value in `\"won\"`, the UK one, and the US one, since its two claims of the New York Times are still open. So the check expects `{\"Germany\": 3, \"UK\": 1, \"US\": 1}`.",
            "`    return claims.groupby(___)[___].___()`",
        ],
        why="`claims.groupby(by)[\"won\"].count()` counts per group the values of `\"won\"` that are not missing, and a group whose claims are all open gives `0`. In the cases that the check shows first, every group has a claim with a ruling, so first keeping the ruled claims and then counting rows only shows up as wrong in the other cases, such as the news articles, whose two claims are both open.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which share did the rightholders win?

        `share_won(claims, by)` gives, per group of the column `by`, the share of the claims with a ruling that the rightholders won: the mean of `"won"`, which skips the missing values. A group whose claims are all open gets `nan`. Replace the `...` with an expression that gives a Series with a share for each group.

        The check calls `share_won(C.CLAIMS, "country")`, which should give `{"Germany": 0.67, "UK": 0.0, "US": 1.0}`, with the share of Germany rounded. Then `share_won(C.CLAIMS, "stage")`, which should give `{"model": 0.5, "output": 1.0, "training": 0.5}`. Then more cases, with the column `"work"` and the made-up claims of `C.MORE_CLAIMS` among them.
        """),
        L.task("Make `share_won` give, per group of `by`, the mean of `\"won\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share_won = L.code_box("share_won", lines=3)
    box_share_won
    return (box_share_won,)


@app.cell(hide_code=True)
def check_share(box_share_won):
    result_share_won = L.check("share_won", box_share_won.value)
    result_share_won
    return (result_share_won,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share_won",
        [
            "`groupby` splits the rows of `claims` into groups by the column in `by`. Which method gives the mean of a column, and what does it do with the missing values?",
            "Check by hand with `C.CLAIMS` per country: Germany has three rulings, two of them won, so `2 / 3`; the UK one ruling, lost; and the US one ruling, won, since its two open claims do not count. So the check expects `{\"Germany\": 0.67, \"UK\": 0.0, \"US\": 1.0}`.",
            "`    return claims.groupby(___)[___].___()`",
        ],
        why="`claims.groupby(by)[\"won\"].mean()` takes per group the mean of `\"won\"`; the missing values do not count, and a group without any ruling gets `nan`. In the cases that the check shows first, every group has a claim with a ruling, so first keeping the ruled claims only shows up as wrong in the other cases, such as the news articles, whose two claims are both open.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A claim about training in London

    Getty Images first sued Stability AI in London over the training of Stable Diffusion too.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Getty Images abandoned its claim in London about training Stable Diffusion on its photos. Why, by the report that the course read?",
        options={
            "right": "The training took place in the US, outside the reach of the UK court",
            "allowed": "UK law allows any training on photos",
            "settled": "Stability AI paid Getty to drop it",
            "original": "Stock photos are not original enough to be protected by copyright in the UK, so there was nothing to claim",
        },
        correct="right",
        why={
            "right": "Right: Bryan Cave Leighton Paisner reports that the alleged copying took place in the US, so the UK court did not have jurisdiction; copyright is national. Where would a claim about the training itself have to go?",
            "allowed": "The court in London did not rule on training at all: Getty abandoned that claim first. Where did the training take place?",
            "settled": "The case went to judgment in November 2025, and on to the Court of Appeal. What did the report say about where the copying took place?",
            "original": "The court did not decide whether the photos were original: the claim about training was abandoned for another reason. Where did the training take place?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Hard law, soft law and who writes the rules](/course/open/law-hard-and-soft-law?lang=en), you saw that copyright acts are hard law that courts enforce; in [Where does this data come from?](/course/open/data-provenance?lang=en), you wrote down where a dataset comes from; and in [One number per group: groupby](/course/open/data-groupby?lang=en), you saw that a mean per group hides how many values it rests on. Here, the courts of Munich and London reached different conclusions about copies inside a model, and the Third Circuit rejected fair use for training a search tool. By your `open_claims`, the two claims of the New York Times still wait for a ruling. By your `decided`, Germany has three claims with a ruling, the UK one and the US one. By your `share_won`, the rightholders won two of three rulings in Germany, none of one in the UK and one of one in the US: a share that rests on one ruling says little. In *Fair use in the US, and output that copies*, you see how US courts weigh fair use, and when output that copies infringes on its own.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_decided, result_open_claims, result_share_won):
    L.wrap_up(result_open_claims, result_decided, result_share_won, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
