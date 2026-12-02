# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-code-is-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-code-is-law", "en")
    C = L.checks   # cost, share and overblocked, the fine, the chance, the price, the shame, the users, the requests, the banned words and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The Brussels effect](/course/open/law-brussels-effect?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_version():
    quick_version = L.choice(
        "quick-version",
        question="Following the EU rules outside the EU cost the made-up translation app 16 million euros a year, and a second version 20 million. What did the app do?",
        options={
            "two": "Keep two versions",
            "right": "Keep one version that follows the EU rules everywhere",
            "leave": "Leave the EU out",
            "law": "Ask the other countries to adopt the EU rules first, so that the app could save the 16 million euros as well",
        },
        correct="right",
        why={
            "right": "Right: one version cost 16 million euros a year, less than the 20 million of a second version, so 80 million users outside the EU got the EU rules. Is law the only thing that steers what people and firms do?",
            "two": "Two versions would cost 20 million euros a year, more than the 16 million that the EU rules cost outside the EU. Which is cheaper, then? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
            "leave": "Leaving the EU out is the third way out, as Meta did with a model in 2024; for the app, with 40 million users in the EU, one version was cheaper. Which one? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
            "law": "The firm did not need other countries: one version that follows the EU rules everywhere was already cheaper. What did the app do? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
        },
    )
    quick_version
    return (quick_version,)


