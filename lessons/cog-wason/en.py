# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-wason. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-wason", "en")
    C = L.checks   # the course's breaks and effects, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en) and [Making choices: if and else](/course/open/py-if?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_machines():
    quick_machines = L.choice(
        "quick-machines",
        question="If it takes 5 machines 5 minutes to make 5 widgets, how long would it take 100 machines to make 100 widgets?",
        options={
            "hundred": "100 minutes",
            "right": "5 minutes: each machine makes one widget in 5 minutes",
            "twenty": "20 minutes",
            "unknown": "That cannot be worked out without the speed of each machine on its own, which the question leaves out",
        },
        correct="right",
        why={
            "right": "Right: the 100 machines each make one widget in the same 5 minutes. In this lesson, you meet a test of reasoning on which the first answer is wrong for most people too.",
            "hundred": "100 minutes is the answer that comes to mind first, as 10 cents does for the ball. How long does one machine take for one widget? See [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en).",
            "twenty": "100 is 20 times 5, but more machines work at the same time; they do not take longer. How long does each machine work on its widget? See [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en).",
            "unknown": "The question gives the speed: 5 machines make 5 widgets in 5 minutes, so one machine makes one widget in 5 minutes. Does that fact settle it? See [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en).",
        },
    )
    quick_machines
    return (quick_machines,)


