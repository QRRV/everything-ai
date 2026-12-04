# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-makers-rights. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-makers-rights", "en")
    C = L.checks   # writer_ok, replica_ok and shares, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en), and one about [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_walk():
    quick_walk = L.choice(
        "quick-walk",
        question="In `walk`, a frame is `(1 - t) * a + t * b`. For one square that is 0 (blank) in `a` and 8 (darkest) in `b`, what is the frame at `t` 0.25?",
        options={
            "half": "4",
            "right": "2: three quarters of 0, plus a quarter of 8",
            "six": "6",
            "quarter": "0.25: the share of `b` itself, as `t` says how far the walk has come between the two works",
        },
        correct="right",
        why={
            "right": "Right: a quarter of the way along, three quarters of `a` is left and a quarter of `b` has come. What is the frame at `t` 0.75?",
            "half": "4 is halfway, at `t` 0.5, and a quarter of the way is not as far. What is a quarter of 8? See [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en).",
            "six": "6 is three quarters of 8, the frame at `t` 0.75. Which share of `b` does `t` 0.25 give? See [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en).",
            "quarter": "`t` is the share of `b`, not the value: the frame holds a quarter of the value of `b`. What is a quarter of 8? See [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en).",
        },
    )
    quick_walk
    return (quick_walk,)


