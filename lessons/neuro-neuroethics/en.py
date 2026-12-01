# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-neuroethics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-neuroethics", "en")
    C = L.checks   # used and verdict, the made-up users and uses of brain data, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Reading the brain: brain-computer interfaces](/course/open/neuro-bci?lang=en) and [What is privacy?](/course/open/rai-what-is-privacy?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bci():
    quick_bci = L.choice(
        "quick-bci",
        question="A P300 speller flashes the rows and columns of a grid of letters. What does it read from the EEG?",
        options={
            "thoughts": "The word someone is thinking of",
            "right": "Which flash got a response, about 300 ms later",
            "where": "The spot in the brain where each letter is kept",
            "every": "Any letter from any person at once, without training or repeated flashes, since the P300 looks the same in everyone",
        },
        correct="right",
        why={
            "right": "Right: a P300 speller reads one small signal, the response to the flash of the letter someone attends to. Brain data can still say more than that, and this lesson starts there.",
            "thoughts": "A speller reads no words from the brain: it only finds which flash got a response. What does it pick up? See [Reading the brain: brain-computer interfaces](/course/open/neuro-bci?lang=en).",
            "where": "The brain keeps no letters at a spot for the speller to find. What does it pick up after each flash? See [Reading the brain: brain-computer interfaces](/course/open/neuro-bci?lang=en).",
            "every": "The P300 is small and buried in noise, so a speller needs repeated flashes and an average. What does it pick up after each flash? See [Reading the brain: brain-computer interfaces](/course/open/neuro-bci?lang=en).",
        },
    )
    quick_bci
    return (quick_bci,)