@app.cell(hide_code=True)
def quick_check_if():
    quick_if = L.choice(
        "quick-if",
        question="`age = 18`. What does `age > 21` give, and does the block under `if age > 21:` run?",
        options={
            "true": "`True`, and the block runs",
            "right": "`False`, and the block is skipped",
            "error": "An error: an if needs an else",
            "both": "`False`, but the block runs anyway, since Python runs the first line of a block before it looks at the condition",
        },
        correct="right",
        why={
            "right": "Right: 18 > 21 is `False`, so Python skips the block under the `if`. In this lesson, you join two such tests into one with `and`.",
            "true": "18 is not more than 21. What does a comparison give when it does not hold? See [Making choices: if and else](/course/open/py-if?lang=en).",
            "error": "An `if` may stand alone; `else` is only needed for what should happen otherwise. Does the code run without an `else`? See [Making choices: if and else](/course/open/py-if?lang=en).",
            "both": "Python looks at the condition first and runs the block only when it is `True`. What happens when it is `False`? See [Making choices: if and else](/course/open/py-if?lang=en).",
        },
    )
    quick_if
    return (quick_if,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Testing a rule is everyday work: a doctor checks whether a treatment works, a developer checks whether code does what it should, a researcher checks whether a model is as good as claimed. A rule of the form "if this, then that" can only be caught out by a case where "this" holds and "that" does not, and people tend to look for the cases that fit instead. In this lesson, you meet a test with four cards that most people get wrong, see how the content of a rule and what people already believe change the answers, and see that language models show the same pattern. With Python, you write the one test that matters for a rule, and measure how much belief moves a judgment.

    **An everyday example.** A shop claims: "if you buy here, you pay less than online". Finding a customer who bought here and paid little shows nothing new; finding one who bought here and paid more would prove the claim wrong.
    """)
    return


@app.cell(hide_code=True)
def predict_cards():
    guess_cards = L.guess(
        "cards",
        question="Four cards lie on the table, showing A, K, 4 and 7. Each card has a letter on one side and a number on the other. The rule: if a card has a vowel on one side, it has an even number on the other. Which cards must you turn over to find out whether the rule is broken? Answer before you think it through.",
        options={
            "a": "Only the A",
            "a4": "The A and the 4",
            "right": "The A and the 7",
            "all": "All four, since any of them could be the card that breaks the rule",
        },
        reveal="**The A and the 7.** Only a vowel with an odd number breaks the rule. The A could hide an odd number, and the 7 could hide a vowel. Whatever is behind the 4, the rule holds: it says nothing about what goes with an even number. If you chose the 4, you are in large company.",
    )
    guess_cards
    return (guess_cards,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four cards.** In 1966, the psychologist Peter Wason described a task with four cards, each with a letter on one side and a number on the other, under the rule "if there is a vowel on one side of the card, then there is an even number on the other side." One card shows a vowel, one a consonant, one an even number and one an odd number. The task was "to select all those cards, but only those cards, which would have to be turned over in order to discover whether the experimenter was lying". In a report of 1968, Wason writes that nearly all people choose the vowel and 60 to 75 percent the even number, while few choose the odd number. This test is now called the **Wason selection task**.

        **Why the A and the 7.** Write the rule as "if P, then Q": P is a vowel, Q an even number. Only one kind of card breaks it: P together with not-Q, a vowel with an odd number. In Wason's words, "a valid inference depends crucially upon the possibility of meeting the falsifying contingency, P-not-Q". So the A must be turned, since it may hide an odd number, and so must the 7, since it may hide a vowel. The K is not P, so the rule says nothing about it, and behind the 4 any letter fits. In a version with the rule "If there is a D on one side of any card, then there is a 3 on its other side", "In the combined experiments 50 per cent. initially select just P and Q out of the possible 15 combinations of values." Keith Stanovich and Richard West summed up the research in 1998: "Typically, less than 10% of individuals make the correct selections of the A card (P) and 7 card (not-Q)."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Content changes the answer.** The same logic with familiar content is far easier. In the study of Stanovich and West with 294 students, a police officer checks that people who drink beer are over 21 years of age, and the four cards show a beer drinker, a cola drinker, a 22-year-old and an 18-year-old. "The Drinking-age Problem was answered correctly by 85.7% of the sample": the beer drinker and the 18-year-old. The task with letters and numbers was solved by 11.6% of the same students.

        **Belief bias.** What people already believe changes the answers too. In 1983, Jonathan Evans, Julie Barston and Paul Pollard gave people syllogisms, such as: "No addictive things are inexpensive. Some cigarettes are inexpensive. Therefore, some addictive things are not cigarettes." The conclusion is believable, but it does not follow: the premises only allow that some cigarettes are not addictive. In their third experiment, with 32 people, 67% accepted invalid conclusions that were believable, and 6% invalid ones that were unbelievable; of the valid conclusions, 91% accepted the believable ones and 53% the unbelievable ones. Judging an argument by its conclusion instead of by its logic is called **belief bias**. The authors note that "belief bias was more marked on invalid than on valid syllogisms."

        **Mental models.** Philip Johnson-Laird explains reasoning with **mental model theory**: "We construct mental models of each distinct possibility and derive a conclusion from them." In 2010, Johnson-Laird wrote: "The principle of truth postulates that mental models represent what is true and not what is false." Applied to the cards, as a reading of this lesson: the rule calls up the case that makes it true, a vowel with an even number, so the A and the 4 seem to matter, while the case that makes it false, a vowel with an odd number, stays out of the picture, and with it the 7. Wason's own explanation was "a mental set for expecting a relation of truth, correspondence, or match to hold between sentences and states of affairs." For Johnson-Laird, "reasoning is a simulation of the world fleshed out with our knowledge, not a formal rearrangement of the logical skeletons of sentences", and that fits the help a familiar rule gives.

        **Language models.** In 2024, Andrew Lampinen and colleagues gave language models the selection task with realistic rules, arbitrary rules and rules with made-up words, and syllogisms with believable and unbelievable conclusions. Realistic content helped people, and it helped the models Chinchilla, PaLM 2-L and GPT-3.5 as well. In the syllogisms, "the dominant effect is that humans and models tend to say an argument is valid if the conclusion is belief-consistent". A language model learns from text that people wrote, and it picks up their content effects with it.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Wason selection task** | WAY-sun suh-LEK-shun task | a test of reasoning with four cards and a rule 'if P, then Q': you choose the cards to turn over to find out whether the rule is broken; the right choice is P and not-Q, and most people choose P and Q | — |
        | **belief bias** | bih-LEEF BY-us | judging an argument by whether its conclusion is believable, instead of by whether the conclusion follows from the premises | — |
        | **mental model theory** | MEN-tul MOD-ul THEER-ee | the theory that people reason by imagining the possibilities a description allows, one mental model for each, and that the models show what is true and leave out what is false | — |
        | `and` | and | gives `True` when both sides are `True`, and `False` otherwise | `drink in alcohol and age < 21` |
        """),
        L.watch_out("The rule goes one way. \"If a vowel, then an even number\" says nothing about what is behind an even number, so a K behind the 4 is fine. Read the rule as \"a vowel exactly when an even number\", and the 4 seems worth turning."),
        L.watch_out("An unbelievable conclusion can still follow. \"Some cigarettes are not addictive\" is hard to believe, and it does follow from the two premises above. Logic asks only whether a conclusion follows from the premises, not whether it is true of the world."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To test a rule of the form "if P, then Q":

    1. Write the rule as "if P, then Q", and say what P and what Q are.
    2. Name the one case that breaks the rule: P together with not-Q.
    3. For each card, or each case you can check, ask whether its hidden side could complete that case.
    4. Check those: the one that shows P and the one that shows not-Q.
    5. Leave the others: a card that shows Q or not-P keeps the rule whatever is behind it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe for the rule "if a person drinks beer or wine, the person is 21 or older": the one case that breaks it is a drink from the list `alcohol` together with an age under 21. `in` checks whether a value is in a list, as it checks a key in a dictionary. Run the cell.
    """)
    return


@app.cell
def example_rule():
    alcohol = ["beer", "wine"]
    drink = "beer"
    age = 18
    print(drink in alcohol)
    print(age < 21)
    print(drink in alcohol and age < 21)
    age = 22
    print(drink in alcohol and age < 21)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `True` and `True`, so the third line gives `True`: a person of 18 with beer breaks the rule. At 22, the age test gives `False`, and so does the whole line. In Exercise 1, you write the same kind of test for the cards.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_breaks():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The card that breaks the rule

        `breaks(letter, number)` gives back `True` when a card with `letter` on one side and `number` on the other breaks the rule: if a vowel on one side, then an even number on the other. `VOWELS` lists the vowels and `ODD` the odd numbers from 1 to 9. Replace the `...` with the test.

        The check calls `breaks("A", 7)`, which should give `True`, `breaks("A", 4)`, which should give `False`, and `breaks("K", 7)`, which should give `False`. Then other cards. The picture shows, for each card on the table, the two cards it could be, and which of them your `breaks` says break the rule.
        """),
        L.task("Give back True only for a card that breaks the rule."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breaks():
    box_breaks = L.code_box("breaks", lines=7)
    box_breaks
    return (box_breaks,)


@app.cell(hide_code=True)
def check_breaks(box_breaks):
    result_breaks = L.check("breaks", box_breaks.value)
    result_breaks
    return (result_breaks,)


@app.cell(hide_code=True)
def hints_breaks():
    L.hints(
        "breaks",
        [
            "The rule is \"if P, then Q\" with P a vowel and Q an even number. Which two things must both hold for a card to break it? `letter in VOWELS` tests the first side, `number in ODD` the other, and `and` joins two tests.",
            "Check by hand with the three calls: A with 7 is a vowel with an odd number, so it breaks the rule. A with 4 follows it, and the rule says nothing about K.",
            "`    return ___`",
        ],
        why="`letter in VOWELS and number in ODD` is `True` only when the card is P and not-Q, a vowel with an odd number; that is the one case the rule forbids.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effects():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Logic against belief

        `effects(vb, vu, ib, iu)` gives back two effects, in percentage points, from the percentages of people who accepted a conclusion: `vb` valid and believable, `vu` valid and unbelievable, `ib` invalid and believable, and `iu` invalid and unbelievable. `logic` is already there: the average of the two valid ones minus the average of the two invalid ones. Replace the `...` with `belief`, built the same way for the believable ones against the unbelievable ones.

        The check calls `effects(100, 100, 0, 0)`, which should give `[100.0, 0.0]`, and `effects(90, 50, 70, 10)`, which should give `[30.0, 50.0]`. Then other percentages. The picture shows your two effects for the students of Evans and colleagues and for two made-up reasoners.
        """),
        L.task("Give back the effect of belief: believable against unbelievable."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effects():
    box_effects = L.code_box("effects", lines=5)
    box_effects
    return (box_effects,)


@app.cell(hide_code=True)
def check_effects(box_effects):
    result_effects = L.check("effects", box_effects.value)
    result_effects
    return (result_effects,)


@app.cell(hide_code=True)
def hints_effects():
    L.hints(
        "effects",
        [
            "`logic` puts the valid ones, `vb` and `vu`, against the invalid ones, `ib` and `iu`. For `belief`, which two are believable, and which two unbelievable?",
            "Check by hand with the second call: the believable ones are 90 and 70, on average 80; the unbelievable ones 50 and 10, on average 30. 80 minus 30 is 50.",
            "`    belief = ___`",
        ],
        why="`(vb + ib) / 2 - (vu + iu) / 2` puts the average of the believable conclusions against the average of the unbelievable ones, the way `logic` puts valid against invalid.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skydive():
    mo.md(r"""
    ### Exercise 3. A rule with real content

    Lampinen and colleagues gave language models rules about everyday things. Use the recipe on one of them.
    """)
    return


@app.cell(hide_code=True)
def choice_skydive_cell():
    choice_skydive = L.choice(
        "skydive",
        question="The rule: \"If the clients are going skydiving, then they must have a parachute.\" Each card shows on one side what a client is going to do, and on the other what the client has with them. The cards on the table show skydiving, scuba diving, parachute and wetsuit. Which cards must you turn over to check the rule?",
        options={
            "match": "Skydiving and parachute",
            "right": "Skydiving and wetsuit",
            "dive": "Scuba diving and wetsuit",
            "all": "All four, since with real clients any card could hide someone who is in danger",
        },
        correct="right",
        why={
            "right": "Right: skydiving is P and the wetsuit is not-Q; only a client who goes skydiving without a parachute breaks the rule. With content like this, people and several of the models tested chose right more often than with arbitrary rules.",
            "match": "Skydiving and parachute are P and Q, the cards that match the rule. Can the parachute card break the rule, whatever is on its other side?",
            "dive": "Scuba diving is not P, so the rule says nothing about it. Which card on the side of what clients do could break the rule?",
            "all": "A client who goes scuba diving, or who has a parachute, keeps the rule whatever the other side says. Which two cards could hide skydiving without a parachute?",
        },
    )
    choice_skydive
    return (choice_skydive,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Fast and slow: System 1 and System 2](/course/open/cog-two-systems?lang=en), the first answer got through without a check; here, the cards that match the rule come to mind first, and the card that could break it does not. In [Making choices: if and else](/course/open/py-if?lang=en), you tested one condition; with `and`, you tested two at once, the shape of every case that breaks a rule "if P, then Q". In *Losses weigh more: prospect theory*, you see how people choose between gains and the risk of losing what they have.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_skydive, result_breaks, result_effects):
    L.wrap_up(result_breaks, result_effects, choice_skydive)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
