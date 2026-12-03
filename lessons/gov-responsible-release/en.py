# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-responsible-release. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-responsible-release", "en")
    C = L.checks   # more_open, released and may_open, the gradient, the stages of GPT-2, the made-up scores, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Learning from incidents](/course/open/gov-incidents?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_days():
    quick_days = L.choice(
        "quick-days",
        question="Under Article 73 of the AI Act, how many days at most does a provider have to report a serious incident that disrupts critical infrastructure?",
        options={
            "right": "Two days",
            "ten": "10 days",
            "fifteen": "15 days",
            "year": "365 days, since a report can wait for the yearly review of the system and its documentation",
        },
        correct="right",
        why={
            "right": "Right: 2 days for critical infrastructure and for a widespread infringement, 10 after a death, and 15 for the rest. Those rules start once a system is on the market. What can a developer decide before that moment?",
            "ten": "10 days is the deadline after a death. What is it for critical infrastructure? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
            "fifteen": "15 days is the longest deadline, for the kinds that are not urgent. Is critical infrastructure one of those? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
            "year": "A serious incident cannot wait for a review. How many days does the AI Act give for critical infrastructure? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
        },
    )
    quick_days
    return (quick_days,)


@app.cell(hide_code=True)
def quick_check_rise():
    quick_rise = L.choice(
        "quick-rise",
        question="The AI Incident Database recorded 233 incidents for 2024 and 362 for 2025. What do those two numbers tell you on their own?",
        options={
            "right": "That more incidents were reported, not whether more harm was done",
            "harm": "That AI did 55% more harm in 2025",
            "all": "That 362 AI incidents happened in the whole world in 2025",
            "safer": "That AI became safer, since a database that keeps growing shows that the problems are being found and fixed one by one",
        },
        correct="right",
        why={
            "right": "Right: a count holds what someone noticed and reported, so a rise can mean more harm, more attention, or both. Reports come after release; this lesson looks at the choices before it.",
            "harm": "A count of reports leans on who is watching. Does it measure harm? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
            "all": "The database holds what someone reported, mostly from English-language news. Does every incident reach it? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
            "safer": "More reports do not mean fewer problems. What does a count of reports show, and what not? See [Learning from incidents](/course/open/gov-incidents?lang=en).",
        },
    )
    quick_rise
    return (quick_rise,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Learning from incidents](/course/open/gov-incidents?lang=en), reports showed what went wrong once a system was in use. This lesson is about the moment before: how much of a model to release, and to whom. In February 2019, OpenAI released a small version of its language model GPT-2 and held back the larger ones; in the words of its later report, "we decided not to release all four GPT-2 models simultaneously due to concerns about the larger models being misused." In August 2025, the same company put the weights of two new models, gpt-oss, online for anyone to download, after testing how far an attacker could push them. Between keeping a model inside the lab and putting all of it online lies a whole range of choices, and each choice trades control for the chance of others to study, reuse and check the model. With the Python you know, you compare places on that range, follow the stages of GPT-2 month by month, and write a made-up rule for when a lab may release the weights of a model.

    **An everyday example.** A cook can serve a new dish only in the restaurant, sell it ready-made in a few shops, or publish the recipe in a book. In the restaurant, the cook decides who gets a plate and can take the dish off the menu tomorrow. Once the recipe is in a book, anyone can cook it, change it and pass it on, and nobody can take it back.
    """)
    return


@app.cell(hide_code=True)
def predict_months():
    guess_months = L.guess(
        "months",
        question="In February 2019, OpenAI released GPT-2 with 124 million parameters and held back the largest version, with 1.5 billion. How long did it take before that largest version came out as well? Answer before you read on.",
        options={
            "week": "One week",
            "right": "Nine months",
            "years": "Three years",
            "never": "It never came out, since a model that is held back once stays closed for good",
        },
        reveal="**Nine months.** \"In 2019, OpenAI stage-released language model GPT-2 in four sizes by increasing parameter count over nine months.\" Between the stages, OpenAI and outside researchers looked for misuse and for ways to detect the text of the model. In Exercise 2, you follow those four stages month by month.",
    )
    guess_months
    return (guess_months,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Staged release.** A staged release brings a model out step by step, so that its risks can be studied before the next step. GPT-2 came out in four sizes in 2019: 124 million parameters in February, 355 million in May, 774 million in August and 1.5 billion in November. Between the stages, four outside groups studied the larger models under a "non-commercial legal agreement": Cornell University looked at how people believe generated text, the Middlebury Institute at misuse by extremists, the University of Oregon at bias, and the University of Texas at Austin at detection. With the last stage, OpenAI wrote: "We've seen no strong evidence of misuse so far." Its detector found text of the largest model about 95% of the time, and OpenAI added: "We believe this is not high enough accuracy for standalone detection." Its conclusion in August 2019: "a combination of staged release and partnership-based model sharing is likely to be a key foundation" of responsible publication.

        **The release gradient.** In February 2023, Irene Solaiman, by then at Hugging Face, described release as a gradient of six levels. Fully closed: nothing leaves the developer, as with Gopher and Imagen. Staged: step by step, as with GPT-2. Hosted: people use the model in the developer's own app, as with Midjourney and ChatGPT. API: people call the model from their own code, as with GPT-3. Downloadable: people get the weights and run the model themselves, as with OPT-175B. Fully open: the weights, the code and the data, as with BLOOM and GPT-J. The word gradient means a scale here, not the gradient of training. Along the scale, "as systems become more open they better enable audits and community research but are more difficult to control for risks." Solaiman points at a second tension as well, "between concentrating power and mitigating risks.": a closed model keeps power with the few labs that can build one.

        **Control along the gradient.** The closed half of the gradient keeps a handle: through an API, a developer sees how the model is used, can limit the number of requests, block an account, and switch the model off. Licenses can set rules of use as well: the Responsible AI License "places behavioral use conditions on a model.", but such licenses are "difficult to enforce for downloadable or fully open systems." And control can slip: for Stable Diffusion, Solaiman writes, "model weights were leaked 12 days after their initial hosted release". Of fully open models, the paper says: "these systems cannot be gated."

        **Open weights.** A model with open weights can be studied, adapted and run by anyone, also on a computer without internet. Sayash Kapoor, Rishi Bommasani and 23 others call open foundation models "those with broadly available model weights (e.g. Llama 2, Stable Diffusion XL)", and ask for the marginal risk: what an open model adds to the risk of what already exists, such as a search engine. In July 2024, the NTIA of the United States advised the government to "actively monitor for potential risks to arise, but refrain from restricting the availability of open model weights", in three steps: collect evidence, evaluate it, and act on it if needed. Before the release of gpt-oss in August 2025, OpenAI fine-tuned the models on purpose to be as capable as possible in biology and cybersecurity, as an attacker might; the fine-tuned model "underperforms OpenAI o3, a model that is below Preparedness High capability level for biorisk and cybersecurity." The model card says why such a test comes first: "Once they are released, determined attackers could fine-tune them to bypass safety refusals".

        **The AI Act.** Since 2 August 2025, Article 53 asks every provider of a general-purpose AI model for technical documentation for the AI Office, information for the providers who build the model into their own systems, a policy to comply with copyright law, and a public summary of the training content. A model released under a free and open-source license, with its weights, its architecture and the information on its use made public, does not need the first two. "This exception shall not apply to general-purpose AI models with systemic risks." The guidelines of the Commission add that the release must not be a way to earn money.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The six levels of the release gradient, from top to bottom, each with what people outside the developer get and a model that was first released that way. The arrow on the left runs from more control for the developer at the top to more study, reuse and scrutiny by others at the bottom. A model can move down the gradient later, as GPT-2 did; a model whose weights are out cannot move back up.

        **The data in code.** `C.GRADIENT` is the list of the six levels, in the order of the picture: `["fully closed", "staged", "hosted", "API", "downloadable", "fully open"]`. `C.GPT2` is the staged release of GPT-2: a list of pairs, each with the month of 2019 and the size in millions of parameters, `[(2, 124), (5, 355), (8, 774), (11, 1500)]`. `C.EVALS` holds the names of three made-up evaluations, `["bio", "cyber", "autonomy"]`; `C.SCORES` holds five made-up models, from `"A"` to `"E"`, each with a dict of scores from 0 to 100, such as `C.SCORES["A"]`, which is `{"bio": 20, "cyber": 35, "autonomy": 10}`; and `C.LIMITS` holds the limits of a made-up lab, 50 for each evaluation. The gradient and the stages of GPT-2 come from the sources; the evaluations, scores and limits are made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **staged release** | STAYJD ri-LEES | releasing a model step by step, such as a larger version at each step, so that its risks can be studied before the next step | `C.GPT2` |
        | **release gradient** | ri-LEES GRAY-dee-ent | the scale of six ways to release a model, from fully closed to fully open (Solaiman, 2023) | `C.GRADIENT` |
        | **open weights** | OH-pen WAYTS | the trained parameters of a model, published so that anyone can download and run them | `"downloadable"` |
        | **misuse** | mis-YOOS | harm from people who use an AI system on purpose for bad ends, such as fraud or disinformation | |
        | `a_list.index(x)` | | the place of `x` in `a_list`, counting from 0 | `C.GRADIENT.index("API")` gives `3` |
        | `for a, b in pairs:` | | goes through a list of pairs, with the two values of each pair in `a` and `b` | `for when, size in C.GPT2:` |
        | `return` in a loop | | stops the function at once, with that value, in the middle of the loop | `return False` |
        """),
        L.watch_out("This lesson is not legal advice. The AI Act is summarized here as the course read the consolidated text of 27 July 2026, on 3 December 2026. The evaluations, the scores, the limits and the rule of Exercise 3 are made up by the course: a real decision weighs much more, such as the benefits, what the model adds to what is already out, and what others can do with it."),
        L.watch_out("Open weights are not open source. The weights can be public while the training data and the code stay private, and a license can still set conditions. Check what a release gives, not only what it is called."),
        L.watch_out("A staged release only helps when someone watches between the stages: who looks for misuse, what would stop the next step, and who decides. Without that, it is only a slower release."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To decide how to release an AI model:

        1. Write down what the model could be used for, the good and the bad, and what it adds to what is already out there.
        2. Choose a level on the gradient for now, not for good: fully closed, staged, hosted, API, downloadable or fully open.
        3. Before any step down the gradient, test the worst case: what could a determined attacker do with the model, without its safeguards?
        4. Between the steps, watch: collect reports of misuse, let outside researchers look, and decide beforehand what would stop the next step.
        5. Take the next step when the evidence allows it, and remember that the step to downloadable weights cannot be undone.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell counts the levels, shows the first and the last, finds the place of `"API"`, goes through the stages of GPT-2, and compares one score with its limit. Run the cell.
    """)
    return


@app.cell
def example_gradient():
    print(len(C.GRADIENT), C.GRADIENT[0], C.GRADIENT[-1])
    print(C.GRADIENT.index("API"), C.GRADIENT.index("fully open"))
    for when, size in C.GPT2:
        print(when, size)
    print(C.SCORES["B"]["cyber"], C.LIMITS["cyber"], C.SCORES["B"]["cyber"] >= C.LIMITS["cyber"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The gradient has 6 levels, from `fully closed` to `fully open`. `C.GRADIENT.index("API")` gives `3`: counting from 0, `"API"` is the fourth level; `"fully open"` has place `5`. The loop `for when, size in C.GPT2:` takes the pairs one by one, with the month in `when` and the size in `size`: 124 million parameters in month 2, 355 in month 5, 774 in month 8 and 1500 in month 11. Model `"B"` scores 62 for cyber, and the limit is 50, so `62 >= 50` gives `True`: the score is too high. In Exercise 1, `more_open` compares the places of two levels; in Exercise 2, `released` gives the largest model that is out in a given month; in Exercise 3, `may_open` says whether every score of a model stays under its limit.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_more_open():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which level is more open?

        `more_open(a, b, gradient)` gives `True` when level `a` comes further down the gradient than level `b`, toward fully open, and `False` otherwise. `a` and `b` are levels, such as `"API"`, and `gradient` a list of levels like `C.GRADIENT`, from closed to open. Replace the `...` with a comparison: the place of `a` in `gradient` is larger than the place of `b`.

        The check calls `more_open("API", "hosted", C.GRADIENT)`, which should give `True`. Then `more_open("staged", "fully open", C.GRADIENT)`, which should give `False`. Then more cases, with a level compared with itself and a shorter gradient of three levels among them.
        """),
        L.task("Make the function compare the places of the two levels."),
    ])
    return