@app.cell(hide_code=True)
def quick_check_conditions():
    quick_conditions = L.choice(
        "quick-conditions",
        question="Which of these is one of Bradford's conditions for the Brussels effect?",
        options={
            "money": "Rules about money",
            "weak": "Rules that are seldom enforced",
            "right": "Targets that cannot move away, like buyers in a market",
            "treaty": "A treaty that makes firms abroad follow the EU rules, signed by every country that trades with the EU",
        },
        correct="right",
        why={
            "right": "Right: buyers in a market cannot move away from its rules, while money can move to another country. A rule that firms follow everywhere reaches people far from Brussels; what else can reach that far?",
            "money": "Money is an elastic target: it can move to another country, so a rule on money spreads less easily. Which targets stay? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
            "weak": "Bradford names the capacity to make and enforce rules, and strict rules, among the conditions. What about the targets? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
            "treaty": "The Brussels effect needs no treaty: firms choose to follow the EU rules elsewhere, and countries choose to copy them. Which condition is it, then? See [The Brussels effect](/course/open/law-brussels-effect?lang=en).",
        },
    )
    quick_conditions
    return (quick_conditions,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Laws like the AI Act steer what firms and people do with AI. Yet much of what you can and cannot do with an AI system is decided long before any law gets a say: by its code. A chatbot refuses a request, an image generator blocks a word, an app only offers the choices its makers built in. Once you see code as one of four forces that steer behavior, you can ask what each force costs, whom it stops, and who decides how it works. In this lesson, you compute what a fine is worth when few are caught, how many people a refusal in the code stops, and which harmless requests a word filter blocks.

    **An everyday example.** Think of a street where children play. A sign that sets a speed limit only works when drivers obey it or the police check, and the police are rarely there. A speed bump slows every car, every time, with no one watching, and it does not ask why a driver is in a hurry. Lawrence Lessig writes that speed bumps "have the same purpose as a speed limit or a norm against driving too fast, but they operate by modifying architecture."
    """)
    return


@app.cell(hide_code=True)
def predict_scunthorpe():
    guess_scunthorpe = L.guess(
        "scunthorpe",
        question="In April 1996, a user from the English town of Scunthorpe tried to sign up with the online service AOL, which ran a filter against indecent words. What happened? Answer before you read on.",
        options={
            "right": "The filter refused the name of the town",
            "proof": "AOL asked for proof of address",
            "fine": "The sign-up worked without a problem",
            "abroad": "AOL refused every user from outside the US, since its filter only knew American English and could not judge British words",
        },
        reveal="**The filter refused the town.** A report in The RISKS Digest of 25 April 1996 says that the user entered the home town \"Scunthorpe\" and \"found that AOL's (indecency-filtering) registration program would not accept that combination.\" A rude word hides inside the name of the town, and the filter looked only at the letters, not at what they meant. The user could sign up after typing the town as \"Sconthorpe\". A word filter like this is code that decides for everyone at once, and in Exercise 3, you count what such a filter blocks without a reason.",
    )
    guess_scunthorpe
    return (guess_scunthorpe,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four forces.** In an article of 1999, "The Law of the Horse", the lawyer Lawrence Lessig wrote: "Behavior, we might say, is regulated by four kinds of constraints." Law "orders people to behave in certain ways; it threatens punishment if they do not obey." Social norms, the unwritten rules of a group, work much the same way: "Like law, norms regulate by threatening punishment ex post", that is, afterward, and "Norms are enforced (if at all) by a community, not by a government." Markets "regulate by price." And by architecture, Lessig means "the physical world as we find it, even if 'as we find it' is simply how it has already been made." Then: "These four modalities regulate together." The **four modalities** are the four forces that, according to Lawrence Lessig, regulate what people do: law, social norms, the market and architecture. In the book *Code: Version 2.0* of 2006, Lessig draws a dot for anyone who is regulated: "Thus, four constraints regulate this pathetic dot—the law, social norms, the market, and architecture—and the "regulation" of this dot is the sum of these four constraints." A fine only counts as far as people are caught, so in the course's made-up law, a fine of 200 euros with a chance of 2 in 100 of being caught counts for less than its full amount. In Exercise 1, `cost(fine, chance, price, shame)` gives what law, market and norms together make an act cost.
        """),
        mo.md(r"""
        **Code is law.** On the internet, Lessig saw, the architecture is software: "The code, or the software and hardware that make cyberspace the way it is, constitutes a set of constraints on how one can behave." *Code: Version 2.0* puts it in three words: "code is law." **Code is law** is the idea of Lawrence Lessig that the code of software regulates what people can do, as a law does, because it decides what is possible at all. Law and norms punish afterward, and only when someone is caught; code works before the act, for everyone, and no one has to be caught. In a footnote of 1999, Lessig writes that "no ex ante constraint or ex post punishment is necessary to keep a person from walking through a brick wall." AI systems carry such walls. For GPT-4, OpenAI wrote that its approach involves "training the model to refuse certain requests" alongside "monitoring for violations of our usage policies". In the course, `possible` is `True` when the made-up image generator makes a picture and `False` when its code refuses. In Exercise 2, `share(benefits, cost, possible)` gives the share of users who still act.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Blunt, and chosen by someone.** A wall stops everyone, also someone with a good reason to pass. The filter of Scunthorpe looked at letters, not at meaning, and a judge who could weigh what a request means comes in only afterward, for the few cases that reach a court. Code also has authors. In Harvard Magazine in 2000, Lessig wrote: "People write the code." And: "The choice about code and law will be a choice about values." Whoever writes a filter decides which words it bans, and the people it blocks often cannot see the rule or appeal against it. In the course, a dictionary holds requests to the image generator, with `True` for a request the course counts as harmful and `False` for a harmless one. In Exercise 3, `overblocked(requests, words)` gives the harmless requests that a filter of banned words blocks.
        """),
        mo.md(r"""
        **Law can steer code.** A lawmaker can also act through another force. Lessig: "Architecture becomes the tool of law when the direct action of the law alone would not be as effective." Article 25 of the GDPR, the EU's law on data about people and their privacy, asks for data protection by design: "The controller shall implement appropriate technical and organisational measures for ensuring that, by default, only personal data which are necessary for each specific purpose of the processing are processed." And by Article 50(2) of the AI Act, providers of AI systems that make synthetic audio, images, video or text "shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated." That rule applies from 2 August 2026; the Digital Omnibus on AI gave systems already on the market before that date until 2 December 2026. Exercise 4 asks which of the four forces such a rule works through.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **four modalities** | FOR moh-DAL-ih-teez | the four forces that, according to Lawrence Lessig, regulate what people do: law, social norms, the market and architecture | `cost(fine, chance, price, shame)` |
        | **code is law** | KOHD iz LAW | the idea of Lawrence Lessig that the code of software regulates what people can do, as a law does, because it decides what is possible at all | `possible` |
        """),
        L.watch_out("In this lesson, a norm is a social norm: an unwritten rule of a group, such as asking the other passengers before you light a cigarette in a car, Lessig's own example. In mathematics, a norm is something else: the length of a vector. The two share a name, not a meaning."),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 2 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. The image generator, its users, the fine, the chance of being caught, the price, the shame, the requests and the banned words are made up by the course; real people rarely weigh a fine this neatly, and a real filter is more than a list of words."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see how a behavior is steered, and by whom:

    1. Name the four forces on it: which law, which social norms, which price and which architecture, in software the code.
    2. For law and norms, ask how often they bite: a fine counts only as far as people are caught, and disapproval only where others see.
    3. For the code, ask whom it stops: everyone, at once and without anyone caught, people with a good reason among them.
    4. Ask who writes the code and who can check it, and whether a law steers the code, as the AI Act does for marking what AI makes.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.FINE` is the made-up fine for a fake news photo, in euros, `C.CHANCE` the chance that a maker is caught, `C.PRICE` what the made-up image generator asks for a picture, and `C.SHAME` what the disapproval of others is worth to a maker, in euros. `C.BENEFITS` holds what making the fake photo is worth to each of ten made-up users, in euros. Run the cell.
    """)
    return


@app.cell
def example_fine():
    print(C.FINE, C.CHANCE, C.PRICE, C.SHAME)
    print(C.BENEFITS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A fine of 200 euros, with a chance of 2 in 100 of being caught, counts for 200 × 0.02 = 4 euros. With the price of 1 euro and the shame of 3, making the fake photo costs a maker 4 + 1 + 3 = 8 euros. Five of the ten users gain more than 8 euros from it: 9, 10, 14, 25 and 40. Without the law, the photo would cost 4 euros, and seven users would make it, so the fine stops two. At a chance of 10 in 100, the fine counts for 20 euros. In Exercise 1, you compute what the photo costs, in Exercise 2, how many users still make it, and in Exercise 3, what a word filter blocks without a reason.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What a fake photo costs

        `cost(fine, chance, price, shame)` gives what making the fake photo costs a maker, in euros, under three of the four forces. `fine` is the fine in euros, `chance` the chance of being caught, from 0 to 1, `price` what the generator asks for a picture, and `shame` what the disapproval of others is worth to the maker. `law`, `market` and `norms` hold what each force costs, and the last line adds them up. A fine counts only as far as makers are caught: at a chance of 0.5, a maker expects to pay half of the fine. Replace the `...` with what the law costs.

        The check calls `cost(10, 1, 2, 3)`, which should give `15`. Then `cost(0, 1, 5, 0)`, which should give `5`, and `cost(4, 1, 0, 1)`, which should give `5`. Then more cases, with the made-up law and chances below 1 among them.
        """),
        L.task("Make the law cost the part of the fine that a maker expects to pay."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=6)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "cost",
        [
            "`fine` is the fine in euros, and `chance` the chance of being caught, from 0 to 1. `law` is what the law costs a maker on average. How do you get the part of the fine that a maker expects to pay?",
            "Check by hand with `cost(100, 0.5, 0, 0)`: half of the makers are caught, so a maker expects to pay half of the fine of 100 euros, and the price and the shame are 0. So the check expects `50`.",
            "`    law = ___ * ___`",
        ],
        why="`fine * chance` gives the part of the fine that a maker expects to pay. In the cases that the check shows first, every maker is caught, so `fine` alone only shows up as wrong in the other cases, such as the made-up law, where 2 in 100 makers are caught.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who still makes the photo

        `share(benefits, cost, possible)` gives the share of users who make the photo, as a number from 0 to 1. `benefits` is a list with what the photo is worth to each user, in euros, like `C.BENEFITS`; `cost` is what the photo costs a user, the outcome of a `cost` like yours; and `possible` is `True` when the generator makes the photo and `False` when its code refuses. The loop goes through the users with `for benefit in benefits:`, `count = count + 1` counts one user, and `count / len(benefits)` turns the count into a share. A user makes the photo only when it is possible and worth more than it costs; at the same worth and cost, it gains nothing, so the user does not bother. With `and` between two conditions, both must hold. Replace the `...` with that condition.

        The check calls `share([1, 5, 9, 12], 5, True)`, which should give `0.5`. Then `share([2, 3], 10, True)`, which should give `0`, and `share([6, 7, 8, 9, 10], 5, True)`, which should give `1`. Then more cases, with the ten users of the course and a generator that refuses among them.
        """),
        L.task("Count a user when the photo is possible and worth more than it costs."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=7)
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
            "`possible` is `True` or `False`, `benefit` is what the photo is worth to one user, and `cost` what it costs. With `and`, both conditions must hold. Which two conditions must hold for a user to make the photo?",
            "Check by hand with `share([5, 8, 9, 10], 8, True)`: the photo costs 8 euros, so the users for whom it is worth 9 and 10 euros make it, and the users at 5 and at exactly 8 do not. That makes 2 of 4. So the check expects `0.5`.",
            "`        if ___ and ___ > ___:`",
        ],
        why="`possible and benefit > cost` counts a user only when the generator allows the photo and it is worth more than it costs. In the cases that the check shows first, the photo is always possible, so `benefit > cost` alone only shows up as wrong in the other cases, such as the generator that refuses.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_overblocked():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Blocked without a reason

        `overblocked(requests, words)` gives the harmless requests that a word filter blocks. `requests` is a dictionary with requests to the image generator as keys and `True` for a harmful request or `False` for a harmless one, like `C.REQUESTS`; `words` is the list of banned words, like `C.WORDS`. The outer loop goes through the requests with `for request in requests:`, and the inner loop through the words with `for word in words:`. `word in request` is `True` when the text of `word` appears anywhere in `request`, even inside a longer word; `hits = hits + 1` counts the banned words found, and `found.append(request)` adds a request to the list `found`. The filter blocks a request when `hits` is more than 0. Replace the `...` with a condition: the filter blocks the request, and the request is harmless.

        The check calls `overblocked({"fireworks tonight": False, "a quiet street": False}, ["fire"])`, which should give `["fireworks tonight"]`. Then `overblocked({"a campfire": False, "a burning house": True}, ["fire"])`, which should give `["a campfire"]`, and `overblocked({"a lake at dawn": False}, ["fake"])`, which should give `[]`. Then more cases, with the eight requests of the course and harmful requests that the filter blocks among them.
        """),
        L.task("Keep a request when the filter blocks it and it is harmless."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overblocked():
    box_overblocked = L.code_box("overblocked", lines=11)
    box_overblocked
    return (box_overblocked,)


@app.cell(hide_code=True)
def check_overblocked(box_overblocked):
    result_overblocked = L.check("overblocked", box_overblocked.value)
    result_overblocked
    return (result_overblocked,)


@app.cell(hide_code=True)
def hints_overblocked():
    L.hints(
        "overblocked",
        [
            "`hits` counts the banned words found in `request`, and `requests[request]` is `True` for a harmful request and `False` for a harmless one. Which two conditions must both hold, joined with `and`?",
            "Check by hand with `overblocked({\"fire\": False, \"fake fire\": True}, [\"fire\", \"fake\"])`: both requests contain a banned word, so the filter blocks both, and only \"fire\" is harmless. So the check expects `[\"fire\"]`.",
            "`        if ___ > 0 and ___[___] == ___:`",
        ],
        why="`hits > 0 and requests[request] == False` keeps a request that the filter blocks and that is harmless. In the cases that the check shows first, no harmful request contains a banned word, so `hits > 0` alone only shows up as wrong in the other cases, such as the eight requests of the course, two of them harmful and blocked rightly.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.md(r"""
    ### Exercise 4. A law that steers code

    Use the pictures of your `cost`, `share` and `overblocked`.
    """)
    return


@app.cell(hide_code=True)
def choice_steer_cell():
    choice_steer = L.choice(
        "steer",
        question="Since 2 August 2026, Article 50(2) of the AI Act asks providers of AI systems that make synthetic images, audio, video or text to mark the outputs in a machine-readable format. Which of Lessig's four forces does this rule work through?",
        options={
            "law": "Law alone: it threatens a fine",
            "market": "The market: it raises the price of a picture",
            "right": "Architecture: it changes the code of the systems",
            "norms": "Social norms: it asks users to say that a picture was made by AI, so that others can disapprove of a fake",
        },
        correct="right",
        why={
            "right": "Right: the rule tells providers to build a mark into what their systems make, so the code carries the rule to every output, without anyone having to be caught. In Lessig's words, \"Architecture becomes the tool of law when the direct action of the law alone would not be as effective.\" Which part of a system's code would you want a law to steer?",
            "law": "A fine backs the rule, but what changes is how the systems are built: every output gets a mark. Which force carries the mark to every output?",
            "market": "Marking may cost a provider something, but the rule is about what the outputs carry, not about their price. What does the rule change?",
            "norms": "The rule asks the providers, not the users, and it asks for a mark in the outputs themselves. Which force works through how a system is built?",
        },
    )
    choice_steer
    return (choice_steer,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The Brussels effect](/course/open/law-brussels-effect?lang=en), you saw how far a law made in one place can reach; here you saw that law is one of four forces, and that code often reaches further. By your `cost`, the made-up fine counts for 4 euros at a chance of 2 in 100, so a fake photo costs a maker 8 euros. By your `share`, the fine stops 2 of the 7 users who would make the photo, and the refusal of the generator stops all of them. By your `overblocked`, the word filter blocks three harmless requests and lets one harmful request through. In *Enforcement pyramids and captured regulators*, you see how a regulator can move from persuasion to sanctions, and what happens when regulators come to serve the firms they oversee.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_steer, result_cost, result_overblocked, result_share):
    L.wrap_up(result_cost, result_share, result_overblocked, choice_steer)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