@app.cell(hide_code=True)
def quick_check_book():
    quick_book = L.choice(
        "quick-book",
        question="Kris writes the text of a picture book, puts its pages in order, and makes every picture with prompts in Midjourney. By the US Copyright Office, what can Kris register?",
        options={
            "all": "The whole book, the pictures too",
            "right": "The text and the order of the pages, not the pictures",
            "none": "Nothing",
            "pictures": "Only the pictures, as the prompts that Kris wrote for them are the creative part of the book",
        },
        correct="right",
        why={
            "right": "Right: as with Zarya of the Dawn, the text and the arrangement are human authorship, and pictures made from prompts alone are not. What would Kris have to do to the pictures to claim a part of them?",
            "all": "For Zarya of the Dawn, the Office registered the text and the arrangement, not the images made with Midjourney. Which parts did Kris make? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "none": "Using AI for some parts does not take away the parts a person made. Which parts of the book are the work of Kris? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "pictures": "By the Office, prompts alone are not enough: a person has to determine enough of the expression. Which parts did Kris determine? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
        },
    )
    quick_book
    return (quick_book,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en), you made a generative work, and saw a sale of art made with AI draw a protest from artists. In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), you worked out which parts of a work made with AI can be protected, and why prompts alone are not enough. This lesson asks what the makers whose works a model learned from may ask in return. Soon after the first open image models, artists found their own names in prompts, typed to get images in their style. In the words of the painter Greg Rutkowski: "But for me and many other artists, it’s starting to look like a threat to our careers." Artists ask for three things, consent, credit and compensation, and some protect their work with tools that disturb what a model learns from it. In 2023, writers and actors in Hollywood struck for months, partly over AI, and won rules on its use. Then you write two of those rules as code, check cases against them, and share a fund among makers.

    **An everyday example.** A neighbor watches you bake bread every morning, learns your recipe by heart, and opens a bakery across the street that sells bread just like yours, under a sign with your name on it. Did the neighbor have to ask you first? Should your name be on the sign? And should part of the money come to you?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_prompts = L.guess(
        "prompts",
        question="In September 2022, the site Lexica tracked over 10 million images and prompts made with Stable Diffusion. How often had the name of the fantasy painter Greg Rutkowski been used in a prompt, and the name of Pablo Picasso? Answer before you read on.",
        options={
            "few": "About 900 for Rutkowski, and 2,000 for Picasso",
            "same": "About 2,000 each",
            "right": "About 93,000 for Rutkowski, and 2,000 or less for Picasso",
            "most": "Over 5 million for Rutkowski: one prompt in two named an artist, and most of those named Rutkowski, against a few thousand for Picasso",
        },
        reveal="**About 93,000.** By MIT Technology Review, on 16 September 2022, the name of Greg Rutkowski had been used as a prompt around 93,000 times, more than 46 times as often as Michelangelo, Pablo Picasso or Leonardo da Vinci, who brought up around 2,000 prompts each or less. Rutkowski feared for a life's work: \"I probably won’t be able to find my work out there because [the internet] will be flooded with AI art,\" Below, you read what artists ask for, and what writers and actors won.",
    )
    guess_prompts
    return (guess_prompts,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who is the author?** What follows is the state as the sources stood on 4 December 2026, and it is not legal advice. The law answers one part of the question: in the United States, only what a person determined can be protected, and prompts alone are not enough. Art asks more. Whose work is an image made with a model: the work of the person who wrote the prompts, of the people who built the model, or of the many makers whose works the model learned from? And is it original, when all of it comes from what the model saw? In April 2023, Boris Eldagsen won the Creative category of the Sony World Photography Awards with an image made with DALL-E 2, and refused the prize: "AI is not photography. Therefore I will not accept the award." Eldagsen gave such images a name of their own: "Promptography is done with prompts. Photography is done with light."

        **Style imitation.** **Style imitation** is making new work in the recognizable style of a specific maker with AI, by naming the maker in a prompt or by training a model further on the maker's work; papers call it style mimicry. A style takes a maker years to build, and a model can copy it in seconds, after training on works no one asked to use. By September 2022, the name of Greg Rutkowski had been used as a prompt around 93,000 times on Lexica, and as MIT Technology Review wrote: "Currently artists don’t have the choice to opt in to the database or have their work removed."

        **Consent, credit and compensation.** What artists ask for comes down to three words, **consent, credit and compensation**: ask before training on a work, name the maker, and pay. The Statement on AI Training of October 2024, started by the composer Ed Newton-Rex and signed by around 20,000 people within days, says it in one sentence: "The unlicensed use of creative works for training generative AI is a major, unjust threat to the livelihoods" "of the people behind those works, and must not be permitted." In the user studies of Glaze, "53% of them anticipate reducing or removing their online artwork, if they haven’t already.", and 55% expected that to hurt their careers. Paying is hard to do well. In October 2022, the image library Shutterstock set up a fund for the contributors whose images trained models, and "The amount that goes into the Shutterstock Contributor Fund will be proportional to the value of the dataset deal". A researcher at CQUniversity warned that no one can say how much one work taught a model, "there isn't (and may never be) a way to accurately measure this", and that "any compensation isn't the same as fair compensation."

        **Glaze and Nightshade.** Some makers protect their work themselves. Glaze, from the University of Chicago (2023), lets artists "apply barely perceptible perturbations to images": small changes that people hardly see, which make a model that trains on the images learn a different style. In user studies with more than 1,000 artists, "92% of surveyed artists find the perturbations small enough not to disrupt the value of their art". Nightshade (2023) goes further: images that look ordinary but teach a model the wrong thing about a word, so that fewer than 100 of them can spoil a prompt of Stable Diffusion SDXL, as a last defense against scrapers that ignore requests not to collect. Both are free, and Glaze was downloaded more than 2.3 million times in a year. They are not a lock: in 2024, a study by Robert Hönig and others showed that simple methods, such as image upscaling, can undo such protections, and concluded that "tools based on adversarial perturbations cannot reliably protect artists from the misuse of generative AI". The Glaze team agreed that the attack "did have significant impact in removing Glaze V1 protection", and brought out a stronger version.

        **Hollywood, 2023.** In 2023, the writers of the Writers Guild of America (WGA) struck for 148 days, from 2 May to 27 September, and the actors of SAG-AFTRA for 118 days, from 14 July to 9 November, partly over AI. The writers' contract, which ran to 1 May 2026, set four rules. "AI can’t write or rewrite literary material". "AI-generated material will not be considered source material under the MBA", so a writer handed a script made by AI is "treated as the first writer of the screenplay", with the credit and the pay of a first writer. A writer may choose to use AI with the company's consent, "but the company can’t require the writer to use AI software". And "The Company must disclose to the writer if any materials given to the writer have been generated by AI". On training, the guild only kept the right to say that training AI on the writers' work is forbidden. The actors' contract, approved on 5 December 2023 by 78.33% of the votes, set "detailed informed consent and compensation guardrails for the use of AI". A digital replica, a copy of a performer made by computer, needs the performer's consent, and for a replica made during the job, the pay is "not less than the amount that the performers would otherwise have been paid". Changes in post-production, such as cosmetics, noise reduction or timing, need no consent, and a studio that makes a synthetic performer, made entirely by computer, has to tell the union. Nothing in the contract forbids training AI on the performances. In 2026, both unions approved new contracts that run until 2030, with 90.38% and 91.42% of the votes; the actors' contract builds on the AI rules of 2023, and restricts synthetic performers further.

        **What it means.** Rules like these can be written down exactly. Each says when something is allowed, as conditions joined by and, or and not, sometimes with an exception, and a case either keeps the rule or breaks it. Writing a rule as code shows where the words leave room: is paying exactly what is owed enough, and does telling help when the studio demands AI? Compensation is a choice too: a fund can share by the number of works, by the value of each deal, or equally, and no one can measure exactly what one work taught a model.

        **From research to code.** `writer_ok(case)` says, for a case at a studio as a dict, whether it keeps the two rules of the writers' contract on using AI: the studio does not require AI, and material made by AI is told. `replica_ok(use)` says, for a use of a digital replica as a dict, whether it keeps the rule of the actors' contract: post-production only, or consent and a pay of at least what the work would have earned in person. `shares(counts, pool)` shares the money `pool` among makers, in proportion to the number of their works in `counts`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the two strikes of 2023 over the months: the writers' 148 days and the actors' 118, of which 75 days together. Under them, a timeline of makers and models, from the 93,000 prompts with the name of Greg Rutkowski in 2022 to the new contracts of 2026.

        **The data in code.** `C.STUDIO` holds five made-up cases at a studio, each a dict with the keys `"required"`, `"ai_made"` and `"told"`, such as `{"required": False, "ai_made": True, "told": False}` for a draft made by AI that the writer is not told about. `C.USES` holds five made-up uses of a replica, each with the keys `"post"`, `"consent"`, `"paid"` and `"owed"`, the last two in US dollars. `C.FUND` is `{"A": 2000, "B": 1000, "C": 600, "D": 300, "E": 100}`: five made-up makers, each with the number of works a model learned from, and `C.POOL` is `10000`, the money to share. `C.writer_ok`, `C.replica_ok` and `C.shares` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **consent, credit and compensation** | kun-SENT, KRED-it and kom-pen-SAY-shun | what makers ask of those who train models on their work: ask first, name the maker, and pay | `C.shares(C.FUND, C.POOL)` |
        | **style imitation** | STYLE im-ih-TAY-shun | making new work in the recognizable style of a specific maker with AI, by naming the maker in a prompt or by training a model further on the maker's work; papers call it style mimicry | `"Greg Rutkowski" in prompt` |
        """),
        L.watch_out("The rules are of a moment: this lesson gives the contracts of 2023 as the sources described them on 4 December 2026, the new contracts run from 2026 to 2030, and none of it is legal advice."),
        L.watch_out("A contract binds only those who signed it: the AI rules of the WGA and SAG-AFTRA cover work for the studios in their agreements, not every writer, actor or artist in the world."),
        L.watch_out("Tools like Glaze change what a model learns from an image; they do not take the image off the web, and simple methods can undo them."),
        L.watch_out("Sharing a fund by the number of works is one choice of many: no one can measure exactly how much one work taught a model."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To write a rule from a contract as code, and to check a use of a maker's work:

        1. Read whom the rule protects, and what it asks, in the words of the contract.
        2. Turn each condition into a question with yes or no for an answer, a key of a dict.
        3. Put an exception first, such as post-production, and join the other conditions with `and`, `or` and `not`.
        4. Check the rule on cases, the edge too, such as a pay of exactly what is owed.
        5. Ask the three questions of every use of a maker's work: did the maker agree, is the maker named, and is the maker paid?
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Does a draft made by AI that the writer is not told about keep the writers' rules, may a replica be paid half, and how does the course's fund share 10,000? The cell shows what `C.writer_ok` says of the second case of the studio, `C.STUDIO[1]` (counting from 0), what `C.replica_ok` says of the third use of a replica, `C.USES[2]`, and the shares of `C.FUND`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.writer_ok(C.STUDIO[1]))
    print(C.replica_ok(C.USES[2]))
    print(C.shares(C.FUND, C.POOL))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `False`: the studio gave the writer a draft made by AI and kept quiet, and that breaks the rule on telling. `False`: the performer agreed, but half of what the work would have earned is less than the contract allows. `{'A': 5000.0, 'B': 2500.0, 'C': 1500.0, 'D': 750.0, 'E': 250.0}`: 10,000 shared by 4,000 works is 2.50 for each work, so maker A, with 2,000 works, gets 5,000, and maker E, with 100, gets 250. In Exercise 1, you write `writer_ok`; in Exercise 2, `replica_ok`; and in Exercise 3, `shares`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_writer():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The writers' rules

        `writer_ok(case)` says whether a case at a studio keeps the rules of the writers' contract of 2023 on using AI. `case` is a dict such as the cases in `C.STUDIO`. `required = case["required"]` is `True` when the studio requires the writer to use AI, `ai_made = case["ai_made"]` is `True` when material given to the writer was made by AI, and `told = case["told"]` is `True` when the studio told the writer so. The rules: the studio may not require AI, and material made by AI has to be told; when no material was made by AI, there is nothing to tell. `not` turns `True` into `False`, `and` needs both sides, and `or` needs one of them. `return ...` gives the answer back, `True` or `False`. Replace the `...` with the rule.

        The check calls `writer_ok({"required": False, "ai_made": True, "told": False})`, which should give `False`. Then `writer_ok({"required": False, "ai_made": True, "told": True})`, which should give `True`. Then more cases, with no AI at all, a studio that requires AI and tells, and a dict with an extra key, such as `writer_ok({"required": False, "ai_made": False, "told": False})`, among them.
        """),
        L.task("Make `writer_ok` keep both rules of the writers' contract."),
    ])
    return