@app.cell(hide_code=True)
def exercise_more_open():
    box_more_open = L.code_box("more_open", lines=3)
    box_more_open
    return (box_more_open,)


@app.cell(hide_code=True)
def check_more_open(box_more_open):
    result_more_open = L.check("more_open", box_more_open.value)
    result_more_open
    return (result_more_open,)


@app.cell(hide_code=True)
def hints_more_open():
    L.hints(
        "more_open",
        [
            "`gradient.index(a)` gives the place of `a` in the list, counting from 0, and `gradient.index(b)` the place of `b`. A larger place means further toward fully open. Which sign says that one number is larger than another?",
            "Check by hand with `more_open(\"API\", \"hosted\", C.GRADIENT)`: `\"API\"` has place 3 and `\"hosted\"` place 2, and 3 is larger than 2. So the check expects `True`.",
            "`    return gradient.index(a) ___ gradient.index(b)`",
        ],
        why="`gradient.index(a) > gradient.index(b)` holds when `a` comes later in the list than `b`, in any list of levels. The check first shows two different levels, so `>=` gives the same there; but a level is not more open than itself, and `more_open(\"hosted\", \"hosted\", C.GRADIENT)` should give `False`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_released():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The stages of GPT-2

        `released(stages, month)` gives the size of the largest model that is out in a given month: 0 when no stage has come out yet. `stages` is a list of pairs like `C.GPT2`, each with a month and a size, from the first stage to the last, and `month` is a month of the year, from 1 to 12. The loop goes through the stages, with the month in `when` and the size in `size`, and each time the condition holds, `largest` becomes the size of that stage. Replace the `...` with a condition: the stage came out in `month` or before.

        The check calls `released(C.GPT2, 6)`, which should give `355`. Then `released(C.GPT2, 1)`, which should give `0`. Then more cases, with the months of a stage itself and another made-up staged release among them.
        """),
        L.task("Make the condition hold for a stage that came out in the month or before."),
    ])
    return


@app.cell(hide_code=True)
def exercise_released():
    box_released = L.code_box("released", lines=7)
    box_released
    return (box_released,)


@app.cell(hide_code=True)
def check_released(box_released):
    result_released = L.check("released", box_released.value)
    result_released
    return (result_released,)


@app.cell(hide_code=True)
def hints_released():
    L.hints(
        "released",
        [
            "In the loop, `when` is the month of a stage and `month` the month asked for. A stage counts when it came out in that month or earlier. Which sign says that one number is smaller than another, or equal?",
            "Check by hand with `released(C.GPT2, 6)`: the stages of month 2 and month 5 had come out by month 6, the ones of month 8 and 11 not yet. The last stage that counts is the one of month 5, so the check expects `355`.",
            "`        if when ___ month:`",
        ],
        why="`when <= month` holds for every stage that came out by that month, the month itself included. The check first shows months between two stages, so `<` gives the same there; but in the month of a stage itself, that stage is out: `released(C.GPT2, 11)` should give `1500`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_may_open():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. May the weights go out?

        A made-up lab has a rule: it releases the weights of a model only when every evaluation score stays under its limit. `may_open(scores, limits)` gives `True` when the model passes, and `False` as soon as one score is at its limit or above. `scores` is a dict of scores like `C.SCORES["A"]`, and `limits` a dict of limits like `C.LIMITS`. The loop goes through the names of the limits; when the condition holds, `return False` stops the function at once. Replace the `...` with a condition: the score of `name` is at its limit or above.

        The check calls `may_open(C.SCORES["A"], C.LIMITS)`, which should give `True`. Then `may_open(C.SCORES["B"], C.LIMITS)`, which should give `False`. Then more cases, with a score exactly at its limit and other limits among them.
        """),
        L.task("Make the condition hold for a score at its limit or above."),
    ])
    return


