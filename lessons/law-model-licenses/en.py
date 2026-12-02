# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-model-licenses. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-model-licenses", "en")
    C = L.checks   # allowed, open_source and open_washing, the five licenses, the five uses and the seven releases, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en) and [Dictionaries](/course/open/py-dicts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_zarya():
    quick_zarya = L.choice(
        "quick-zarya",
        question="In 2023, the US Copyright Office looked again at its registration of *Zarya of the Dawn*, a comic with a text by the artist Kashtanova and images made with Midjourney. What did the registration keep?",
        options={
            "images": "The images, since the prompts were detailed",
            "nothing": "Nothing: the comic was made with AI",
            "right": "The text, and the selection and arrangement of text and images",
            "all": "The whole comic, text and images alike, since Kashtanova edited a mouth and lips in Photoshop afterward",
        },
        correct="right",
        why={
            "right": "Right: the text and the selection, coordination and arrangement are human authorship, and the images are not. A model or a dataset can be protected as well: who then decides what others may do with it?",
            "images": "In the view of the Office, prompts work more like suggestions than orders, however detailed they are. What was left, then? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "nothing": "Using AI as a tool does not stand in the way of a registration; what matters is what a person contributed. What did Kashtanova contribute? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "all": "The Office found the edits to the mouth and lips too minor to count. What did it keep? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
        },
    )
    quick_zarya
    return (quick_zarya,)


