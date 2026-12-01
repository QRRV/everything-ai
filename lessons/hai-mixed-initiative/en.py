# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-mixed-initiative. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-mixed-initiative", "en")
    C = L.checks   # expected and mode, the made-up options, persons and emails, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en) and [Expected value and variance](/course/open/prob-expectation?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_place():
    quick_place = L.choice(
        "quick-place",
        question="A system brakes a car in half a second. A person needs 3 seconds to judge that decision, and 1.5 seconds to notice it and stop it. Where can the person stand?",
        options={
            "in": "In the loop, if the person hurries",
            "on": "On the loop, since the person can watch the car",
            "right": "Out of the loop, so other safeguards are needed",
            "wait": "In the loop, since the system can always wait for the person to approve",
        },
        correct="right",
        why={
            "right": "Right: half a second leaves no time to judge or to stop, so the person is out of the loop, and limits set in advance have to do the work. In this lesson, the person and the system both take the initiative: when should a system act by itself, and when should it ask first?",
            "in": "Hurrying does not make time: 3 seconds to judge do not fit into half a second. Is there time to stop the decision? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
            "on": "Watching is not enough: a person on the loop has to notice the decision and stop it before it takes effect. Do 1.5 seconds fit into half a second? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
            "wait": "Emergency braking cannot wait: the decision takes effect in half a second. Which place fits a decision that leaves a person no time? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
        },
    )
    quick_place
    return (quick_place,)


