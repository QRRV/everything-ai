# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-image-milestones. Route: course/route/lessen/generatief.yaml. Checks and the timeline: checks.py; the table: milestones.csv.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-image-milestones", "en")
    C = L.checks   # the table of milestones, the course's answers and the timeline


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Tables with pandas](/course/open/data-pandas?lang=en) and [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mask():
    quick_mask = L.choice(
        "quick-mask",
        question="`df` is a table of a week of weather, with a column `temp`. What does `df[df[\"temp\"] > 20]` give?",
        options={
            "right": "The whole rows of the days warmer than 20",
            "column": "The column `temp`, with only its numbers above 20",
            "mask": "`True` or `False` for every day",
            "count": "The number of days warmer than 20",
        },
        correct="right",
        why={
            "right": "The mask `df[\"temp\"] > 20` is `True` or `False` for every day, and between the square brackets of `df` it keeps the whole rows where it is `True`. In this lesson the same kind of mask keeps the image generators with open weights.",
            "column": "Between the square brackets of `df`, a mask keeps whole rows, with every column. What does a mask select? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "mask": "That is the mask itself, `df[\"temp\"] > 20`. What happens when you put it between the square brackets of `df`? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "count": "A mask between square brackets gives no number. What does it keep? See [Tables with pandas](/course/open/data-pandas?lang=en).",
        },
    )
    quick_mask
    return (quick_mask,)


@app.cell(hide_code=True)
def quick_check_boats():
    quick_boats = L.choice(
        "quick-boats",
        question="The course asked Stable Diffusion 1.5 for *a harbor at dawn, no boats, oil painting*. Why were there boats in the picture?",
        options={
            "right": "In its training texts, a word names what is in the picture",
            "tokens": "The prompt had more than 75 tokens, so *no* was cut off",
            "seed": "Seed 0 happens to give boats, whatever the prompt says about them",
        },
        correct="right",
        why={
            "right": "In the text that came with a picture on the web, *boats* almost always means there are boats, and the model never learned what *no* means. What a model learned from shapes what it can do: that holds for every image generator in this lesson.",
            "tokens": "That prompt has a few tokens, far fewer than 75. What did the model learn from? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
            "seed": "With *boats* in the negative prompt and the same seed, the boats were gone. What did the model learn that a word means? See [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en).",
        },
    )
    quick_boats
    return (quick_boats,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In January 2021 an image generator made pictures of 256 by 256 pixels that rarely looked real; five years later it makes pictures that are hard to tell from photos, and the names come and go: DALL-E, Midjourney, Stable Diffusion, FLUX, Nano Banana. Knowing where each comes from helps you choose. Some you can only use through the maker's website or app: your prompts go to the maker, and the maker decides what you may make. Others have open weights: you download them and run them on your own computer, as you did with Stable Diffusion 1.5 in [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en). This lesson goes through the milestones from 2021 to 2026, and you answer questions about them with pandas.

    **An everyday example.** A dish in a restaurant and a published recipe: you can taste both, but only with the recipe can you cook the dish at home, change it and serve it to others. A closed model is the dish; open weights are the recipe, though usually without the list of where the ingredients came from.
    """)
    return


@app.cell(hide_code=True)
def predict_wait():
    guess_wait = L.guess(
        "wait-sd",
        question="DALL-E 2 was announced in April 2022, and you could use it only through OpenAI. How long did it take until Stable Diffusion came out, an image generator whose weights anyone could download?",
        options={
            "right": "About 4 months",
            "two": "About 2 years",
            "five": "About 5 years",
        },
        reveal="**About 4 months.** DALL-E 2 was announced on 13 April 2022, and Stable Diffusion came out on 22 August 2022: 131 days later. It was not the same model: Stable Diffusion came from other researchers, with another design. But four months later anyone with a graphics card could make such pictures on their own computer, while DALL-E 2 stayed closed. In Exercise 3 you count such waits yourself.",
    )
    guess_wait
    return (guess_wait,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The course made a table of 19 milestones, from DALL-E in January 2021 to ChatGPT Images 2.5 in September 2026: for each, its date, its maker, whether its weights are open, and the page the date comes from. It is a selection: many more image generators came out, open and closed.

        **Four ways to make a picture.** DALL-E cut a picture into tokens, and a transformer predicted them one by one after the tokens of the prompt, as a language model predicts words. GLIDE, DALL-E 2 and Imagen used diffusion: they start from noise and remove it in steps, on the pixels themselves. Stable Diffusion does that on a small **latent** of 64 by 64 instead of 512 by 512 pixels, which is far less work: **latent diffusion**, which the lesson *Inside Stable Diffusion: text encoder, denoiser and decoder* takes apart. Stable Diffusion 3 and FLUX.1 replaced its denoiser with a transformer. And since 2025, chat models make pictures in a conversation: you ask for a picture, then for a change, and another.

        **Open and closed.** An **open-weights image model** has weights that anyone can download and run, such as Stable Diffusion, SDXL and FLUX.1 [dev]. A **closed model** keeps its weights with its maker: you use it through the maker's website, app or API, as with DALL-E 2, Midjourney and Nano Banana Pro. Open does not mean free of conditions: the license of FLUX.1 [dev] does not allow commercial use, and Ideogram 4.0 requires payment for it. And open weights say nothing about the training data, which is often not published.

        **Days after DALL-E.** The column `day` counts the days from DALL-E, 5 January 2021: the 594 of Stable Diffusion means 594 days later. With whole numbers, comparing and subtracting dates is easy.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **open-weights image model** | an image generator whose weights anyone can download and run on their own computer; the license may still set conditions | Stable Diffusion, FLUX.2 [dev] |
        | **closed model** | a model whose weights stay with its maker; you use it only through the maker's website, app or API | DALL-E 3, Nano Banana 2 |
        | `column.iloc[-1]` | the last value of a column by its place, as `[-1]` is the last item of a list; `.iloc[0]` gives the first | `table["name"].iloc[-1]` |
        | `column.tolist()` | the values of a column as a Python list | `table["name"].tolist()` |
        | `column.min()` | the smallest value of a column | `table["day"].min()` |
        """),
        mo.accordion({"Where the dates come from": mo.md(C.sources_md("en"))}),
        mo.md(r"""
        The slider goes through the years: each step adds the milestones of one year, in bold, and says what changed.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_years_cell():
    def _frame(year):
        return C.explore_frame(int(year), L.lang)

    explore_years = L.explore("years", "year", _frame, start=2021, low=C.YEARS[0], high=C.YEARS[-1], step=1, role="",
                              task="Go through the years. In which year does the first milestone with open weights come, and what changes in 2025?")
    explore_years
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    In the table, the first milestone with open weights comes in 2022, four months after DALL-E 2, and from then on the table has open and closed models next to each other. The way of making pictures changed four times in five years: from tokens to diffusion on pixels, to diffusion on a latent, to a transformer as denoiser, and into chat models.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To answer a question about the milestones with the table:

    1. Read the table with `pd.read_csv`: a row per milestone, in order of date.
    2. Keep the rows you need with a mask, such as `table[table["weights"] == "open"]` for the open weights.
    3. Narrow them down with a second mask, on another column, such as `day`.
    4. Take one column, and from it what you need: all its values, the last one with `.iloc[-1]`, or the smallest with `.min()`.
    5. Say what the answer means, and that it is about the course's selection of 19 milestones, not about every image generator.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 4 of the recipe, for the open milestones of 2025. The table is in the lesson's folder. A list of column names between square brackets gives a smaller table, as in [Tables with pandas](/course/open/data-pandas?lang=en), and `.head(3)` gives its first three rows. The comments with `#` say what each line shows. Run the cell.
    """)
    return


@app.cell
def example_table():
    import pandas as pd

    table = pd.read_csv("lessons/gen-image-milestones/milestones.csv")
    # four columns of the first three rows
    print(table[["date", "day", "name", "weights"]].head(3))
    # the rows of 2025, and of those the ones with open weights
    in_2025 = table[table["year"] == 2025]
    open_2025 = in_2025[in_2025["weights"] == "open"]
    # their names as a list
    print(open_2025["name"].tolist())
    # the last name of that column, and the smallest day
    print(open_2025["name"].iloc[-1], open_2025["day"].min())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The cell prints three rows of four columns: DALL-E on day 0, GLIDE on day 349 and DALL-E 2 on day 463, all three closed; the numbers 0, 1 and 2 at the left are the row labels. Then `['Qwen-Image', 'FLUX.2']`: of the five milestones of 2025, two have open weights. And `FLUX.2 1672`: the last name, and the smallest day, that of Qwen-Image on 4 August 2025. `.iloc[-1]` takes the last value by its place, whatever its row label; the rows are in order of date, so the last one is the newest.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_open():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which models have open weights

        `open_names(table)` gets a table of milestones and gives back the names of the ones with open weights, as a column. Replace the first `...`, after `opened =`, with the rows of `table` whose `weights` is `"open"`, and the second with the column `name` of `opened`.

        The check calls `open_names(C.MILESTONES)`, the table of the worked example. Then a table of made-up models, `C.MADE_UP`, and the milestones before Stable Diffusion, `C.BEFORE_SD`.
        """),
        L.task("Pick the image generators with open weights out of the table."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open():
    box_open = L.code_box("open", lines=4)
    box_open
    return (box_open,)


@app.cell(hide_code=True)
def check_open(box_open):
    result_open = L.check("open", box_open.value)
    result_open
    return (result_open,)


@app.cell(hide_code=True)
def hints_open():
    L.hints(
        "open",
        [
            "Step 2 of the recipe: compare the column `weights` with the text `\"open\"`. That gives a mask: `True` for every row with open weights.",
            "A mask between the square brackets of a table keeps the rows where it is `True`, and a column name between the square brackets of a table gives that column.",
            "`    opened = table[___]` and `    return opened[___]`",
        ],
        why="`opened = table[table[\"weights\"] == \"open\"]` keeps the seven rows with open weights, and `return opened[\"name\"]` gives their names, from Stable Diffusion to Ideogram 4.0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_newest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The newest open model on a day

        `newest_open(table, day)` gives the name of the newest image generator with open weights that was out on that day: the one you could download then. `opened` already holds the rows with open weights. Replace the first `...`, after `known =`, with the rows of `opened` with a `day` up to and including `day`, and the second with the last name among them: the rows are in order of date.

        The check calls `newest_open(C.MILESTONES, 1000)`: day 1000 is 2 October 2023. Then day 800 in `C.MADE_UP`, the day of Stable Diffusion 3 Medium (1254), the day of Stable Diffusion itself (594), and days 1700 and 2072.
        """),
        L.task("Find the newest open-weights image model on a given day."),
    ])
    return


