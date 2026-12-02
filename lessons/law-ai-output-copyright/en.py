# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-output-copyright. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-output-copyright", "en")
    C = L.checks   # authored, protected and to_disclaim, the four works, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_opt_out():
    quick_opt_out = L.choice(
        "quick-opt-out",
        question="A company with lawful access wants to mine a Dutch news site to train a model that it sells. The robots.txt of the site shuts out the crawler of the company by name. Under the EU's exceptions for text and data mining, may the company mine the site?",
        options={
            "anyone": "Yes: lawful access is enough for anyone",
            "reversed": "Yes: an opt-out only binds research organizations",
            "right": "No: article 4 lets the rightholder opt out, and the opt-out binds companies",
            "lock": "No, because robots.txt is a technical lock that no crawler can get past, so the question of the law does not come up",
        },
        correct="right",
        why={
            "right": "Right: under article 4, anyone with lawful access may mine, unless the rightholder opted out in a machine-readable way, and a robots.txt that names the crawler does that. Once a model is trained, who owns what it makes?",
            "anyone": "Lawful access is a condition of both exceptions, and article 4 adds one more. Which one? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
            "reversed": "It is the other way around: under article 3, research organizations may mine whatever the opt-out says, and article 4 covers everyone else. What does an opt-out do under article 4? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
            "lock": "A robots.txt asks; it does not lock, and a crawler that ignores it can still fetch the pages. What does the law say about the opt-out? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
        },
    )
    quick_opt_out
    return (quick_opt_out,)