@app.cell(hide_code=True)
def quick_check_expect():
    quick_expect = L.choice(
        "quick-expect",
        question="A raffle ticket wins 10 euros with a chance of 0.2, and nothing otherwise. What is its expected value?",
        options={
            "ten": "10 euros",
            "right": "2 euros, from 0.2 × 10 + 0.8 × 0",
            "half": "5 euros, halfway between nothing and 10 euros, the two outcomes",
            "small": "0.2 euros",
        },
        correct="right",
        why={
            "right": "Right: each outcome counts with its chance, and together they give 2 euros. In this lesson, a system weighs its options the same way, with the chance that you want its help. How sure should a system be before it acts?",
            "ten": "10 euros is what the ticket gives when it wins, and that happens with a chance of 0.2. What does it give on average? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "half": "The halfway point counts both outcomes as equally likely, while winning has a chance of 0.2. How much does each outcome count? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
            "small": "0.2 is the chance of winning, not the money. What do you multiply it by? See [Expected value and variance](/course/open/prob-expectation?lang=en).",
        },
    )
    quick_expect
    return (quick_expect,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A helper in your email program reads "Meet on Tuesday at 3?" and could put the meeting in your calendar. Should it do that by itself, ask you first, or stay quiet? A helper that acts too often fills your calendar with appointments you never wanted. One that asks about everything interrupts you all day, and one that never does anything is of no use. In [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en), you chose where a person stands for each kind of decision. Here, the person and the system can both start an action, and the system chooses, case by case, whether to act, to ask or to wait. It does so with an expected value, as in [Expected value and variance](/course/open/prob-expectation?lang=en).

    **An everyday example.** A new colleague at the front desk takes a phone message. When it is clearly for you, the colleague puts it on your desk. When it might be, the colleague asks you first. When it is surely for someone else, the colleague does not bother you. A good colleague learns which messages you want, and you can say: "From now on, just put those on my desk."
    """)
    return


@app.cell(hide_code=True)
def predict_ask():
    guess_ask = L.guess(
        "ask",
        question="A helper is 60% sure that you want an appointment from an email. An appointment you did not want is the worst outcome, and a question you did not need is a small bother. What should the helper do? Answer before you read on.",
        options={
            "act": "Add the appointment, since 60% is more than half",
            "nothing": "Do nothing, since 40% doubt is too much",
            "right": "Ask you first, and wait for your answer",
            "tell": "Add it, and tell you afterward",
        },
        reveal="**Ask you first.** With the values of this lesson, asking is worth 0.72 on average, doing nothing 0.64, and acting 0.6. More than half is not enough to act when a wrong action costs much more than a question. Where the helper is unsure, a question is worth the most.",
    )
    guess_ask
    return (guess_ask,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Both can start.** In many programs, only the person starts an action: you click, and the program does it. A system that acts by itself, such as a helper that fills in your calendar, starts actions too. **Mixed-initiative interaction** is interaction in which both the person and the AI system can take the lead, for example by asking a question or proposing the next step, depending on who knows best at that moment. Eric Horvitz (1999) wrote down principles for interfaces "where we assume that intelligent services and users may often collaborate efficiently to achieve the user's goals". Among them are "Considering uncertainty about a user's goals.", "Employing dialog to resolve key uncertainties." and "Allowing efficient direct invocation and termination.": the person can call the helper, and stop it, at any moment.
        """),
        mo.md(r"""
        **A helper for the calendar.** Horvitz describes LookOut, a helper on top of Microsoft Outlook that "attempts to assist users with reviewing their calendar and with composing appointments". It reads an email and estimates p, the chance that you want to make an appointment from it, with a model trained on "approximately 1000 messages". "Depending on the inferred probability—and on an assessment of the expected costs and benefits of action", it does nothing, asks you, or acts.
        """),
        mo.md(r"""
        **Act, ask or do nothing.** Each option is worth something when you want the appointment, and something else when you do not. In this lesson, the values lie on a scale from 0 to 1, as in the paper of Horvitz. Acting is worth 1 when you want the appointment and 0 when you do not. Asking is worth 0.8 and 0.6, since a question costs a little time. Doing nothing is worth 0.4 and 1. As in [Expected value and variance](/course/open/prob-expectation?lang=en), the expected value of an option weighs each value with its chance: p times the first value, plus 1 − p times the second. The helper takes the option with the highest expected value. Horvitz notes that a question you did not need usually costs less than an action you did not want, so asking wins where the helper is unsure.
        """),
        mo.md(r"""
        **Thresholds.** Where two options have the same expected value, the choice tips over: "At this threshold probability, referred to as p*, the expected value of action and inaction are equal." With the values of this lesson, doing nothing and asking are equal at p = 0.5, and asking and acting at p = 0.75. A helper that never asks would act from p = 0.625 on. Timing counts too: "Automated activity occurring before a user is ready or open for the service can be distracting."
        """),
        mo.md(r"""
        **Adjustable autonomy.** Paul Scerri, David Pynadath and Milind Tambe (2002) studied assistants called Friday, which could move a meeting when their person ran late and order meals, and which were in use "for over six months". A Friday could decide by itself, or hand the decision to its person: "With AA, an entity need not make all decisions autonomously." AA stands for **adjustable autonomy**, a setup in which how much an AI system may do by itself can change, set by the person or by the situation, such as a system that leaves a decision to a person and decides by itself again when no answer comes. Handing a decision over has its own risk: "a user may fail to respond." Deciding alone can go wrong as well: one Friday "delayed a meeting almost 50 times, each time by 5 minutes."
        """),
        mo.md(r"""
        **The person sets the thresholds.** In a helper like LookOut, adjustable autonomy can be as simple as two numbers that the person sets: from which p the helper may ask, and from which p it may act by itself. A careful person sets them high, and gets more questions and fewer surprises; a bold person sets them low. Horvitz adds "Continuing to learn by observing.": the helper can improve its estimate of p by watching which suggestions the person accepts.

        The picture shows the three options along p.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Below 0.5, the helper stays quiet; from 0.5 to 0.75, it asks first; from 0.75 on, it adds the appointment itself. The person can move both thresholds.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **mixed-initiative interaction** | MIKST in-ISH-uh-tiv in-ter-AK-shun | interaction in which both the person and the AI system can take the lead, for example by asking a question or proposing the next step, depending on who knows best at that moment | `"ask"` |
        | **adjustable autonomy** | uh-JUST-uh-bul aw-TON-uh-mee | a setup in which how much an AI system may do by itself can change, set by the person or by the situation, such as a system that leaves a decision to a person and decides by itself again when no answer comes | `act_from` |
        """),
        L.watch_out("The values from 0 to 1, the thresholds of the three persons and the 20 emails in the exercises are made up by the course; Horvitz gives no numbers for the thresholds. Real values differ from person to person, and from email to email."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To let a system choose between acting, asking and doing nothing:

    1. Estimate p, the chance that the person wants help, from what the system sees.
    2. Give each option a value from 0 to 1, for when the person wants help and for when the person does not.
    3. Compute the expected value of each option: p times the first value, plus 1 − p times the second.
    4. Take the option with the highest expected value; the thresholds lie where two options are equal.
    5. Let the person move the thresholds, and let the system learn from what the person accepts.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The helper is 60% sure that you want the appointment: `p = 0.6`. Each line computes the expected value of one option, with its two values from The idea: acting, asking and doing nothing. Run the cell.
    """)
    return


@app.cell
def example_ask():
    p = 0.6
    print(p * 1.0 + (1 - p) * 0.0)
    print(p * 0.8 + (1 - p) * 0.6)
    print(p * 0.4 + (1 - p) * 1.0)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Asking wins with 0.72, ahead of doing nothing with 0.64 and acting with 0.6, although the helper is more than half sure. In Exercise 1, you turn these lines into a function for any option: what should it give when `p` is 0 or 1? In Exercise 2, the person sets the thresholds.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The expected value of an option

        `expected(p, wanted, unwanted)` gives the expected value of one option of the helper. `p` is the chance that the person wants help, `wanted` the value of the option when the person wants help, and `unwanted` its value when the person does not. Replace the `...`.

        The check calls `expected(0.5, 1.0, 0.0)`, which should give `0.5`: acting, when the helper is half sure. Then `expected(0.5, 0.8, 0.6)`, which should give `0.7`, and `expected(0.5, 0.4, 1.0)`, which should give `0.7`. Then more cases, with other values of `p`.
        """),
        L.task("Give the expected value of one option, from its two values and the chance `p`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected():
    box_expected = L.code_box("expected", lines=3)
    box_expected
    return (box_expected,)


@app.cell(hide_code=True)
def check_expected(box_expected):
    result_expected = L.check("expected", box_expected.value)
    result_expected
    return (result_expected,)


@app.cell(hide_code=True)
def hints_expected():
    L.hints(
        "expected",
        [
            "`p` is the chance that the person wants help, so `1 - p` is the chance that the person does not. Which value goes with which chance, `wanted` or `unwanted`, and how do you combine the two products?",
            "Check by hand with `expected(0.25, 0.4, 1.0)`: 0.25 × 0.4 + 0.75 × 1.0 = 0.1 + 0.75 = 0.85. So the check expects `0.85`.",
            "`    return ___`",
        ],
        why="`p * wanted + (1 - p) * unwanted` weighs each value with its chance and adds the two. `unwanted + p * (wanted - unwanted)` gives the same. The plain average, `(wanted + unwanted) / 2`, is only right when `p` is 0.5, as in the first cases of the check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_mode():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The person sets the thresholds

        `mode(p, ask_from, act_from)` gives what the helper does with an email: `"act"`, `"ask"` or `"nothing"`. `p` is the chance that the person wants help, and the person sets the two thresholds: `ask_from`, from which the helper may ask, and `act_from`, from which it may act by itself. A `p` of exactly a threshold counts: the helper may act from `act_from` on. The second `if` gives `"ask"`. Replace the `...` in the first `if`.

        The check calls `mode(0.9, 0.5, 0.75)`, which should give `"act"`: with the thresholds of The idea, 0.9 is sure enough to act. Then `mode(0.6, 0.5, 0.75)`, which should give `"ask"`, and `mode(0.3, 0.5, 0.75)`, which should give `"nothing"`. Then the thresholds of other persons, and more cases.
        """),
        L.task("Give the test for a `p` at which the helper may act by itself."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mode():
    box_mode = L.code_box("mode", lines=7)
    box_mode
    return (box_mode,)


@app.cell(hide_code=True)
def check_mode(box_mode):
    result_mode = L.check("mode", box_mode.value)
    result_mode
    return (result_mode,)


@app.cell(hide_code=True)
def hints_mode():
    L.hints(
        "mode",
        [
            "`p` is how sure the helper is, and `act_from` the threshold that this person set for acting. Which comparison of the two is `True` when the helper may act, a `p` of exactly `act_from` included?",
            "Check by hand with `mode(0.9, 0.4, 0.95)`: this careful person lets the helper act only from 0.95 on, and 0.9 is below that, but above 0.4. So the check expects `\"ask\"`.",
            "`    if ___:`",
        ],
        why="`p >= act_from` is `True` when the helper is at least as sure as this person asks for acting. `act_from <= p` gives the same. With `>`, a `p` of exactly `act_from` makes the helper ask instead; with `0.75` in place of `act_from`, the helper ignores the setting of the person.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A plan for a calendar assistant

    Use what you read about Friday, and what the picture of Exercise 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="A calendar assistant asks its person before it moves a meeting, but the person often does not answer in time. Which plan fits best?",
        options={
            "wait": "Keep waiting for an answer, since only the person may decide about the meetings of the person",
            "delay": "Move the meeting back by 5 minutes each time, until the person answers",
            "right": "Wait for a set time, then decide small changes itself, and keep asking about big ones",
            "alone": "Stop asking, and decide everything itself from now on",
        },
        correct="right",
        why={
            "right": "Right: the assistant hands the decision to the person, and takes it back when no answer comes, only for what it can safely decide. That is adjustable autonomy, set by the situation. Which changes would you count as big?",
            "wait": "If nobody answers, the meeting comes closer without a decision, and the others wait as well: \"a user may fail to respond.\" What should happen when time runs out?",
            "delay": "One Friday did this, and \"delayed a meeting almost 50 times, each time by 5 minutes.\" What did the others at that meeting see?",
            "alone": "Deciding alone can go badly wrong: one Friday wrongly canceled a meeting with the division director. Which decisions would you never leave to the assistant alone?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en), a person stood in, on or out of the loop for each kind of decision. In [Expected value and variance](/course/open/prob-expectation?lang=en), you weighed outcomes with their chances. Here, both the person and the system could take the initiative, and the system weighed acting, asking and doing nothing by their expected values. In Exercise 1, asking had the highest expected value from p = 0.5 to 0.75; in Exercise 2, the careful person got 9 questions out of 20 emails, and the bold person 8 actions. Adjustable autonomy lets the person, or the situation, set how much the system may do alone. In *Guidelines for AI products: PAIR and HAX*, you look at what good AI products do, such as making clear what the system can do, and making it easy to correct.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_expected, result_mode):
    L.wrap_up(result_expected, result_mode, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