@app.cell(hide_code=True)
def exercise_newest():
    box_newest = L.code_box("newest", lines=5)
    box_newest
    return (box_newest,)


@app.cell(hide_code=True)
def check_newest(box_newest):
    result_newest = L.check("newest", box_newest.value)
    result_newest
    return (result_newest,)


@app.cell(hide_code=True)
def hints_newest():
    L.hints(
        "newest",
        [
            "Step 3 of the recipe: a second mask, on the column `day` of `opened`. A milestone that came out on `day` itself was out on that day too.",
            "A comparison that is `True` for the day itself too means *at most*. The newest one is in the last row, and `.iloc[-1]` gives the last value of a column.",
            "`    known = opened[opened[\"day\"] ___ day]` and `    return known[___].iloc[-1]`",
        ],
        why="`known = opened[opened[\"day\"] <= day]` keeps the open ones that were out on that day, and `return known[\"name\"].iloc[-1]` gives the newest name among them: `\"SDXL\"` on day 1000.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wait():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How long until open

        `wait(table, name)` gives the number of days from a milestone to the next one in the table with open weights. `start` is the day of the milestone `name`, and `opened` holds the rows with open weights. Replace the first `...`, after `later =`, with the rows of `opened` with a `day` after `start`, and the second with the number of days from `start` to the smallest `day` among them.

        The check calls `wait(C.MILESTONES, "DALL-E 2")`, the question of the guess. Then Imagen, DALL-E, Stable Diffusion itself, DALL-E 3 and 4o image generation, and Model C in `C.MADE_UP`.
        """),
        L.task("Work out how long it took until the next model with open weights came."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wait():
    box_wait = L.code_box("wait", lines=6)
    box_wait
    return (box_wait,)


@app.cell(hide_code=True)
def check_wait(box_wait):
    result_wait = L.check("wait", box_wait.value)
    result_wait
    return (result_wait,)


@app.cell(hide_code=True)
def hints_wait():
    L.hints(
        "wait",
        [
            "Step 3 of the recipe: a mask on the column `day` of `opened`, for the days after `start`; the day of `start` itself does not count, since that is the milestone you start from.",
            "The next one has the smallest day after `start`. Which method from *New words and symbols* gives the smallest value of a column? A subtraction then gives the days between two days.",
            "`    later = opened[opened[\"day\"] ___ start]` and `    return later[\"day\"].___() - start`",
        ],
        why="`later = opened[opened[\"day\"] > start]` keeps the open ones after the milestone, and `return later[\"day\"].min() - start` gives the days until the earliest of them: 594 − 463 = 131 for DALL-E 2.",
    )
    return


@app.cell(hide_code=True)
def text_latent_choice():
    mo.md(r"""
    ### Exercise 4. A home graphics card
    """)
    return


@app.cell(hide_code=True)
def choice_latent_cell():
    choice_latent = L.choice(
        "latent",
        question="Stable Diffusion ran on a graphics card at home: Stability AI said it needed 6.9 GB of memory. What made that possible?",
        options={
            "right": "It removes noise from a latent of 64 by 64, not from 512 by 512 pixels",
            "data": "It learned from fewer pictures than DALL-E 2",
            "steps": "It makes a picture in one step instead of many",
            "open": "Open weights take up less memory on a graphics card than the weights of a closed model",
        },
        correct="right",
        why={
            "right": "A latent of 64 by 64 with 4 numbers per place holds 16,384 numbers; a picture of 512 by 512 pixels with 3 colors holds 786,432, 48 times as many. The denoiser works on the small latent at every step, and a decoder makes the picture once at the end: that is latent diffusion.",
            "data": "Stable Diffusion learned from hundreds of millions of pictures, from the web. How many pictures a model learned from does not change the memory it needs to make one picture. What does its denoiser work on, at every step?",
            "steps": "Stable Diffusion took dozens of steps in 2022; the 4 steps of the course come from LCM-LoRA, a later addition. What does its denoiser work on, at every step?",
            "open": "Whether weights are published says nothing about their size: the same weights take the same memory, open or closed. What does the denoiser work on?",
        },
    )
    choice_latent
    return (choice_latent,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Describing a picture: prompts for an image generator](/course/open/gen-image-prompts?lang=en) you made pictures with Stable Diffusion 1.5 on your own computer: that was possible because its weights are open. The masks of [Tables with pandas](/course/open/data-pandas?lang=en) picked the open models and the days out of the table, and `.iloc[-1]` and `.min()` took one value from a column. Whether a model's weights should be published at all is the question of [Open weights: for and against](/course/open/rai-open-weights?lang=en). The next lesson, *Bias, copies and fakes: what image generators get wrong*, is about what the models in this table can get wrong. Later in this domain, *From noise to a picture, step by step* shows how diffusion works, and *Inside Stable Diffusion: text encoder, denoiser and decoder* shows the latent that made Stable Diffusion small enough for a home computer.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_latent, result_newest, result_open, result_wait):
    L.wrap_up(result_open, result_newest, result_wait, choice_latent)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
