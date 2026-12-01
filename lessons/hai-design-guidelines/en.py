# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-design-guidelines. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-design-guidelines", "en")
    C = L.checks   # missing and share, the made-up products, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_feed():
    quick_feed = L.choice(
        "quick-feed",
        question="In a study, many Facebook users blamed their friends when posts of those friends were missing from their News Feed. What was missing from the mental model of these users?",
        options={
            "friends": "That their friends posted less often than before",
            "right": "That an algorithm picks the posts they see",
            "speed": "A fast internet connection",
            "nothing": "Nothing: a mental model only has to predict what the system does, and theirs did",
        },
        correct="right",
        why={
            "right": "Right: 62.5% of them did not know that an algorithm picked the posts, so they blamed their friends. In this lesson, guidelines for AI products start with making clear what the system does. How would a product make that clear?",
            "friends": "The friends did post: the algorithm left those posts out. What did the users not know about the News Feed? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "speed": "The posts were not slow to load: they were never shown. Who chose which posts appeared? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "nothing": "Their model predicted wrongly: they expected to see every post of their friends. What did they miss about how the News Feed works? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_feed
    return (quick_feed,)


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="You know what you want an app to do, but cannot work out how to make it do that. What is this distance called?",
        options={
            "right": "The gulf of execution",
            "evaluation": "The gulf of evaluation",
            "conceptual": "A conceptual model",
            "image": "The system image, which the designer shows to the user",
        },
        correct="right",
        why={
            "right": "Right: the gulf of execution is the distance between what you want to do and the actions a system offers for it. A product that is easy to call and easy to correct makes it narrower. Which other guideline would help?",
            "evaluation": "The gulf of evaluation is about seeing what the system did, after you acted. Which gulf lies before the action? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "conceptual": "A conceptual model is the simplified explanation of how the system works that a designer chooses. What is the distance between what you want and what the system offers called? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "image": "The system image is how the model of the designer reaches the user, through the system itself. Which gulf is about making the system do what you want? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A navigation app picks a new route without saying why. A music app keeps playing a kind of song that you skip every time. A voice assistant waits for a command, and gives no hint of what you may ask. Each of these products works most of the time, and each one leaves its users guessing. In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), users acted on a mental model built from what the system showed them. Guidelines for AI products collect what designers can do so that people build a model that works: say what the system can do, make it easy to correct, and change with care over time.

    **An everyday example.** A good waiter tells you on your first evening what the kitchen makes and how long it takes. The waiter brings the food at a good moment, takes a wrong dish back without fuss, and says why the soup took longer. On your next visit, the waiter remembers that you do not like onions, but asks before leaving them out of every dish.
    """)
    return


@app.cell(hide_code=True)
def predict_violations():
    guess_violations = L.guess(
        "violations",
        question="49 practitioners in human-computer interaction checked 20 popular AI products against 18 guidelines. How often did they find a guideline broken, compared with how often they found one applied? Answer before you read on.",
        options={
            "never": "Almost never: popular products follow the guidelines",
            "right": "Almost as often as applied",
            "twice": "Twice as often as applied",
            "always": "Always: the guidelines were too new for any product to follow",
        },
        reveal="**Almost as often as applied.** They found 313 examples of a guideline applied and 277 of a guideline broken, besides 89 in between and 106 where a guideline did not apply. Popular products broke the guidelines about as often as they followed them.",
    )
    guess_violations
    return (guess_violations,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Rules for AI products.** An AI system is wrong now and then, often in ways that its users cannot predict, and it can change as it learns. The usual rules for interfaces do not cover that, so research teams and companies wrote rules for AI products. **Human-AI guidelines** are design rules for how an AI product should behave toward the people who use it, such as making clear what the system can do and how well, and making it easy to dismiss or correct.
        """),
        mo.md(r"""
        **18 guidelines in four phases.** Saleema Amershi and others (2019), a team at Microsoft, started from a long list: "we obtained 168 potential AI design guidelines". They merged, tested and rewrote them in four rounds, and 18 were left. "We organized the guidelines into four top-level categories based on when during the user's interaction they applied": initially, during interaction, when wrong, and over time. Initially, a product should "Make clear what the system can do" and "Make clear how well the system can do what it can do": "Help the user understand how often the AI system may make mistakes." During interaction, it should "Time services based on context", "Match relevant social norms" and "Mitigate social biases".
        """),
        mo.md(r"""
        **When wrong, and over time.** An AI system will be wrong at times, so the third phase is about recovering: "Support efficient dismissal", "Support efficient correction" and "Make clear why the system did what it did". The fourth phase is about change: "Learn from user behavior", "Update and adapt cautiously" and "Notify users about changes". In this lesson, the four phases are written `"initially"`, `"during"`, `"when wrong"` and `"over time"`.
        """),
        mo.md(r"""
        **Testing them on real products.** The team asked "49 HCI practitioners" to check "20 popular AI-infused products" of 10 kinds, such as navigation, music, email and voice assistants. For each guideline, a person looked for an example, and rated it from "clearly violated" to "clearly applied", or "does not apply". They found 785 examples: "313 applications, 277 violations, 89 neutrals ..., and 106 instances of 'does not apply'." A voice assistant broke guideline 1: "When [the assistant] was invoked verbally...I was not given any indication of what commands I could request." A navigation app applied guideline 11: "The route chosen by the app was made based on the Fastest Route, which is shown in the subtext." Guideline 11, saying why, "had one of the highest number of violations."
        """),
        mo.md(r"""
        **Not every guideline fits every product.** "Guidelines 3, 5, and 6 had the highest number of 'does not apply' ratings.", and the team notes that "some guidelines do not directly apply to AI systems that lack graphical user interfaces (e.g., voice-based virtual assistants and activity trackers)." A guideline that does not apply is neither followed nor missed. Guidelines can pull against each other as well: "We anticipate situations where there will be interactions and trade-offs in attempts to employ several of the guidelines." A review does not end in a grade: it shows a team what is missing, phase by phase, and the team chooses what to fix first. Microsoft's HAX Toolkit puts the 18 guidelines together with a workbook for that choice: "Work together with your team to prioritize which Guidelines to implement in your product."
        """),
        mo.md(r"""
        **PAIR.** The People + AI Research team at Google (PAIR) wrote the People + AI Guidebook: "Originally launched in 2019, they've been updated with new insights." Its six chapters go from what users need and the data, through mental models, explaining and trust, and feedback and control, to errors. Its chapter on mental models fits the start of the 18 guidelines: "Mental models help set expectations for what a product can and can't do." It advises: "Be up-front about what your product can and can't do the first time the user interacts with it."

        The picture shows the 18 guidelines along the time a person spends with a product.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Each box is one phase, with a square for each of its guidelines. A review walks a product along all 18, and answers for each one: applied, missing, or does not apply.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **human-AI guidelines** | HYOO-mun AY-eye GYDE-lynz | design rules for how an AI product should behave toward the people who use it, such as making clear what the system can do and how well, and making it easy to dismiss or correct | `review` |
        """),
        L.watch_out("The four products and all their answers in the exercises are made up by the course. The numbers of the study, such as 313 and 277, are real."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To walk an AI product along the guidelines:

    1. Take the 18 guidelines in their four phases: initially, during interaction, when wrong and over time.
    2. For each guideline, look for an example in the product, and answer `"yes"` (applied), `"no"` (missing) or `"n/a"` (does not apply).
    3. Count, for each phase, the guidelines the product misses.
    4. Compute the share of the guidelines that apply which the product follows; a guideline that does not apply counts in neither.
    5. Choose with the team what to fix first, since guidelines can pull against each other.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The email replies, a made-up product that suggests short answers to an email, in the phase when wrong: one answer for each of the guidelines 7 to 11. The loop counts the answers `"no"`. Run the cell.
    """)
    return


@app.cell
def example_when_wrong():
    answers = ["yes", "yes", "yes", "no", "no"]
    no = 0
    for answer in answers:
        if answer == "no":
            no += 1
    print(no)
    print(len(answers))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Two of the five guidelines for when the system is wrong are missing: the email replies do not hold back when in doubt (guideline 10), and do not say why they suggest an answer (guideline 11). In Exercise 1, you count this for every phase of a review at once. In Exercise 2, you compute a share: what should an answer `"n/a"` count?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What a product misses, phase by phase

        `missing(review)` gives, for each phase, how many guidelines a product misses. `review` holds, for each phase, the list of its `answers`, one per guideline: `"yes"`, `"no"` or `"n/a"`. `review.items()` gives each `phase` with its `answers`, and the inner `for` loop goes through each `answer`. `counts` holds the count of each phase so far: `counts[phase]` starts at 0. Replace the `...`.

        The check calls `missing({"initially": ["yes", "no"], "when wrong": ["no", "yes", "yes"]})`, which should give `{"initially": 1, "when wrong": 1}`. Then `missing({"during": ["yes", "yes", "n/a"]})`, which should give `{"during": 0}`, and `missing({"initially": ["n/a", "yes"], "over time": ["no", "n/a"]})`, which should give `{"initially": 0, "over time": 1}`. Then more cases, with the whole reviews of the four products.
        """),
        L.task("Give the new count of the phase at each answer `\"no\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=9)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`counts[phase]` holds how many guidelines of this phase are missing so far. What should it become when one more `answer` is `\"no\"`?",
            "Check by hand with `missing({\"over time\": [\"no\", \"yes\", \"no\", \"no\"]})`: three of the four answers are `\"no\"`, so the count goes from 0 to 1, 2 and 3. So the check expects `{\"over time\": 3}`.",
            "`                counts[phase] = ___`",
        ],
        why="`counts[phase] + 1` adds one to the count so far, at each answer `\"no\"`. `counts[phase] += 1` on its own line does the same. With `1` in its place, the count of a phase stays at 1, however many guidelines it misses.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The share of the guidelines that apply

        `share(answers)` gives the share of the guidelines that apply which a product follows, a number from 0 to 1. `answers` is a list of answers, `"yes"`, `"no"` or `"n/a"`. The `for` loop goes through each `answer`, and counts in `yes` the guidelines the product applies, and in `no` the ones it misses. Replace the `...` in the `return` line.

        The check calls `share(["yes", "no", "yes", "yes"])`, which should give `0.75`. Then `share(["no", "no", "yes", "no", "no"])`, which should give `0.2`, and `share(["yes", "yes"])`, which should give `1.0`. Then more cases, with answers `"n/a"` among them.
        """),
        L.task("Give the share of the guidelines that apply which the product follows."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=10)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`yes` counts the guidelines the product applies, and `no` the ones it misses; an answer `\"n/a\"` is in neither. Which guidelines belong in the share, and what do you divide by?",
            "Check by hand with `share([\"n/a\", \"no\", \"yes\", \"n/a\"])`: one guideline applied, one missed, and two that do not apply. So the check expects `0.5`.",
            "`    return ___`",
        ],
        why="`yes / (yes + no)` divides the guidelines the product applies by all the guidelines that apply. `yes / (len(answers) - answers.count(\"n/a\"))` gives the same. `yes / len(answers)` counts a guideline that does not apply as missed, and is only right when every guideline applies, as in the first cases of the check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. An update that confuses

    Use what you read about the four phases, and what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A navigation app starts to change routes by itself to avoid traffic, from one day to the next. Users complain that they do not know why the route changes, and that they cannot get their own route back. Which plan fits the guidelines best?",
        options={
            "learn": "Learn faster from what users drive, so that the new routes fit better",
            "screen": "Show more on the screen, such as the weather along the route",
            "right": "Announce the new feature, show why a route changed, and make the old route one tap away",
            "off": "Turn the feature off for everyone until it picks the best route every single time, for every user",
        },
        correct="right",
        why={
            "right": "Right: this follows guideline 18, notify users about changes, guideline 11, make clear why, and guideline 9, support efficient correction, in the phases over time and when wrong. Which of the three would you build first?",
            "learn": "Learning from behavior is guideline 13, but it does not tell users why the route changed, or give their route back. Which guidelines of the phase when wrong would?",
            "screen": "More on the screen does not answer the complaint: users still do not know why the route changed. What would tell them?",
            "off": "A route that is best every single time, for every user, does not exist: an AI system will be wrong at times, and the guidelines are about what happens then. What helps users when the route is wrong?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), users acted on a mental model built from what the system showed them. Here, you walked AI products along the 18 guidelines of Amershi and others (2019), in four phases: initially, during interaction, when wrong and over time. In Exercise 1, each made-up product missed the most over time, 13 of the 28 guidelines of that phase together; in Exercise 2, the navigation app followed 0.75 of the guidelines that apply to it, and the voice assistant 0.5. Guidelines 1 and 2 help users build a mental model that works from the start. In *Showing uncertainty in the interface*, you work out how a system can show how sure it is, as guideline 2 asks.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_missing, result_share):
    L.wrap_up(result_missing, result_share, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