@app.cell(hide_code=True)
def exercise_writer():
    box_writer = L.code_box("writer_ok", lines=6)
    box_writer
    return (box_writer,)


@app.cell(hide_code=True)
def check_writer(box_writer):
    result_writer = L.check("writer_ok", box_writer.value)
    result_writer
    return (result_writer,)


@app.cell(hide_code=True)
def hints_writer():
    L.hints(
        "writer_ok",
        [
            "`required`, `ai_made` and `told` are each `True` or `False`. The studio may not require AI: what does `not required` give? And material made by AI has to be told: which of `told` and `not ai_made` must hold, at least one or both?",
            "Check by hand: in the first case of the check, AI is not required, but material made by AI was not told, so the case breaks the rule on telling and should give `False`. A hidden case is `writer_ok({\"required\": False, \"ai_made\": False, \"told\": False})`: no AI anywhere, so there is nothing to tell, and it should give `True`.",
            "`    return not required and (___ or not ai_made)`",
        ],
        why="`not required and (told or not ai_made)` keeps both rules: the studio does not require AI, and either the writer was told, or no material was made by AI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_replica():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A digital replica

        `replica_ok(use)` says whether a use of a digital replica keeps the rule of the actors' contract of 2023. `use` is a dict such as the uses in `C.USES`, with the keys `"post"` (`True` for a change in post-production only), `"consent"` (`True` when the performer agreed), `"paid"` (what the performer is paid for the use) and `"owed"` (what the performer would have been paid to do the work in person). `if use["post"]:` comes first: a change in post-production needs no consent, so `return True` gives `True` back at once. For every other use, the performer has to agree, and the pay may not be less than what is owed. `>=` means at least: `5 >= 5` is `True`. Replace the `...` with the rule for every other use.

        The check calls `replica_ok({"post": False, "consent": True, "paid": 1200, "owed": 1200})`, which should give `True`. Then `replica_ok({"post": False, "consent": True, "paid": 600, "owed": 1200})`, which should give `False`. Then more cases, with post-production, a performer who never agreed, and a pay just under what is owed, such as `replica_ok({"post": False, "consent": False, "paid": 1500, "owed": 1200})`, among them.
        """),
        L.task("Make `replica_ok` ask for both the consent and the pay."),
    ])
    return


@app.cell(hide_code=True)
def exercise_replica():
    box_replica = L.code_box("replica_ok", lines=5)
    box_replica
    return (box_replica,)


@app.cell(hide_code=True)
def check_replica(box_replica):
    result_replica = L.check("replica_ok", box_replica.value)
    result_replica
    return (result_replica,)


@app.cell(hide_code=True)
def hints_replica():
    L.hints(
        "replica_ok",
        [
            "`use[\"consent\"]` is `True` when the performer agreed, and `use[\"paid\"]` and `use[\"owed\"]` are amounts. The contract asks for both: the consent, and a pay of not less than what is owed. Which comparison says that `use[\"paid\"]` is at least `use[\"owed\"]`?",
            "Check by hand: in the first case of the check, the performer agreed and is paid 1,200 of 1,200, exactly what is owed, which is not less, so it should give `True`. A hidden case is `replica_ok({\"post\": False, \"consent\": False, \"paid\": 1500, \"owed\": 1200})`: paid more than owed, but never agreed, so it should give `False`.",
            "`    return use[\"consent\"] and use[\"paid\"] ___ use[\"owed\"]`",
        ],
        why="`use[\"consent\"] and use[\"paid\"] >= use[\"owed\"]` asks for both parts of the rule: the performer agreed, and the pay is at least what the work would have earned in person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A fund for makers

        `shares(counts, pool)` shares the money `pool` among makers, by the number of their works a model learned from. `counts` is a dict such as `C.FUND`, with a number of works for each maker. `total = sum(counts.values())` adds up all works, as `counts.values()` gives the numbers of the dict. `out = {}` starts an empty dict, `for name in counts:` goes through the makers, `out[name] = ...` puts the share of `name` in it, and `return out` gives all shares back. A maker with a quarter of the works gets a quarter of the pool. Replace the `...` with the share of `name`.

        The check calls `shares({"A": 3, "B": 1}, 100)`, which should give `{"A": 75, "B": 25}`. Then `shares({"A": 1, "B": 1, "C": 2}, 40)`, which should give `{"A": 10, "B": 10, "C": 20}`. Then more cases, with no makers, a pool of 0 and shares with a part after the point, such as `shares({"A": 1, "B": 2}, 10)`, among them.
        """),
        L.task("Make `shares` give each maker the part of the pool that matches the part of the works."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=7)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`out[name]` is the share of the maker `name`, `counts[name]` the works of that maker, `total` all works, and `pool` the money. Which part of all works belongs to `name`, and what do you multiply that part by?",
            "Check by hand: in `shares({\"A\": 3, \"B\": 1}, 100)`, there are 4 works, so A has 3 of 4 and gets three quarters of 100, which is 75. A hidden case is `shares({\"A\": 1, \"B\": 2}, 10)`: A has a third of the works, so it should give `{\"A\": 3.3333, \"B\": 6.6667}`.",
            "`        out[name] = pool * counts[name] / ___`",
        ],
        why="`pool * counts[name] / total` gives each maker the part of the pool that matches the part of the works: the works of `name`, divided by all works, times the money.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. The three Cs

    An image company trains a model on the online portfolio of an illustrator, without asking. Its users type the name of the illustrator in prompts to get the style. Later, the company lists the illustrator among the artists in its data, and pays nothing.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which of consent, credit and compensation did the illustrator get?",
        options={
            "all": "All three",
            "right": "Credit only, with no consent and no compensation",
            "none": "None: a list of names is not credit",
            "two": "Consent and credit: the portfolio was online for anyone to see, and the name is listed beside the data",
        },
        correct="right",
        why={
            "right": "Right: the name is listed, but no one asked, and no one paid. Which tool could the illustrator have used before the training, and how sure would it be?",
            "all": "The illustrator was named, but was the illustrator asked before the training, or paid after it?",
            "none": "A list of names gives no consent and no pay, but it does say whose work it was. Is naming the makers not a kind of credit?",
            "two": "A portfolio online is there to be seen, not to be trained on, and no one asked. Which of the three needs a question before the training?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI as a creative tool, and new art forms](/course/open/soc-creative-tool?lang=en), you saw what artists make with AI. In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), you worked out what the law protects in such a work. Here, you saw what the makers whose works a model learned from ask for: consent, credit and compensation, against style imitation, with tools such as Glaze and Nightshade that disturb training and can be undone. Your `writer_ok` wrote the rules that writers won in 2023 after 148 days on strike: of the five cases at the studio, two keep them. Your `replica_ok` wrote the rule that actors won after 118 days: of the five uses of a replica, three keep it. And your `shares` shared a fund of 10,000 at 2.50 a work, one way of many to pay makers. Next on the route of this domain comes *Does AI make culture the same?*: what happens to culture when many people make texts and images with the same few models.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_replica, result_shares, result_writer):
    L.wrap_up(result_writer, result_replica, result_shares, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
