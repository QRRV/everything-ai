# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-regulation-theory. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-regulation-theory", "en")
    C = L.checks   # respond, escalate and choose, the steps of the pyramid, the firms, their gains, the rules and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Code is law: four ways to steer behavior](/course/open/law-code-is-law?lang=en) and [Repeating until something happens: while](/course/open/py-while?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="A made-up law sets a fine of 200 euros for a fake news photo, and 2 in 100 makers are caught. What does the fine count for in what a fake photo costs a maker?",
        options={
            "whole": "200 euros",
            "two": "2 euros",
            "right": "4 euros: the fine times the chance",
            "nothing": "Nothing at all, since a maker who is so rarely caught can simply ignore the law, and only code can stop a fake photo",
        },
        correct="right",
        why={
            "right": "Right: a fine counts only as far as people are caught, so 200 × 0.02 = 4 euros. A regulator rarely catches everyone, and a fine is one of its steps; which steps come before it?",
            "whole": "The whole fine counts only for a maker who is sure to be caught. How much does a maker expect to pay at 2 in 100? See [Code is law: four ways to steer behavior](/course/open/law-code-is-law?lang=en).",
            "two": "2 is the chance in hundredths, not what the fine counts for. What do you get when you multiply the fine by the chance? See [Code is law: four ways to steer behavior](/course/open/law-code-is-law?lang=en).",
            "nothing": "A fine that is rarely enforced still counts for something: the fine times the chance of being caught. How much is that here? See [Code is law: four ways to steer behavior](/course/open/law-code-is-law?lang=en).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="What does this code show?\n\n```python\nlevel = 0\nwhile level < 3:\n    level = level + 1\nprint(level)\n```",
        options={
            "two": "2",
            "right": "3, since the loop stops when `level < 3` is `False`",
            "four": "4, one round too many",
            "forever": "Nothing at all, since the loop goes on forever: `level` keeps growing, and a `while` loop never looks at its condition again",
        },
        correct="right",
        why={
            "right": "Right: after three rounds, `level` is 3, the condition `level < 3` gives `False`, and the loop stops. In Exercise 2, a `while` loop climbs a pyramid until a step works; what must its condition say?",
            "two": "After two rounds, `level` is 2, and `2 < 3` is still `True`, so the loop goes on once more. Where does it stop? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "four": "At `level` 3, the condition `3 < 3` gives `False`, so a fourth round never starts. What does `print` show, then? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "forever": "`while` looks at its condition before every round, and `level` grows by 1 each time, so the condition turns `False`. When? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A law only works as far as someone enforces it, and the AI Act leaves much of that to authorities in each EU country. Such a regulator meets firms that break a rule by mistake and firms that break it on purpose, and it cannot take every slip to court. It also needs the knowledge of the firms it oversees, and may come to see the world through their eyes. In this lesson, you write the rule that takes a regulator up and down a pyramid of sanctions, compute at which step a firm that weighs only money gives in, and see which rules a regulator picks when the firms count a little more.

    **An everyday example.** Think of a referee in a soccer game. After a small foul, the referee usually talks to the player first; after another, out comes a yellow card, and only then a red one. A referee who shows red at the first small foul loses the players' trust, and one who never shows a card gets ignored. And a referee who wants to be liked by one team starts to see the game through that team's eyes.
    """)
    return


@app.cell(hide_code=True)
def predict_garante():
    guess_garante = L.guess(
        "garante",
        question="On 31 March 2023, the Italian data protection authority, the Garante, imposed an \"immediate temporary limitation\" on how OpenAI processed the data of users in Italy, and warned of a fine of up to 20 million euros. ChatGPT was no longer available in Italy. What happened next? Answer before you read on.",
        options={
            "right": "OpenAI made changes, and ChatGPT returned within a month",
            "fine": "OpenAI paid the fine of 20 million euros at once",
            "gone": "ChatGPT stayed blocked in Italy",
            "eu": "The EU overruled the Garante within days, since a single country may not act against a service that people use all over the EU",
        },
        reveal="**OpenAI made changes, and ChatGPT returned.** On 12 April 2023, the Garante set measures for OpenAI to take, with 30 April as the deadline, and promised to lift its order once they were taken. On 28 April, the Garante wrote: \"OpenAI reinstated access to ChatGPT for Italian users.\" The investigation went on, and on 20 December 2024, the Garante fined OpenAI 15 million euros, a fine \"calculated taking into account the company's cooperative attitude.\" In a judgment published on 18 March 2026, the Court of Rome upheld OpenAI's appeal against that decision, and the fine fell away. The Garante began high, with a stop, and stepped down as OpenAI cooperated. In Exercise 1, you write the rule that takes a regulator up and down such steps.",
    )
    guess_garante
    return (guess_garante,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A pyramid of sanctions.** In 1992, Ian Ayres and John Braithwaite published the book *Responsive Regulation*. Braithwaite later summed it up: "The most distinctive part of responsive regulation is the regulatory pyramid. It is an attempt to solve the puzzle of when to punish and when to persuade." **Responsive regulation** is an approach to enforcement in which a regulator starts with persuasion, moves up a pyramid of heavier sanctions only while a firm keeps breaking the rules, and moves back down once the firm cooperates. In the example pyramid of the book, six steps run from the base up: persuasion, a warning letter, a civil penalty, a criminal penalty, suspending the license and revoking it. Braithwaite: "The idea of the pyramid is that our presumption should always be to start at the base of the pyramid first. Then escalate to somewhat punitive approaches only reluctantly and only when dialogue fails." And on the way back: "The pyramid is firm yet forgiving in its demands for compliance." In the course, `C.LEVELS` holds the six steps, and in Exercise 1, `respond(responses, top)` gives the step at which a regulator stands in each month.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Why start at the base.** Persuasion is cheap, and it treats a firm with respect: "The pyramidal presumption of persuasion gives the cheaper and more respectful option a chance to work first." Most cases end there. A study of 2005 found that in most programs, officials deal with most of the violations they detect at the bottom of the pyramid, and Braithwaite argues that "the display of the pyramid itself channels the rational actor down to the base of the pyramid." A firm that knows heavier steps wait above gives in early, as long as some step costs it more than breaking the rule gains. So the top must be heavy. In the words of Colin Scott, "a regulator with the capacity to escalate to more stringent sanctions will be better able to 'speak softly'". In the course, `C.SANCTIONS` holds what each step costs a firm, made up, and in Exercise 2, `escalate(gain, sanctions)` gives the step at which a firm gives in, or `None` when no step makes it give in.
        """),
        mo.md(r"""
        **Captured regulators.** The closeness that lets a regulator persuade has a price. Ayres and Braithwaite wrote in 1991: "The features of regulatory encounters that foster the evolution of cooperation often also encourage the evolution of capture and corruption." Twenty years before, the economist George Stigler had put it bluntly: "A central thesis of this paper is that, as a rule, regulation is acquired by the industry and is designed and operated primarily for its benefit." **Regulatory capture** is when a regulator ends up serving the interests of the companies it should supervise, for example because it depends on their expertise or because staff move back and forth between them. It needs no bribe: "capture is achieved as the lobbying causes the regulators to care about different things." AI brings the worry back. At a hearing in the US Senate on 16 May 2023, Sam Altman of OpenAI proposed a new agency that would license AI work above a certain scale, and Gary Marcus, a witness at the same hearing, warned: "The other obvious peril is regulatory capture." In the course, `C.FIRMS` and `C.PUBLIC` hold what four made-up rules are worth to the firms and to the public, and in Exercise 3, `choose(firms, public, weight)` gives the rule a regulator picks when a euro for the firms counts `weight` times.
        """),
        mo.md(r"""
        **Regulatory markets.** Gillian Hadfield and Jack Clark propose a third way, first in a preprint of December 2019 and in a law journal in 2026: "regulatory markets, in which governments require the targets of regulation to purchase regulatory services from a government-licensed private regulator." **Regulatory markets** are a proposal of Gillian Hadfield and Jack Clark in which a government sets the outcomes that regulation must reach and licenses private regulators, and each company that is regulated must buy its regulation from one of those licensed regulators. "Governments license and audit private regulators, evaluating their regulatory services against the required outcomes", and firms keep a choice: "Targets must choose a regulator, but they have the capacity to choose, and switch, regulators." The authors name the risk themselves: "This creates a risk that private regulators, which are trying to sell their services to AI companies, will collaborate with those companies to cheat on government goals." Their answer is a pyramid one level up: "Regulators that fail to pass the tests set by governments would risk having their licenses suspended, conditioned, or revoked." Exercise 4 asks which way such a market pulls a private regulator.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **responsive regulation** | rih-SPON-siv reg-yuh-LAY-shun | an approach to enforcement in which a regulator starts with persuasion, moves up a pyramid of heavier sanctions only while a firm keeps breaking the rules, and moves back down once the firm cooperates | `respond(responses, top)` |
        | **regulatory capture** | REG-yuh-luh-tor-ee KAP-cher | when a regulator ends up serving the interests of the companies it should supervise, for example because it depends on their expertise or because staff move back and forth between them | `weight` |
        | **regulatory markets** | REG-yuh-luh-tor-ee MAR-kits | a proposal of Gillian Hadfield and Jack Clark in which a government sets the outcomes that regulation must reach and licenses private regulators, and each company that is regulated must buy its regulation from one of those licensed regulators | |
        """),
        L.watch_out("In regulatory markets, the market is a market for the service of regulating, in which private regulators compete for firms. With Lessig, the market was one of the four forces, steering by price. The word is the same; the role differs."),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 2 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. The regulator, the firms, the months, the costs of the steps, the gains, the rules and what they are worth are made up by the course; a real firm weighs more than money, and Braithwaite stresses that each field needs a pyramid of its own."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To look at how a rule is enforced, and for whom:

    1. List the steps a regulator can take, from persuasion at the base to the heaviest sanction at the top.
    2. Start at the base, go one step up only while a firm refuses, and one step down once it cooperates.
    3. Check that the top is heavy enough: a firm that gains more than any step costs it will not give in to a threat.
    4. Ask whom the regulator listens to, and who checks the regulator: the public, other groups, or a government that licenses it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.LEVELS` holds the six steps of the course's pyramid, from the base up, `C.SANCTIONS` what each step costs a firm each year, and `C.GAINS` what breaking the rule is worth each year to five made-up firms, A to E, both in thousands of euros. Run the cell.
    """)
    return


@app.cell
def example_pyramid():
    print(C.LEVELS)
    print(C.SANCTIONS)
    print(C.GAINS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Firm C gains 30 thousand euros a year by breaking the rule. Persuasion costs it 0 and the warning letter 5, both less than 30, so the regulator goes up; the civil penalty costs 50, more than 30, so firm C gives in at step 2, the civil penalty. Firm B gains 5, and the warning letter costs exactly 5: breaking the rule then gains it nothing, so firm B gives in there. Firm E gains 20000, more than even the 10000 of the top step, so no step makes it give in. In Exercise 1, you take a regulator up and down the steps, in Exercise 2, you find the step at which each firm gives in, and in Exercise 3, you see which rule a regulator picks when the firms count more.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Up and down the pyramid

        `respond(responses, top)` gives the step at which the regulator stands in each month, as a list of numbers: 0 is persuasion, the base, and `top` is the highest step, like `C.TOP`. `responses` is the list of what the firm does each month, `"cooperate"` or `"refuse"`, like `C.RESPONSES`. `level` is the step the regulator stands at now; the loop goes through the months with `for response in responses:`, and `levels.append(level)` writes down the step of each month in the list `levels`. The `elif` line already takes the regulator one step down when the firm cooperates, as long as it is above the base. Replace the `...` with the condition for one step up: the firm refuses, and the regulator is still below the top.

        The check calls `respond(["refuse", "refuse", "cooperate"], 5)`, which should give `[0, 1, 2]`. Then `respond(["cooperate", "refuse"], 5)`, which should give `[0, 0]`, and `respond(["refuse", "cooperate", "cooperate"], 5)`, which should give `[0, 1, 0]`. Then more cases, with firms that reach the top among them.
        """),
        L.task("Take the regulator one step up when the firm refuses and the top is not reached yet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=11)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`response` is what the firm does this month, `\"cooperate\"` or `\"refuse\"`; `level` is the step the regulator stands at, and `top` the highest step. Which two conditions must both hold, joined with `and`, before the regulator goes one step up?",
            "Check by hand with `respond([\"refuse\", \"refuse\", \"refuse\"], 1)`: the regulator starts at 0 and goes up to 1 after the first refusal; 1 is the top, so it stays there. So the check expects `[0, 1, 1]`.",
            "`        if ___ == \"refuse\" and ___ < ___:`",
        ],
        why="`response == \"refuse\" and level < top` takes the regulator one step up only while there is a step above it. In the cases that the check shows first, no firm reaches the top, so `response == \"refuse\"` alone only shows up as wrong in the other cases, such as firm Y, which refuses every month.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_escalate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where a firm gives in

        `escalate(gain, sanctions)` gives the step at which a firm that weighs only money gives in, or `None` when no step makes it give in. `gain` is what breaking the rule is worth to the firm each year, and `sanctions` is the list of what each step costs it, both in thousands of euros, like `C.SANCTIONS`; `sanctions[level]` is what step `level` costs. The firm gives in at the first step that costs it at least as much as it gains. The `while` loop takes the regulator one step up, with `level = level + 1`, as long as its condition is `True`: as long as there is a step left, and that step costs the firm less than it gains. If `level` ends up at `len(sanctions)`, one past the top, the function gives `None`. Python reads a condition with `and` from left to right and stops at the first part that is `False`, so put `level < len(sanctions)` first: then `sanctions[level]` is only looked up while there is still a step. Replace the `...` with that condition.

        The check calls `escalate(5, [0, 2, 10])`, which should give `2`. Then `escalate(1, [0, 2, 10])`, which should give `1`, and `escalate(50, [0, 10, 20])`, which should give `None`. Then more cases, with the five firms of the course and steps that cost exactly what a firm gains among them.
        """),
        L.task("Go one step up while there is a step left and it costs the firm less than it gains."),
    ])
    return


@app.cell(hide_code=True)
def exercise_escalate():
    box_escalate = L.code_box("escalate", lines=8)
    box_escalate
    return (box_escalate,)


@app.cell(hide_code=True)
def check_escalate(box_escalate):
    result_escalate = L.check("escalate", box_escalate.value)
    result_escalate
    return (result_escalate,)


@app.cell(hide_code=True)
def hints_escalate():
    L.hints(
        "escalate",
        [
            "`level` is the step the regulator stands at, `sanctions[level]` what that step costs the firm, `gain` what breaking the rule is worth to it, and `len(sanctions)` the number of steps. Which two conditions must both hold, joined with `and`, for the regulator to go one step higher?",
            "Check by hand with `escalate(10, [0, 10, 100])`: persuasion costs the firm 0, less than the 10 it gains, so the regulator goes up; the warning letter costs 10, as much as the firm gains, so the firm gives in there. So the check expects `1`.",
            "`    while ___ < len(___) and ___[___] < ___:`",
        ],
        why="`level < len(sanctions) and sanctions[level] < gain` goes on only while there is a step left that costs the firm less than it gains. In the cases that the check shows first, no step costs exactly what the firm gains, so `<=` instead of `<` only shows up as wrong in the other cases, such as firm B, for which the warning letter costs as much as breaking the rule gains.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A regulator that cares about different things

        `choose(firms, public, weight)` gives the rule that a regulator picks. `firms` is a dictionary with rules as keys and what each rule is worth to the firms as values, like `C.FIRMS`, and `public` holds what each rule is worth to the public, like `C.PUBLIC`, in millions of euros a year. `weight` is how much a euro for the firms counts for the regulator: at 1, the firms and the public count the same; above 1, the firms count more. The loop goes through the rules with `for name in firms:`, `score` is what the rule `name` is worth to the regulator, and `best` and `best_score` keep the rule with the highest score so far. Replace the `...` with the score: the weight times what the rule is worth to the firms, plus what it is worth to the public.

        The check calls `choose({"strict": 1, "light": 5}, {"strict": 8, "light": 2}, 1)`, which should give `"strict"`. Then `choose({"strict": 2, "audits": 3, "none": 9}, {"strict": 4, "audits": 6, "none": 1}, 1)`, which should give `"none"`, and `choose({"audits": 5}, {"audits": 5}, 1)`, which should give `"audits"`. Then more cases, with the four rules of the course and other weights among them.
        """),
        L.task("Make the score the weight times the worth for the firms, plus the worth for the public."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=10)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "`score` is what the rule `name` is worth to the regulator, `weight` how much the firms count, `firms[name]` what the rule is worth to the firms, and `public[name]` what it is worth to the public. How do you combine the three into one score?",
            "Check by hand with `choose({\"strict\": 1, \"light\": 4}, {\"strict\": 6, \"light\": 2}, 2)`: at a weight of 2, the strict rule scores 2 × 1 + 6 = 8, and the light rule 2 × 4 + 2 = 10. So the check expects `\"light\"`.",
            "`        score = ___ * ___[___] + ___[___]`",
        ],
        why="`weight * firms[name] + public[name]` counts each euro for the firms `weight` times and each euro for the public once. In the cases that the check shows first, the weight is 1, so leaving out `weight` only shows up as wrong in the other cases, such as the four rules of the course at a weight of 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_markets():
    mo.md(r"""
    ### Exercise 4. Who checks the regulators

    Use the pictures of your `respond`, `escalate` and `choose`.
    """)
    return