@app.cell(hide_code=True)
def quick_check_in():
    quick_in = L.choice(
        "quick-in",
        question="What does this program show?\n\n```python\nterms = {\"commercial\": True, \"banned\": [\"medical advice\"]}\nprint(\"banned\" in terms, \"chat\" in terms[\"banned\"])\n```",
        options={
            "true": "True True",
            "right": "True False",
            "error": "An error: `in` does not work on a dictionary, only on a list or a string",
            "values": "False False: `in` looks at the values of a dictionary",
        },
        correct="right",
        why={
            "right": "Right: `in` on a dictionary asks whether a key is there, and `\"banned\"` is a key; `in` on a list asks whether a value is in it, and `\"chat\"` is not. In this lesson, each license is such a dictionary: how do you ask whether it bans a purpose?",
            "true": "`terms[\"banned\"]` is the list `[\"medical advice\"]`. Is `\"chat\"` in that list? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "error": "`in` works on a dictionary too, and looks at its keys. Is `\"banned\"` a key of `terms`? See [Dictionaries](/course/open/py-dicts?lang=en).",
            "values": "`in` on a dictionary looks at the keys, not at the values. Is `\"banned\"` a key of `terms`? See [Dictionaries](/course/open/py-dicts?lang=en).",
        },
    )
    quick_in
    return (quick_in,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), you saw who owns what an AI makes. A model and its training data have owners as well, and they decide on what terms others may use them. Many models can be downloaded for free, and their makers call them open. What you may do with them is in their license: some allow almost anything, some limit very large companies, and some ban uses such as medical advice. In this lesson, you check whether a license allows a use, whether a release meets the Open Source AI Definition, and which releases call themselves open source without meeting it.

    **An everyday example.** With a rental car, you get the keys and may drive, but the contract can say that you may not take the car abroad or use it as a taxi. A model license works the same way: you get the weights, with rules on what you may do with them.
    """)
    return


@app.cell(hide_code=True)
def predict_llama():
    guess_llama = L.guess(
        "llama",
        question="In July 2024, Meta released Llama 3.1. Anyone may download its weights, use them, change them and build products on them, for money too. Only a company above a certain size has to ask Meta first. Above how many monthly active users? Answer before you read on.",
        options={
            "one": "1 million users",
            "hundred": "100 million users",
            "right": "700 million users",
            "none": "None: anyone may use Llama 3.1, however large the company",
        },
        reveal="**700 million users.** The Llama 3.1 Community License, with the release date 23 July 2024, says that a licensee whose products or services had more than 700 million monthly active users in the month before that date \"must request a license from Meta\", which Meta may grant or refuse. Everyone else may use, change and share the weights, as long as they show \"Built with Llama\", begin the name of a model made with it with \"Llama\", and follow Meta's Acceptable Use Policy, which is part of the license.",
    )
    guess_llama
    return (guess_llama,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What a license says.** Whoever publishes a model or a dataset sets the terms on which others may use it, in a license: what you may do, and what you have to do in return. Permissive licenses, such as MIT and Apache-2.0, allow almost anything, for money too, as long as you keep the license text and the copyright notice. OpenAI released gpt-oss-120b and gpt-oss-20b on 5 August 2025 as open-weight models under Apache-2.0, and Qwen3-0.6B-Base, the model that this course runs on your computer, is Apache-2.0 as well, by Alibaba Cloud. Open weights only means that anyone can download the weights; it says nothing about the terms, the code or the data. Data has licenses of its own: `data/README.md` lists one for each file of this course. The stories of TinyStories that the course hosts are CDLA-Sharing-1.0, a license made for data, so whoever shares the file on shares it on the same terms; the course's own small GPT models are CC BY 4.0, and they were trained on Cosmopedia, which is Apache-2.0. The picture shows four kinds of terms, as of 2 December 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Llama: open weights with conditions.** Meta's Llama 3.1, released on 23 July 2024, comes with the Llama 3.1 Community License. Anyone may use, change and share the weights, for money too, but a licensee with more than 700 million monthly active users "must request a license from Meta". Whoever shares a model made with it shows "Built with Llama" and begins its name with "Llama". The license includes Meta's Acceptable Use Policy, which bans, among others, the development of weapons, and military uses. With Llama 3.2, on 25 September 2024, Meta did not grant people and companies in the EU the rights to use its multimodal models, apart from using a product built on them.
        """),
        mo.md(r"""
        **RAIL: a list of banned uses.** RAIL stands for Responsible AI License. The BigScience Open RAIL-M License, dated 18 August 2022, gives a royalty-free license to copy, change and share the model, for money too, and adds a list of 13 uses that are not allowed, in its Attachment A. Among them: "To provide medical advice and medical results interpretation", fully automated decisions that harm a person's legal rights, and deepfakes of people without their consent. Whoever shares the model or a model made from it has to pass the same restrictions on, as an enforceable part of the new terms. In the words of the RAIL initiative, re-use and sharing are allowed "as long as the behavioral-use restrictions always apply (including to derivative works)". The M stands for Model.
        """),
        mo.md(r"""
        **The Open Source AI Definition.** Open source software has had a definition for decades. On 28 October 2024, at All Things Open 2024 in Raleigh, the Open Source Initiative (OSI) announced the Open Source AI Definition 1.0. An open source AI grants four freedoms: to use, study, change and share it, starting with: "Use the system for any purpose and without having to ask for permission." To change a system, you need three parts, each under terms that the OSI approves: data information, enough about the training data "so that a skilled person can build a substantially equivalent system"; the complete code to train and run it; and the parameters, such as the weights. The data itself does not have to be shared: for data that cannot be shared, a description is enough. As the course reads the definition, a license that bans uses or limits large companies does not allow use for any purpose, so a model under Llama 3.1 or OpenRAIL-M is not open source AI, however open its weights are.
        """),
        mo.md(r"""
        **Open-washing.** In 2024, Andreas Liesenfeld and Mark Dingemanse of Radboud University in Nijmegen compared 45 text and text-to-image models on how open they are, in *Rethinking Open Source Generative AI: Open-Washing and the EU AI Act*, presented at FAccT 2024 in Rio de Janeiro. They call it open-washing when a maker calls a model open without sharing what openness asks for: "claiming brownie points for openness while evading actual scrutiny". The AI Act gives the word weight. Since 2 August 2025, Article 53 asks every provider of a general-purpose AI model for, among other things, technical documentation and information for the providers who build on it, but paragraph 2 lifts those two duties for a model released under a free and open-source license whose parameters, the weights included, are public. "This exception shall not apply to general-purpose AI models with systemic risks." Without a clear definition in the law, the researchers warned, "This creates an incentive for open-washing".
        """),
        mo.md(r"""
        **Licenses in Python.** `C.LICENSES` is a dictionary from the name of a license to its terms, as the course simplifies them: `"commercial"` says whether a use may make money, and `"banned"` lists the purposes that the license bans, such as `"medical advice"`. `C.LIMITS` is a dictionary from a license to its limit on monthly active users: `{"Llama-3.1": 700_000_000}`. `C.USES` holds five uses made up by the course, each a dictionary with `"purpose"`, `"commercial"` and `"users"`. `C.FREE` lists the licenses that grant the four freedoms, `["MIT", "Apache-2.0"]`, and `C.PARTS` the parts that the definition asks for, `["weights", "code", "data info"]`. `C.RELEASES` holds seven releases made up by the course, each a dictionary with `"name"`, `"license"`, `"shares"`, the list of parts it shares, and `"says"`, what its maker calls it: `"open source"` or `"open weights"`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **model license** | MOD-ul LY-suns | the terms on which the maker of a model lets others use, change and share it, such as Apache-2.0 or the Llama 3.1 Community License | `C.LICENSES` |
        | **RAIL license** | RAYL LY-suns | a Responsible AI License: free use and sharing, with a list of banned uses that passes on to every model made from it | `"OpenRAIL-M"` |
        | **Open Source AI Definition** | OH-pun SORS AY-eye def-ih-NISH-un | the definition of the OSI, of 2024: the freedoms to use, study, change and share an AI system, with its weights, its code and enough information about its data | `open_source(release)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026: licenses change from version to version, and Llama 3.2, 3.3 and 4 each have terms of their own. Read the license of the exact version you use."),
        L.watch_out("The course's terms are simpler than the licenses. A real license has more conditions, such as keeping notices and naming changes, and whether the AI Act exempts a model depends on more than its license. Laws apply on top of every license: a license that allows a use does not make the use lawful."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out what you may do with a model, as the course simplifies it:

    1. Find the license of the model and of its data: on the model card, in a LICENSE file, or in the README of a dataset.
    2. Check whether your use makes money, and whether the license allows that.
    3. Check for a limit on size, such as the 700 million monthly active users of Llama 3.1.
    4. Check the list of banned uses, in the license or in a use policy that it includes.
    5. Before you call a model open source, check the definition: a license that grants the four freedoms, the weights, the code, and enough information about the data.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell shows the terms of OpenRAIL-M, the limit of Llama 3.1 next to the users of the giant platform, the health app, and pico, the first release of the course. Run the cell.
    """)
    return