@app.cell(hide_code=True)
def quick_check_flow():
    quick_flow = L.choice(
        "quick-flow",
        question="A meditation app passes the EEG data of its users to an insurer, which uses it to set premiums. The users agreed to this in the terms of the app. Which view of privacy still sees a problem?",
        options={
            "secret": "Secrecy: the data was hidden first",
            "control": "Control: the users had no say",
            "right": "Flow: it does not fit its context",
            "none": "None of them, since data that people agreed to share stops being private in all three views",
        },
        correct="right",
        why={
            "right": "Right: EEG data from a meditation app fits the context of that app, not the setting of a premium, and a tick in the terms does not settle that by itself.",
            "secret": "The data was not hidden: the users shared it with the app, and once information is shared, secrecy sees no problem. Which view looks at where the data goes next? See [What is privacy?](/course/open/rai-what-is-privacy?lang=en).",
            "control": "The users did have a say, at least on paper: they agreed in the terms. Which view looks at whether a flow fits its context? See [What is privacy?](/course/open/rai-what-is-privacy?lang=en).",
            "none": "One of the three views still sees a problem after consent: it asks whether a flow fits its context. Which one? See [What is privacy?](/course/open/rai-what-is-privacy?lang=en).",
        },
    )
    quick_flow
    return (quick_flow,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A speller reads one small signal from the EEG, but brain data can say more than that. Headsets for sleep, meditation and focus are for sale, and what they record can be kept, sold and decoded later, for purposes nobody asked about. So who may record, keep and decode brain data? In this lesson, you write two small rules in Python: one that says whose brain data an app may use under opt-in and under opt-out, and one that weighs a use of brain data against a few rules.

    **An everyday example.** A diary on a desk is private, even without a lock: reading it without asking crosses a line. A headset that records the brain is a diary that writes itself, with things you never chose to write down. Who should be allowed to read it?
    """)
    return


@app.cell(hide_code=True)
def predict_default():
    guess_default = L.guess(
        "default",
        question="A made-up headset app has 100 users. It asks whether it may use their brain data for research: 20 say yes, 10 say no, and 70 never answer. Under opt-in, the app may use the data of the 20 who said yes. Under opt-out, how many? Answer before you read on.",
        options={
            "same": "20, the same: only a yes counts",
            "few": "10, the ones who answered no",
            "right": "90: everyone except the 10 who said no",
            "all": "100, since under opt-out the app may use the data of every user, the ones who said no included",
        },
        reveal="**90.** Under opt-out, silence counts as a yes: only the 10 who said no stay out. The 70 who never answered make the difference between 20 and 90, so the default decides about most of the data. In Exercise 1, you write that rule.",
    )
    guess_default
    return (guess_default,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What brain data can say.** In 2012, Ivan Martinovic and others put consumer EEG headsets to the test, devices that "are available for a few hundred dollars". "The captured EEG signal could reveal the user's private information about, e.g., bank cards, PIN numbers, area of living, the knowledge of the known persons." The effect was modest: the uncertainty about such secrets dropped "by approximately 15 % - 40 % compared to random guessing attacks." In 2023, Jerry Tang and others turned fMRI recordings into the gist of the stories a person heard, after training on 16 hours of spoken stories from that same person. UNESCO puts the worry like this: "This highly sensitive data can reveal thoughts, emotions, and reactions, and may be shared without consent."

        **New rights for the mind.** In 2017, the bioethicists Marcello Ienca and Roberto Andorno asked whether the human rights we have are enough for neurotechnology, and proposed four new ones: "the right to cognitive liberty, the right to mental privacy, the right to mental integrity, and the right to psychological continuity." In a blog post, Ienca explains the second: "A right to mental privacy would protect individuals against the unconsented intrusion by third parties into their brain data as well as against the unauthorized collection of those data." That is **mental privacy**: protection of a person's brain data, and of what it can reveal about the mind, against access, collection or use by others without that person's consent. Rights like these are called **neurorights**: proposed human rights that protect the brain and the mind against misuse of neurotechnology, such as the rights to mental privacy, mental integrity and cognitive liberty. The NeuroRights Foundation campaigns for five of them, starting with Mental Privacy: "Individuals must have the ability to keep data about their mental activity protected from unwanted disclosure."

        **Opt in or opt out.** In the same year, Rafael Yuste, Sara Goering and others, the Morningside Group, named four priorities for neurotechnology and AI: "privacy and consent; agency and identity; augmentation; and bias." On the first, they wrote: "For all neural data, the ability to opt out of sharing should be the default choice, and assiduously protected." So "Individuals would need to explicitly opt in to share neural data from any device." Under opt-in, data stays out unless the person says yes. Under opt-out, data comes in unless the person says no, so silence counts as a yes. And on selling: "we propose that the sale, commercial transfer and use of neural data be strictly regulated."

        **Laws.** In October 2021, Chile added a paragraph to article 19 of its constitution: the law "must especially protect brain activity, as well as the information from it", in an English translation by Michael Russo. In August 2023, the Supreme Court of Chile ordered the company Emotiv to delete the data it had stored from the Insight headset of the person who complained, and the health regulator and customs to assess the device. In April 2024, Colorado counted neural data, as part of biological data used to identify someone, among the sensitive data of its privacy law, and that law says: "A controller shall not process a consumer's sensitive data without first obtaining the consumer's consent". That is opt-in. In September 2024, California added neural data to the sensitive personal information of its consumer privacy law, with a right to limit: "A consumer shall have the right, at any time, to direct a business that collects sensitive personal information about the consumer to limit its use of the consumer's sensitive personal information." That is closer to opt-out.

        **Between countries.** In December 2019, the OECD countries agreed on nine principles for responsible innovation in neurotechnology; the seventh reads: "Safeguard personal brain data and other information gained through neurotechnology." In November 2025, the member states of UNESCO adopted a Recommendation on the Ethics of Neurotechnology, which "insists on the need for explicit consent and full transparency." A recommendation does not bind a country the way a law does.

        The picture puts these steps on a line:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Above the line: the proposals of 2017, the constitution of Chile in 2021 and the two state laws of 2024. Below it: the principles of the OECD in 2019, the court in Chile in 2023 and the recommendation of UNESCO in 2025.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **neurorights** | NOOR-oh-ryts | proposed human rights that protect the brain and the mind against misuse of neurotechnology, such as the rights to mental privacy, mental integrity and cognitive liberty | `verdict(answer, sold)` |
        | **mental privacy** | MEN-tul PRY-vuh-see | protection of a person's brain data, and of what it can reveal about the mind, against access, collection or use by others without that person's consent | `used(answer, rule)` |
        """),
        L.watch_out("This lesson is not legal advice. Laws on neural data differ per country and per state, and they change; what it says about them holds as of December 2026."),
        L.watch_out("The 100 users of Exercise 1 and the rules of Exercise 2 are made up by the course, after the proposals and laws above; no law has exactly these rules."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To weigh a use of brain data against three rules, made up by the course after the proposals and laws above:

    1. If the data is sold, the use is not allowed, whatever the person said.
    2. If the person said no, the use is not allowed.
    3. If the person said yes, the use is allowed.
    4. If the person never answered, the use needs consent first.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.vstack([
        mo.md(r"""
        ### Worked example

        The answers of five made-up users: `"yes"`, `"no"`, or `""`, an empty text, for someone who never answered. The loop prints, for each answer, whether it is a yes and whether it is a no. Run the cell.
        """),
    ])
    return


@app.cell
def example_answers():
    answers = ["yes", "", "", "no", "yes"]

    for answer in answers:
        print(answer == "yes", answer == "no")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A user who never answered gives `False` twice: not a yes, and not a no. Under opt-in, only a yes lets the data in, so that user stays out. Under opt-out, only a no keeps the data out, so that user is in. In Exercise 1, you write the rule for opt-out. In Exercise 2, you write rules 1 and 2 of the recipe as one test.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_used():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Opt in or opt out

        `used(answer, rule)` says whether an app may use someone's brain data. `answer` is what the person said: `"yes"`, `"no"`, or `""` for someone who never answered. `rule` is `"opt-in"` or `"opt-out"`. Under opt-in, the function gives `answer == "yes"`: only a yes lets the data in. The last line is for opt-out: it should give `True` for everyone except the people who said no. Replace the `...`.

        The check calls `used("yes", "opt-out")`, which should give `True`. Then `used("no", "opt-out")`, which should give `False`, and `used("yes", "opt-in")`, which should give `True`. Then people who never answered.
        """),
        L.task("Let the data in under opt-out, unless the person said no."),
    ])
    return


@app.cell(hide_code=True)
def exercise_used():
    box_used = L.code_box("used", lines=5)
    box_used
    return (box_used,)


@app.cell(hide_code=True)
def check_used(box_used):
    result_used = L.check("used", box_used.value)
    result_used
    return (result_used,)


@app.cell(hide_code=True)
def hints_used():
    L.hints(
        "used",
        [
            "`answer` holds what the person said: `\"yes\"`, `\"no\"` or `\"\"`. Under opt-out, only one of those three keeps the data out. `==` asks whether two values are the same, and `!=` asks whether they differ.",
            "Check by hand with `used(\"\", \"opt-out\")`, a person who never answered. Under opt-out, silence counts as a yes, so the check expects `True`. And `used(\"no\", \"opt-out\")` should give `False`.",
            "`    return ___`",
        ],
        why="`answer != \"no\"` is `True` for a yes and for silence, and `False` only for a no. That is opt-out: the data comes in unless the person says no.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verdict():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Three rules for brain data

        `verdict(answer, sold)` weighs a use of brain data against the recipe. `answer` is `"yes"`, `"no"` or `""`, as in Exercise 1, and `sold` is `True` when the data is sold. The first `if` should be `True` in the cases of rules 1 and 2: the data is sold, or the person said no. Then the function gives `"not allowed"`. Otherwise, it gives `"allowed"` after a yes, and `"needs consent"` when the person never answered. Replace the `...`.

        The check calls `verdict("yes", False)`, which should give `"allowed"`. Then `verdict("no", False)`, which should give `"not allowed"`, and `verdict("yes", True)`, which should give `"not allowed"` as well. Then people who never answered.
        """),
        L.task("Stop every sale, and every use after a no."),
    ])
    return