@app.cell(hide_code=True)
def choice_markets_cell():
    choice_markets = L.choice(
        "markets",
        question="In a regulatory market, a private regulator earns its money from the AI firms it oversees, and each firm may switch to another regulator. Which way could that pull the regulator, and what holds it back?",
        options={
            "strict": "Toward stricter checks, since firms prefer a strict regulator",
            "honest": "Nowhere: the market keeps every regulator honest",
            "right": "Toward milder checks, held back by a government that can take its license away",
            "price": "Toward higher prices only, since the government sets the outcomes, so the checks themselves can never get weaker, whatever the regulator does",
        },
        correct="right",
        why={
            "right": "Right: a regulator that firms can leave feels a pull toward the firms, the risk that Hadfield and Clark name themselves, and a government that tests the regulators, and can suspend or revoke their licenses, pulls the other way. It is a pyramid one level up, with the same danger of capture. Who should check that the government keeps testing?",
            "strict": "A firm that pays for its own checks gains little from a strict regulator, and it may switch to a milder one. Which way does that pull?",
            "honest": "Hadfield and Clark do not trust the market alone: the government licenses and audits the regulators. Why would that be needed?",
            "price": "The government sets the outcomes, but someone must check that a regulator really reaches them, and a regulator paid by the firms may look away. What holds it back?",
        },
    )
    choice_markets
    return (choice_markets,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Code is law: four ways to steer behavior](/course/open/law-code-is-law?lang=en), law was one of four forces; here you saw how a regulator enforces it, and how a regulator can drift toward the firms it oversees. In [Repeating until something happens: while](/course/open/py-while?lang=en), a `while` loop went on until its condition was `False`; in your `escalate`, it climbs the pyramid until a step works. By your `respond`, firm X takes the regulator up to the license suspension and back down to the warning letter, and firm Y reaches the top and stays there. By your `escalate`, firm C gives in at the civil penalty and firm E at no step. By your `choose`, a regulator that weighs both sides the same picks `audits`, and at a weight of 2, `none`. In *The AI Act: from proposal to timeline*, you follow how the EU's law on AI grew from a strategy and a proposal into a law that applies in steps.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_markets, result_choose, result_escalate, result_respond):
    L.wrap_up(result_respond, result_escalate, result_choose, choice_markets)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