@app.cell
def example_licenses():
    print(C.LICENSES["OpenRAIL-M"])
    print(C.LIMITS["Llama-3.1"], C.USES[2]["users"])
    print(C.USES[1])
    print(C.RELEASES[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    OpenRAIL-M, `{'commercial': True, 'banned': ['medical advice', 'automated decisions']}`, allows use for money and bans two purposes. The limit of Llama 3.1 is `700000000`, and the giant platform has `900000000` users, so under Llama 3.1 it has to ask Meta first. The health app, `{'purpose': 'medical advice', 'commercial': True, 'users': 40000}`, makes money and has few users, but its purpose is on the list of OpenRAIL-M. Pico, `{'name': 'pico', 'license': 'Apache-2.0', 'shares': ['weights', 'code', 'data info'], 'says': 'open source'}`, has a free license and shares all three parts. In Exercise 1, `allowed` says whether a license allows a use; in Exercise 2, `open_source` says whether a release meets the definition; in Exercise 3, `open_washing` gives the releases that say open source without meeting it.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_allowed():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. May you use this model for this?

        `allowed(name, use)` says whether the license called `name` allows the use `use`, as the course simplifies it. In the box, `LICENSES` is given and `LIMITS` is given: they are the same as `C.LICENSES` and `C.LIMITS`. The function looks up the terms of the license in `terms`. It returns `False` when the use makes money and the license does not allow that, and when the license has a limit and the use has more users. Replace the `...` with a condition that is `True` when the banned list of `terms` does not hold the purpose of `use`.

        The check calls `allowed("OpenRAIL-M", C.USES[1])`, which should give `False`. Then `allowed("OpenRAIL-M", C.USES[0])`, which should give `True`. Then `allowed("MIT", C.USES[0])`, which should give `True`. Then more cases, with the giant platform under Llama 3.1, a maker of weapons, and CC BY-NC, among them.
        """),
        L.task("Make `allowed` give `False` when the license bans the purpose of `use`, and `True` when it does not."),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed():
    box_allowed = L.code_box("allowed", lines=8)
    box_allowed
    return (box_allowed,)


@app.cell(hide_code=True)
def check_allowed(box_allowed):
    result_allowed = L.check("allowed", box_allowed.value)
    result_allowed
    return (result_allowed,)


@app.cell(hide_code=True)
def hints_allowed():
    L.hints(
        "allowed",
        [
            "`use` keeps its purpose under the key `\"purpose\"`, and `terms` keeps the banned list under the key `\"banned\"`. Which two words ask whether a value is missing from a list?",
            "Check by hand with `allowed(\"OpenRAIL-M\", C.USES[1])`: the health app makes money, OpenRAIL-M allows that and has no limit, and `\"medical advice\"` is on its banned list. So the check expects `False`.",
            "`    return use[___] ___ in terms[___]`",
        ],
        why="`use[\"purpose\"] not in terms[\"banned\"]` is `True` when the license does not ban the purpose of the use. In the cases that the check shows first, medical advice is the only banned use, so banning medical advice everywhere only shows up as wrong in the other cases, such as `allowed(\"OpenRAIL-M\", C.USES[4])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_source():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Is this release open source AI?

        `open_source(release)` says whether the release `release` meets the Open Source AI Definition, as the course simplifies it: a license in `FREE`, and every part of `PARTS` in what the release shares. In the box, `FREE` is given and `PARTS` is given: they are the same as `C.FREE` and `C.PARTS`. The function returns `False` when the license of `release` is not in `FREE`, goes through each `part` of `PARTS`, and returns `True` when no part is missing. Replace the `...` with a condition that is `True` when `part` is missing from the list of parts that `release` shares.

        The check calls `open_source(C.RELEASES[0])`, which should give `True`. Then `open_source(C.RELEASES[1])`, which should give `False`. Then more cases, with kite, nova, echo, and a release that lists its parts in another order, among them.
        """),
        L.task("Make `open_source` give `False` as soon as the release does not share a part of `PARTS`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_source():
    box_open_source = L.code_box("open_source", lines=8)
    box_open_source
    return (box_open_source,)


@app.cell(hide_code=True)
def check_open_source(box_open_source):
    result_open_source = L.check("open_source", box_open_source.value)
    result_open_source
    return (result_open_source,)


@app.cell(hide_code=True)
def hints_open_source():
    L.hints(
        "open_source",
        [
            "`release` keeps the list of parts it shares under the key `\"shares\"`, and the loop gives you each `part`. Which two words ask whether `part` is missing from that list?",
            "Check by hand with `C.RELEASES[1]`, bolt: its license, `\"Llama-3.1\"`, is not in `FREE`, so the function stops before the loop. So the check expects `False`.",
            "`        if part ___ in release[___]:`",
        ],
        why="`part not in release[\"shares\"]` is `True` as soon as a part is missing, and the function then stops with `False`. In the cases that the check shows first, pico and bolt, asking only for the weights gives the same, so it only shows up as wrong in the other cases, such as `open_source(C.RELEASES[3])`, kite.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_washing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who says open source without meeting the definition?

        `open_washing(releases)` gives the names of the releases of the list `releases` whose maker says `"open source"` while the release does not meet the definition, in the order of `releases`. In the box, `open_source` is given, the course's solution of Exercise 2, and `FREE` is given. The function starts with an empty list `found`, goes through each `release` of `releases`, and adds its name to `found` with `found.append`. Replace the `...` with a condition that is `True` when the maker of `release` says `"open source"` and `open_source` gives `False` for it.

        The check calls `open_washing(C.RELEASES[:4])`, which should give `["bolt", "mira"]`. Then `open_washing(C.RELEASES[3:5])`, which should give `["lumen"]`. Then more cases, with all seven releases, nova on its own, an empty list, and a release that shares nothing, among them.
        """),
        L.task("Make `open_washing` give the names of the releases that say `\"open source\"` and do not meet the definition, in order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_washing():
    box_open_washing = L.code_box("open_washing", lines=7)
    box_open_washing
    return (box_open_washing,)


@app.cell(hide_code=True)
def check_open_washing(box_open_washing):
    result_open_washing = L.check("open_washing", box_open_washing.value)
    result_open_washing
    return (result_open_washing,)


@app.cell(hide_code=True)
def hints_open_washing():
    L.hints(
        "open_washing",
        [
            "`release` keeps what its maker says under the key `\"says\"`, and `open_source` gives `True` or `False` for a release. Which word joins two conditions that must both hold, and which word turns `True` into `False`?",
            "Check by hand with `C.RELEASES[3:5]`: kite says `\"open weights\"`, and lumen says `\"open source\"` with a license that is not in `FREE`. So the check expects `[\"lumen\"]`.",
            "`        if release[___] == \"open source\" and ___ open_source(___):`",
        ],
        why="`release[\"says\"] == \"open source\" and not open_source(release)` keeps each release that says open source and does not meet the definition. In the cases that the check shows first, each open-washed release has a license that is not free, so asking only for the license only shows up as wrong in the other cases, such as `open_washing(C.RELEASES)`, with nova and echo.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A model for a hospital

    A hospital wants to answer the questions of its patients with a model.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A hospital wants to run a model on its own servers that answers the medical questions of its patients. The model is shared under OpenRAIL-M, with its weights and its code, and its maker calls it open source. What do you tell the hospital?",
        options={
            "right": "OpenRAIL-M bans medical advice, and the model is not open source AI",
            "weights": "Go ahead: open weights may be used for anything",
            "money": "It is allowed, as long as the hospital does not charge for the answers",
            "exempt": "It is allowed, since the AI Act exempts open source models from its duties, whatever their license says about medical uses",
        },
        correct="right",
        why={
            "right": "Right: Attachment A of OpenRAIL-M lists medical advice among the uses that are not allowed, and without data information the release does not meet the Open Source AI Definition. Which kind of license would allow the use of the hospital?",
            "weights": "Open weights means that anyone can download the weights, not that every use is allowed. What does the license of this model ban?",
            "money": "OpenRAIL-M allows use for money; its restrictions are about the purpose. Which purposes does it list?",
            "exempt": "Article 53(2) of the AI Act lifts two duties of a provider; it does not change what a license allows. What does OpenRAIL-M say about medical advice?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), copyright decided who owns what an AI makes; here, a license decides what others may do with a model and its data. With [Dictionaries](/course/open/py-dicts?lang=en), each license became a dictionary of its terms. By your `allowed`, MIT and Apache-2.0 allow all five uses, Llama 3.1 sends the giant platform to Meta first, OpenRAIL-M bans medical advice and automated decisions, and CC BY-NC only allows the school project. By your `open_source`, only pico meets the definition. By your `open_washing`, five of the seven releases say open source without meeting it, and two of them, nova and echo, have a free license: a free license alone does not make a release open source AI. In *The EU's digital rulebook: DSA, DMA, Data Act and Cyber Resilience Act*, you see which other EU rules apply to AI products and the data behind them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_allowed, result_open_source, result_open_washing):
    L.wrap_up(result_allowed, result_open_source, result_open_washing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