@app.cell(hide_code=True)
def exercise_verdict():
    box_verdict = L.code_box("verdict", lines=7)
    box_verdict
    return (box_verdict,)


@app.cell(hide_code=True)
def check_verdict(box_verdict):
    result_verdict = L.check("verdict", box_verdict.value)
    result_verdict
    return (result_verdict,)


@app.cell(hide_code=True)
def hints_verdict():
    L.hints(
        "verdict",
        [
            "`sold` is already `True` or `False`, so it can stand in a test by itself. `answer` holds what the person said, and `==` compares it with a text. `or` joins two tests: the whole is `True` when at least one of them is `True`.",
            "Check by hand with `verdict(\"yes\", True)`: the person said yes, but the data is sold, so rule 1 stops it, and the check expects `\"not allowed\"`. With `verdict(\"\", False)`, nothing is sold and nobody said no, so the first test should be `False`, and the function ends at `\"needs consent\"`.",
            "`    if ___:`",
        ],
        why="`sold or answer == \"no\"` is `True` for every sale and for every no. Only after that test does the function look at a yes or at silence.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Read anyone's brain?

    Use what you know about mental privacy.
    """)
    return


@app.cell(hide_code=True)
def choice_which_anyone():
    choice_which = L.choice(
        "which",
        question="In 2023, Jerry Tang and others turned fMRI recordings into the gist of the stories a person heard. Could the same model read the brain of a passer-by, without asking?",
        options={
            "yes": "Yes: once trained, it works on any brain",
            "never": "No: fMRI cannot measure the brain",
            "right": "No: it needed hours of training on that same person, and that person's cooperation",
            "near": "Yes, as long as the passer-by stands close enough to the scanner for the signal to reach it through the air",
        },
        correct="right",
        why={
            "right": "Right: in the words of the study, \"subject cooperation is required both to train and to apply the decoder.\" The authors add that later methods might get around this, and call for rules that protect mental privacy. Which rule of this lesson would you want for such a model?",
            "yes": "Each brain is a little different: a model trained on the recordings of one person barely beat chance on another. What did it need from the person it reads?",
            "never": "fMRI does measure the brain: it follows the blood flow, seconds after the activity. What did the model need to work for one person?",
            "near": "fMRI works only while the person lies still inside a large scanner. What else did the model need from that person?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Reading the brain: brain-computer interfaces](/course/open/neuro-bci?lang=en), a speller read one small signal from the EEG; here, you asked who may record, keep and decode such data. In [What is privacy?](/course/open/rai-what-is-privacy?lang=en), three views weighed a flow of data, and consent did not settle every case; mental privacy asks the same questions about the brain. In *Human and AI as a team: from symbiosis to hybrid intelligence*, you turn from the brain to how people and AI work together.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_used, result_verdict):
    L.wrap_up(result_used, result_verdict, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