@app.cell(hide_code=True)
def quick_check_parser():
    quick_parser = L.choice(
        "quick-parser",
        question="What does this program show?\n\n```python\nimport urllib.robotparser\n\nparser = urllib.robotparser.RobotFileParser()\nparser.parse([\"User-agent: GPTBot\", \"Disallow: /\"])\nprint(parser.can_fetch(\"ClaudeBot\", \"/news/today\"))\n```",
        options={
            "false": "False",
            "right": "True: no group names ClaudeBot, and the file has no group `*`",
            "gptbot": "False: `Disallow: /` closes the site to every crawler",
            "error": "An error: the robots.txt has no group `*`, and the parser needs one to answer for a crawler that no group names",
        },
        correct="right",
        why={
            "right": "Right: the only group names GPTBot, so ClaudeBot falls under no group at all, and the parser allows the page. An opt-out names crawlers one by one. In this lesson: who owns what a model makes?",
            "false": "`Disallow: /` sits in the group of GPTBot. Which group does ClaudeBot follow? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
            "gptbot": "A group counts only for the crawlers that it names, here GPTBot. Which group does ClaudeBot follow? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
            "error": "Without a group `*`, a crawler that no group names may fetch every page, and the parser says so. What does it show? See [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en).",
        },
    )
    quick_parser
    return (quick_parser,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en), you looked at what may go into a model. This lesson looks at what comes out. Whoever owns the copyright in a text or an image decides who may copy, sell or change it; when nobody owns it, anyone may. Since 2023, courts and the US Copyright Office have said that what an AI makes on its own has no author, while what a person adds can be protected. In this lesson, you split works into steps, decide which steps are human authorship, and work out which parts of a work can be protected, and which parts a claim to copyright has to leave out.

    **An everyday example.** Whoever describes a portrait to a painter, in as much detail as they like, does not become the painter: the painter makes the choices on the canvas. But whoever picks ten of the painter's sketches and arranges them into a book makes choices of their own.
    """)
    return


@app.cell(hide_code=True)
def predict_allen():
    guess_allen = L.guess(
        "allen",
        question="In 2022, Jason Allen's image *Théâtre D'opéra Spatial*, made with the image generator Midjourney, won an award at the Colorado State Fair. Allen says that the image took 624 prompts. When Allen applied to register it, what did the US Copyright Office do? Answer before you read on.",
        options={
            "all": "It registered the whole image",
            "right": "It refused, but would register what Allen added if the Midjourney output was left out",
            "midjourney": "It registered the image with Midjourney as a co-author",
            "prize": "It refused, since an image that has already won a prize at a fair cannot be registered with the Office anymore",
        },
        reveal="**It refused, but would register what Allen added.** The Office refused on 13 December 2022, and declined to reconsider on 6 June 2023 and 5 September 2023: what Midjourney generated is not human authorship, however many prompts went into it. The Office would register the work if Allen disclaimed the Midjourney output, which leaves only what Allen added to it. Allen sued on 26 September 2024, in a federal court in Colorado; as of 5 November 2026, no ruling had been reported.",
    )
    guess_allen
    return (guess_allen,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Human authorship.** Copyright protects works, such as texts, images and music, for their authors. In the US, a court of appeals, the D.C. Circuit, ruled on 18 March 2025 in Thaler v. Perlmutter that "the Copyright Act of 1976 requires all eligible work to be authored in the first instance by a human being." Stephen Thaler had applied in 2018 to register an image, *A Recent Entrance to Paradise*, with Thaler's machine, the Creativity Machine, as its author. The Copyright Office refused in 2022, a district court agreed in 2023, and on 2 March 2026 the Supreme Court declined to hear the case. The court read the act as a whole: protection lasts for the life of the author and 70 years after the author's death, and that only makes sense for an author who lives and dies. The ruling is narrow, since the requirement "does not prohibit copyrighting work that was made by or with the assistance of artificial intelligence." Whether Thaler, who built and ran the machine, could have been the author, the court did not decide: Thaler raised that argument too late. The picture shows the ruling, the report of the Copyright Office, three registrations, and three places outside the US.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Prompts and choices.** On 29 January 2025, the Copyright Office published Part 2 of its report on copyright and artificial intelligence, about what can be protected, after it "reviewed more than 10,000 responsive comments". Its view: what an AI generates can be protected "only where a human author has determined sufficient expressive elements". That does not happen through "the mere provision of prompts". Protection does remain for a work by a person that can still be seen in the output, for a creative arrangement of outputs, and for creative changes to an output. Using AI as a tool does not stand in the way. The Office saw no case for a new law that would protect what an AI makes on its own.
        """),
        mo.md(r"""
        **Three registrations.** The artist Kashtanova wrote the text of *Zarya of the Dawn*, a comic of eighteen pages, and made its images with Midjourney. In a letter of 21 February 2023, the Office kept the registration for the text and for "the selection, coordination, and arrangement" of text and images, and left out the images, since "prompts function closer to suggestions than orders". Small edits in Photoshop, to a mouth and lips, were too minor to count. *Théâtre D'opéra Spatial*, the image of the question above, was refused as a whole. Kent Keirsey, CEO of the company Invoke, made *A Single Piece of American Cheese* by inpainting: Keirsey marked regions of an image and had the AI redraw them. After a refusal in September 2024, the Office registered it on 30 January 2025, for the selection, coordination and arrangement of the material that the AI generated, without the AI-generated parts on their own.
        """),
        mo.md(r"""
        **Other countries.** Copyright law is national, and courts elsewhere decide in their own ways. In Li v. Liu, on 27 November 2023, the Beijing Internet Court in China held that a person who "selected over 150 prompts, arranged their order and set specific parameters" in Stable Diffusion was the author of the image, not the AI or the company that made it, and stressed that the use of AI should be disclosed. A court in Prague, as Bird & Bird reported in 2024, held that an author can only be "a natural person who created a work", and saw the prompt as only a theme or an idea. The UK protects computer-generated works without a human author, under section 9(3) of its copyright act of 1988; in a report of 18 March 2026, the government proposed to remove that protection, subject to further evidence.
        """),
        mo.md(r"""
        **Steps in Python.** `C.COMIC`, `C.PAINTING`, `C.CHEESE` and `C.PARADISE` are four works made up by the course, modeled on *Zarya of the Dawn*, *Théâtre D'opéra Spatial*, *A Single Piece of American Cheese* and *A Recent Entrance to Paradise*, with simplified steps. Each work is a list of steps, and each step a dictionary with three keys: `"part"` names the part of the work, such as `"text"` or `"images"`, `"by"` is `"human"` or `"ai"`, and `"act"` is what was done: `"write"`, `"prompt"`, `"generate"`, `"select"`, `"arrange"` or `"edit"`. As the course simplifies the view of the Copyright Office, a step is human authorship when a person did it and it is not a prompt. A part can be protected when at least one of its steps is. An application leaves out the parts without such a step, which is called disclaiming them.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **human authorship** | HYOO-mun AW-thur-ship | the requirement that a work comes from a person: copyright protects what a person contributed, not what an AI made on its own | `authored(step)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026. The report of the Copyright Office is guidance, not law, the case of Allen has no ruling yet, and other countries decide in their own ways."),
        L.watch_out("The course's rule is simpler than the law. A real decision weighs how much a person controlled the result, and small changes do not count, as with the mouth and lips in *Zarya of the Dawn*. Where a person changes what an AI made, only the change is protected, not the material that the AI made."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out which parts of a work made with AI can be protected in the US, as the course simplifies it:

    1. Split the work into parts, such as text, images and layout.
    2. For each part, list the steps: who did each step, a person or an AI, and what was done.
    3. A step is human authorship when a person wrote, selected, arranged or edited something; a prompt alone is not enough.
    4. A part with at least one such step can be protected, and the claim covers only what the person added.
    5. Leave the other parts out of an application, and say that an AI made them.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.COMIC` is the comic modeled on *Zarya of the Dawn*. The cell shows the number of steps and the first step, the part of each step, the acts of the steps that a person did, and the number of steps of `C.PAINTING` with the act of its last step. Run the cell.
    """)
    return