@app.cell(hide_code=True)
def exercise_may_open():
    box_may_open = L.code_box("may_open", lines=6)
    box_may_open
    return (box_may_open,)


@app.cell(hide_code=True)
def check_may_open(box_may_open):
    result_may_open = L.check("may_open", box_may_open.value)
    result_may_open
    return (result_may_open,)


@app.cell(hide_code=True)
def hints_may_open():
    L.hints(
        "may_open",
        [
            "`scores[name]` is the score of the model on one evaluation, and `limits[name]` the limit for it. Which sign says that one number is larger than another, or equal?",
            "Check by hand with `may_open(C.SCORES[\"B\"], C.LIMITS)`: model B scores 30 for bio, under 50, but 62 for cyber, above 50. So the function should stop at `return False`.",
            "`        if scores[name] ___ limits[name]:`",
        ],
        why="`scores[name] >= limits[name]` compares each score with its own limit, whatever the limits are. The check first shows `C.LIMITS`, with 50 for every evaluation, so `scores[name] >= 50` gives the same there; but with other limits, such as 30 for bio, model C with 40 for bio should not pass.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    On 5 August 2025, OpenAI released the weights of gpt-oss-120b and gpt-oss-20b under the Apache 2.0 license. Before the release, it fine-tuned the models on purpose to be as capable as possible in biology and cybersecurity, the way an attacker might, and measured how far they got.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Why does a test like that matter more before a release of open weights than before a release through an API?",
        options={
            "faster": "Open weights make a model faster, so it can do more harm in less time",
            "right": "Once the weights are out, anyone can fine-tune the model and remove its safeguards, and the lab cannot take the weights back",
            "law": "The AI Act forbids open weights for every model, unless the lab runs this test",
            "same": "It matters just as much, since a lab can switch off a downloaded model from a distance, the same way as a model behind an API",
        },
        correct="right",
        why={
            "right": "Right: the model card says \"Once they are released, determined attackers could fine-tune them to bypass safety refusals\". Behind an API, the lab keeps a handle: it can block an account or switch the model off. In which of your three functions does the step to open weights happen?",
            "faster": "Open weights do not change the speed of a model. What changes for the lab once anyone can download the weights?",
            "law": "The AI Act does not forbid open weights; it even drops two duties for some open models. What changes for the lab once anyone can download the weights?",
            "same": "A downloaded model runs on the computer of whoever has it. Can the lab still switch it off?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Learning from incidents](/course/open/gov-incidents?lang=en), reports came in after release, and the loop of that lesson turned them into changes; here, the choice comes before release, and each step down the gradient gives away a part of that loop: behind an API, a lab can still switch a model off after an incident, but not once the weights are out. By your `more_open`, 15 of the 36 pairs of levels have a first level that is more open, and no level is more open than itself. By your `released`, nothing of GPT-2 was out in January 2019, 124 million parameters from February, and all 1.5 billion from November, nine months after the first stage. By your `may_open`, only models A and C stay under every limit of the made-up lab; D, with 50 for cyber, waits as well. Next on the route of this domain comes *The duty of AI literacy*: what the AI Act asks of the people who build and use AI systems.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_may_open, result_more_open, result_released):
    L.wrap_up(result_more_open, result_released, result_may_open, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