@app.cell
def example_steps():
    print(len(C.COMIC), C.COMIC[0])
    print([step["part"] for step in C.COMIC])
    print([step["act"] for step in C.COMIC if step["by"] == "human"])
    print(len(C.PAINTING), C.PAINTING[-1]["act"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.COMIC` has `4` steps, and the first, `{'part': 'text', 'by': 'human', 'act': 'write'}`, is a person who writes the text. The part `'images'` comes twice: a person gave a prompt, and the AI generated the images. A person did `'write'`, `'prompt'` and `'arrange'`; in the view of the Copyright Office, writing and arranging count, and the prompt does not. `C.PAINTING` has `6` steps and ends with `edit`, a touch-up by hand. In Exercise 1, `authored` says whether a step is human authorship; in Exercise 2, `protected` gives the parts of a work that can be protected; in Exercise 3, `to_disclaim` gives the parts that a claim has to leave out.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_authored():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Is this step authorship?

        `authored(step)` says whether the step `step` is human authorship, as the course simplifies it: `True` when a person did the step and the step is more than a prompt, and `False` otherwise. Replace the `...` with that condition, with `step["by"]` and `step["act"]`.

        The check calls `authored({"part": "text", "by": "human", "act": "write"})`, which should give `True`. Then `authored({"part": "images", "by": "human", "act": "prompt"})`, which should give `False`. Then `authored({"part": "images", "by": "ai", "act": "generate"})`, which should give `False`. Then more cases, with arranging, editing and selecting by a person, and an AI that arranges or writes, among them.
        """),
        L.task("Make `authored` give `True` only when a person did the step and the step is not a prompt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_authored():
    box_authored = L.code_box("authored", lines=3)
    box_authored
    return (box_authored,)


@app.cell(hide_code=True)
def check_authored(box_authored):
    result_authored = L.check("authored", box_authored.value)
    result_authored
    return (result_authored,)


@app.cell(hide_code=True)
def hints_authored():
    L.hints(
        "authored",
        [
            "`step[\"by\"]` holds who did the step, and `step[\"act\"]` what was done. Compare the first with `==` and the second with `!=`, and join both comparisons with `and`: which two values do you compare them with?",
            "Check by hand with `authored({\"part\": \"images\", \"by\": \"human\", \"act\": \"prompt\"})`: a person did the step, but the step is a prompt. So the check expects `False`.",
            "`    return step[\"by\"] == ___ and step[\"act\"] ___ ___`",
        ],
        why="`step[\"by\"] == \"human\" and step[\"act\"] != \"prompt\"` is `True` only for a step that a person did and that is more than a prompt. In the cases that the check shows first, a person writes, a person prompts, and an AI generates, so counting only writing only shows up as wrong in the other cases, such as `authored({\"part\": \"layout\", \"by\": \"human\", \"act\": \"arrange\"})`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_protected():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which parts can be protected?

        `protected(steps)` gives the parts of a work that can be protected: the part of each authored step, each part once, in the order of the steps. `authored` is given: it is the course's solution of Exercise 1. The function starts with an empty list `parts`, goes through each `step` of `steps`, and runs `parts.append(step["part"])` when the condition of the `if` holds. Replace the `...` with that condition: the step is authored, and its part is not in `parts` yet.

        The check calls `protected(C.COMIC)`, which should give `["text", "layout"]`. Then `protected(C.PARADISE)`, which should give `[]`. Then more cases, with `C.PAINTING`, `C.CHEESE`, a poem that a person wrote and edited, and an empty list, among them.
        """),
        L.task("Make `protected` give the parts of the authored steps, each once, in order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_protected():
    box_protected = L.code_box("protected", lines=7)
    box_protected
    return (box_protected,)


@app.cell(hide_code=True)
def check_protected(box_protected):
    result_protected = L.check("protected", box_protected.value)
    result_protected
    return (result_protected,)


@app.cell(hide_code=True)
def hints_protected():
    L.hints(
        "protected",
        [
            "Two things must hold for a step: `authored(step)` is `True`, and the part of the step is not in the list `parts` yet. Which word joins two conditions, and how do you ask whether `step[\"part\"]` is missing from `parts`?",
            "Check by hand with `C.COMIC`: a person wrote the text and arranged the layout, and the images came from a prompt and the AI. So the check expects `[\"text\", \"layout\"]`.",
            "`        if ___(step) and step[\"part\"] ___ ___:`",
        ],
        why="`authored(step) and step[\"part\"] not in parts` adds the part of each authored step, the first time it comes up. In the cases that the check shows first, no part has two authored steps, so leaving out `step[\"part\"] not in parts` only shows up as wrong in the other cases, such as `protected(C.PAINTING)`, with two touch-ups.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_disclaim():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which parts have to stay out?

        `to_disclaim(steps)` gives the parts of a work that an application for copyright has to leave out, in the order of the steps. `protected` is given, the course's solution of Exercise 2, and `authored` is given as well. The function first collects the parts of the work, each once, in the list `made`: it goes through each `step` of `steps` and runs `made.append(step["part"])` when the part is not in `made` yet. Replace the `...` with a list comprehension that keeps each part of `made` that `protected(steps)` does not hold.

        The check calls `to_disclaim(C.COMIC)`, which should give `["images"]`. Then `to_disclaim(C.PARADISE)`, which should give `["image"]`. Then more cases, with `C.PAINTING`, `C.CHEESE`, an image that the AI made twice, and an empty list, among them.
        """),
        L.task("Make `to_disclaim` give the parts of `made` that `protected(steps)` does not hold, in order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_disclaim():
    box_to_disclaim = L.code_box("to_disclaim", lines=7)
    box_to_disclaim
    return (box_to_disclaim,)


@app.cell(hide_code=True)
def check_to_disclaim(box_to_disclaim):
    result_to_disclaim = L.check("to_disclaim", box_to_disclaim.value)
    result_to_disclaim
    return (result_to_disclaim,)


@app.cell(hide_code=True)
def hints_to_disclaim():
    L.hints(
        "to_disclaim",
        [
            "A comprehension can go through each `part` of `made` and keep it with an `if`. `protected(steps)` gives the protected parts of the work: how do you keep only the parts that are not in that list?",
            "Check by hand with `C.COMIC`: its parts are `\"text\"`, `\"images\"` and `\"layout\"`, and `protected(C.COMIC)` gives `[\"text\", \"layout\"]`. So the check expects `[\"images\"]`.",
            "`    return [part for part in ___ if part ___ protected(___)]`",
        ],
        why="`[part for part in made if part not in protected(steps)]` keeps each part of the work, once and in order, that holds no authored step. In the cases that the check shows first, the AI made each part once, so a list of the parts of the steps that the AI did only shows up as wrong in the other cases, such as `to_disclaim(C.PAINTING)`, with two images that the AI generated.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A picture book with AI images

    A writer makes a picture book with an image generator.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A writer in the US writes the story of a picture book, generates its twenty pictures with an image generator from prompts, and arranges the text and the pictures on the pages. In the view of the US Copyright Office, what can the writer register?",
        options={
            "right": "The story, and the selection and arrangement of text and pictures, but not the pictures themselves",
            "all": "The whole book, pictures included",
            "nothing": "Nothing: a book with AI pictures has no author",
            "prompts": "The pictures as well, because the prompts were long and detailed, and the writer chose the style of every picture with great care",
        },
        correct="right",
        why={
            "right": "Right: as with *Zarya of the Dawn*, the text and the selection, coordination and arrangement are human authorship, and the pictures are not, however detailed the prompts. Which parts would the writer disclaim?",
            "all": "The pictures came from prompts and an AI. Can a prompt make the writer the author of a picture?",
            "nothing": "Using AI as a tool does not bar protection for what a person adds. What did the writer add?",
            "prompts": "In the view of the Office, prompts alone are not enough, however long they are: they work more like suggestions than orders. What did the writer make without the AI?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Text and data mining: the EU exceptions and opting out](/course/open/law-tdm-exceptions?lang=en), you looked at what may go into a model in the EU; here, you looked at who owns what comes out, mostly under US law. By your `authored`, six steps of the four works are human authorship, and no prompt is. By your `protected`, the text and the layout of `C.COMIC`, the touch-ups of `C.PAINTING` and the arrangement of `C.CHEESE` can be protected, and nothing of `C.PARADISE`, which an AI made on its own, as in Thaler v. Perlmutter. By your `to_disclaim`, the images that came from prompts have to stay out of a claim. China, the Czech Republic and the UK decide in their own ways, and in March 2026 the UK government proposed to end its protection for computer-generated works. In *Your voice and your face: rights against clones and deepfakes*, you see what protects a voice or a face, which copyright does not.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_authored, result_protected, result_to_disclaim):
    L.wrap_up(result_authored, result_protected, result_to_disclaim, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
