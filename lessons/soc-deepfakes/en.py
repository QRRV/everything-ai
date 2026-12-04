# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-deepfakes. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-deepfakes", "en")
    C = L.checks   # trust, with_labels and tipping, the shares of fakes, the pass rates of Mai and others, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Three questions, about [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en), [Bayes' rule](/course/open/prob-bayes?lang=en) and [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_disorder():
    quick_disorder = L.choice(
        "quick-disorder",
        question="An account makes a fake audio clip of a mayor to hurt the mayor's campaign. A voter believes the clip and shares it to warn friends. Which kind of information disorder is the clip for the voter?",
        options={
            "mal": "Malinformation, since it harms the mayor",
            "dis": "Disinformation",
            "right": "Misinformation: false, and shared without harm meant",
            "info": "Plain information, since the voter believes the clip, and content that its sharer believes counts as genuine for that sharer",
        },
        correct="right",
        why={
            "right": "Right: the clip is false, and the voter means no harm; for the account that made it, the same clip is disinformation. Which of the two questions tells them apart?",
            "mal": "Malinformation is genuine content shared to cause harm, and this clip is false. What is false content shared without harm meant? See [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en).",
            "dis": "For the account that made the clip, yes; the voter believes it and means to warn, not to harm. Which kind is it for the voter? See [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en).",
            "info": "Believing a clip does not make it genuine: the content is still false. Which kind is false content shared in good faith? See [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en).",
        },
    )
    quick_disorder
    return (quick_disorder,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="In Bayes' rule, P(A | B) = P(B | A) · P(A) / P(B). Which part is the prior?",
        options={
            "post": "P(A | B), the belief after the evidence",
            "right": "P(A), how likely A is before you see B",
            "like": "P(B | A)",
            "total": "P(B), since it is the sum of all the ways in which the evidence B can happen, and a sum always comes first",
        },
        correct="right",
        why={
            "right": "Right: the prior is your belief before the evidence, and Bayes' rule turns it into the posterior P(A | B). What could play the part of the prior when a recording reaches you?",
            "post": "P(A | B) is what Bayes' rule gives: the posterior, after the evidence. What comes before it? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "like": "P(B | A) is how likely the evidence is when A holds; it goes into the rule, but it is not the prior. What is your belief before the evidence? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
            "total": "P(B) is the total probability of the evidence, and the rule divides by it; it is not a belief about A. Which part is the belief before the evidence? See [Bayes' rule](/course/open/prob-bayes?lang=en).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def quick_check_transparency():
    quick_transparency = L.choice(
        "quick-transparency",
        question="A campaign team posts a realistic video, made with AI, in which its rival seems to say words the rival never said. What does Article 50(4) of the AI Act ask of the team?",
        options={
            "right": "To disclose that the video was made or changed with AI",
            "none": "Nothing",
            "mark": "Only to keep the provider's machine-readable mark",
            "free": "Nothing, since a campaign is political speech, and Article 50 leaves out every video that is about politics or elections",
        },
        correct="right",
        why={
            "right": "Right: the team is the deployer of a deepfake, and by Article 50(4) it discloses that the content was made or changed with AI. Does a label stop someone who wants to deceive?",
            "none": "The team publishes a deepfake as a deployer, and Article 50(4) gives deployers a duty. Which one? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "mark": "The mark of Article 50(2) is the provider's, and it is for machines; the notice of paragraph 4 is for the people who see the video. What does the deployer do? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "free": "Article 50 has no exception for politics; only evidently artistic, satirical or fictional works get a lighter duty. What does paragraph 4 ask? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
        },
    )
    quick_transparency
    return (quick_transparency,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en), generative AI made text cheap; deepfakes do the same for sound and video. In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), the AI Act asked that a deepfake be disclosed. And in [Bayes' rule](/course/open/prob-bayes?lang=en), you updated a belief with evidence. Here the three meet: how much should a recording that sounds real convince you, once fakes are common? In this lesson, you see three elections where fake voices or fake accounts played a part, the liar's dividend of Bobby Chesney and Danielle Citron, and how well people tell a fake voice from a real one. Then you write Bayes' rule for a recording, add labels, and find the share of fakes from which a denial gets believable.

    **An everyday example.** A voice message that sounds like your aunt asks you to send money. You know that such voices can be faked, so you call your aunt back. The same doubt helps anyone who wants to deny a message that was real.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_real = L.guess(
        "real",
        question="In a listening test, people heard short clips of speech and said for each clip whether it was real or fake. How often did they call a real clip real? Answer before you read on.",
        options={
            "n95": "About 95 percent: a real voice is easy to recognize",
            "n85": "About 85 percent",
            "right": "About 68 percent",
            "n40": "About 40 percent",
        },
        reveal="**About 68 percent.** In the test of Kimberly Mai and others with 529 listeners, \"participants correctly identified bona fide examples 67.78% of the time\". About a third of the real clips were called fake, while 27 percent of the fakes passed as real. People who know that fakes are around doubt real recordings too.",
    )
    guess_real
    return (guess_real,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Cheap fakes of voices and faces.** In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), a deepfake was a picture, sound or video made or changed with AI that shows a real person, place or event as it never was, and seems authentic. Generative AI makes such fakes cheap, as it made text cheap. Three elections show what can happen, and what did not.

        **Slovakia, 2023.** "Two days before the election", in September 2023, an audio clip went around in which "Fico's main rival, pro-European candidate Michal Šimečka" seemed to be "discussing electoral fraud with a prominent journalist". It "circulated widely on pro-Fico Telegram channels ahead of the election", and on Facebook. Both people denied the conversation at once, and fact-checkers found it fake. The timing made it hard to answer: Slovakia has a silence period before the vote, "a remnant from the era of legacy media, which prohibits media discussion of election-related developments". Robert Fico won. Did the clip decide the election? Lluis de Nadal and Peter Jančárik doubt it: "attributing Fico's victory to a deepfake downplays critical factors in Slovakia".

        **New Hampshire, 2024.** On 21 January 2024, two days before the presidential primary in the US state of New Hampshire, robocalls, automated phone calls to many people at once, "carried a deepfake audio recording of President Biden's cloned voice". The voice told voters to stay home and "save your vote for the November election." The Federal Communications Commission of the US proposed a fine of 6 million dollars for the political consultant behind the calls.

        **Romania, 2024.** Calin Georgescu "emerged as the frontrunner in the first-round vote on November 24" of the presidential election of Romania. Declassified reports of the intelligence services alleged a campaign of thousands of social media accounts "to promote Calin Georgescu across platforms like TikTok and Telegram". On 6 December 2024, the Constitutional Court annulled the first round. The reports name no deepfake: the case is about coordinated accounts, the topic of a later lesson.

        **Less than feared.** In December 2024, Meta wrote about the many elections of that year that "ratings on AI content related to elections, politics and social topics represented less than 1%" of all the misinformation its fact-checkers rated, and that "these risks did not materialize in a significant way". Among the false posts that fact-checkers rated, content made without AI was still the rule.

        **The liar's dividend.** Fakes do harm in a second way. In 2019, Bobby Chesney and Danielle Citron asked readers to "Imagine a deep fake video, released the day before an election", and they named a second harm the **liar's dividend**: "deep fakes make it easier for liars to avoid accountability for things that are in fact true". Once people know that fakes exist, a politician caught on a real recording can say it is fake, and some people will believe it. Kaylyn Jackson Schiff, Daniel Schiff and Natália Bueno call this "misinformation about misinformation". "We administer five survey experiments to over 15,000 American adults", they write: politicians who falsely called a real scandal fake news won back support. "These strategies are effective against text-based reports of scandals, but are largely ineffective against video evidence". For now, a video still convinces more than a written report.

        **How well people hear a fake.** In 2023, Kimberly Mai and others played real and fake speech to 529 people, in English and in Mandarin. "Listeners only correctly spotted the deepfakes 73% of the time": 27 percent of the fakes passed as real. And "participants correctly identified bona fide examples 67.78% of the time", so about a third of the real clips were called fake. Hearing examples of fakes beforehand "only improves results slightly". The listeners knew that fakes were in the test: knowing that fakes are around makes people doubt real recordings too.

        **Bayes' rule for a recording.** A recording that sounds real reaches you. Is it real? In [Bayes' rule](/course/open/prob-bayes?lang=en), the prior was how common something is. Here the prior is the **share of fakes** among the recordings that go around. A recording can sound real in two ways: it is real and sounds real, with probability (1 − share of fakes) · real pass rate, or it is a fake that sounds real, with probability share of fakes · fake pass rate. The **pass rate** is how often a recording sounds real to listeners. Bayes' rule divides the first way by both ways together. With the pass rates of Mai and others, a recording that sounds real is real with probability 0.996 when 1 recording in 100 is fake, 0.716 when half are fake, and 0.219 when 9 in 10 are. The more fakes go around, the less a real recording proves, and the easier it gets to call it fake. That room is the liar's dividend: the doubt, one minus the trust.

        **Labels.** By Article 50(4) of the AI Act, the deployer of a deepfake "shall disclose that the content has been artificially generated or manipulated", from 2 August 2026. A fake with a label no longer passes as real, so only the fakes without a label can still fool listeners. Honest makers add the label; whoever wants to deceive voters leaves it off. So labels help only as far as fakers follow the law.

        **What it means.** A recording proves something only against the share of fakes around it. While fakes are rare, a real recording still convinces; as fakes spread, real recordings lose force, and a liar gains room to deny. Elections are the riskiest moment: a fake can land two days before the vote, with little time left to check it.

        **From research to code.** The course turns this into three functions. `trust` gives, by Bayes' rule, the probability that a recording that sounds real is real. `with_labels` does the same when a share of the fakes carries a label. And `tipping` gives the first share of fakes at which the doubt about a recording that sounds real reaches a level.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Across, the share of fakes among the recordings; up, the probability that a recording that sounds real is real. The solid line falls slowly at first and then fast. The purple bar at half fake is the doubt of 0.284: the room for the liar's dividend. The dashed line shows labels on 9 in 10 fakes: it stays high much longer.

        **The data in code.** `C.SHARES` is a list of six made-up shares of fakes, from `0.01` to `0.9`. `C.REAL_PASS` is `0.68`, how often a real clip sounded real in the test of Mai and others, and `C.FAKE_PASS` is `0.27`, how often a fake did. `C.LABELED` holds three made-up shares of labeled fakes, and `C.TRUSTS` is a dict with, for each share of fakes, the trust in a recording that sounds real, rounded to three decimals.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **liar's dividend** | LY-erz DIV-i-dend | the gain of a liar once people know that fakes are common: a real recording can then be called fake, and some will believe it | `tipping(trusts, level)` |
        | **share of fakes** | SHAIR uv FAYKS | how many of the recordings that go around are fake: the prior of Bayes' rule here | `fake_share` |
        | **pass rate** | PASS rayt | how often a recording sounds real to listeners, for real recordings and for fakes | `real_pass`, `fake_pass` |
        """),
        L.watch_out("The shares in `C.SHARES` and `C.LABELED` are made up by the course; the pass rates of Mai and others are real, rounded."),
        L.watch_out("The listeners of Mai and others knew that fakes were in the test, and heard short clips. Outside a test, people expect a recording to be real, and fakes get better each year."),
        L.watch_out("The course keeps the pass rate of a real recording the same for every share of fakes; people who hear about many fakes may doubt more."),
        L.watch_out("Bayes' rule needs the share of fakes among the recordings you meet, such as shocking clips of a candidate just before a vote, not among all content online."),
        L.watch_out("A label helps only when the maker adds it: whoever wants to deceive leaves it off."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a recording that sounds real, such as a clip of a candidate just before a vote:

        1. Ask how common fakes are among recordings like this one: that is the prior.
        2. Remember that sounding real is weak evidence: fakes often sound real too.
        3. Look for a label, a source and a second recording; a label settles it only for honest makers.
        4. Wait for a check before you share it, above all in the last days before a vote.
        5. When someone calls a recording fake, ask for evidence of that as well: the claim can be the liar's dividend.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson, and how does Bayes' rule work out when half the recordings are fake? The cell shows `C.SHARES`, `C.REAL_PASS` and `C.FAKE_PASS`, then the two ways a recording can sound real when half the recordings are fake, rounded, then `C.TRUSTS` and `C.LABELED`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.SHARES)
    print(C.REAL_PASS, C.FAKE_PASS)
    print(round((1 - 0.5) * C.REAL_PASS, 3), round(0.5 * C.FAKE_PASS, 3))
    print(C.TRUSTS)
    print(C.LABELED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.SHARES` goes from `0.01` to `0.9`, and the pass rates are `0.68` and `0.27`. When half the recordings are fake, a recording is real and sounds real with probability `0.34`, and fake while it sounds real with probability `0.135`. Out of 1,000 recordings, that is 340 real ones that sound real and 135 fakes that do: of the 475 that sound real, 340 are real, about 0.716. `C.TRUSTS` holds that number for each share, from `0.996` to `0.219`, and `C.LABELED` holds `0.0`, `0.5` and `0.9`. In Exercise 1, `trust` works out Bayes' rule; in Exercise 2, `with_labels` adds labels; in Exercise 3, `tipping` finds where the doubt reaches a level.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Bayes' rule for a recording

        `trust(fake_share, real_pass, fake_pass)` gives the probability that a recording that sounds real is real. `fake_share` is the share of fakes, `real_pass` how often a real recording sounds real, and `fake_pass` how often a fake does. The line `real = ...` gives the first way a recording can sound real: it is real, and it sounds real. The line `fake = ...` gives the second way: it is fake, and it still sounds real. Replace the `...` after `return` with Bayes' rule: the first way, divided by both ways together.

        The check calls `trust(0.5, 0.68, 0.27)`, which should give about `0.7158`. Then `trust(0.5, 0.9, 0.1)`, which should give about `0.9`. Then more cases, with other shares of fakes among them.
        """),
        L.task("Make `trust` divide the first way by both ways together."),
    ])
    return


@app.cell(hide_code=True)
def exercise_trust():
    box_trust = L.code_box("trust", lines=5)
    box_trust
    return (box_trust,)


@app.cell(hide_code=True)
def check_trust(box_trust):
    result_trust = L.check("trust", box_trust.value)
    result_trust
    return (result_trust,)


@app.cell(hide_code=True)
def hints_trust():
    L.hints(
        "trust",
        [
            "Bayes' rule divides the probability of the way you ask about by the probability of all ways together. `real` is the way a real recording sounds real, and `fake` the way a fake does. How does the line after `return` read?",
            "Check by hand: with `trust(0.5, 0.68, 0.27)`, `real` is 0.34 and `fake` is 0.135, and 0.34 divided by 0.475 is about 0.7158. A hidden case is `trust(0.01, 0.68, 0.27)`, which should give about `0.996`.",
            "`    return real ___ (real ___ fake)`",
        ],
        why="`real / (real + fake)` uses the share of fakes through `real` and `fake`. The check first shows two cases where half the recordings are fake, so `real_pass / (real_pass + fake_pass)` gives the same there; but `trust(0.01, 0.68, 0.27)` should give about `0.996`, not about `0.716`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_labels():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Labels on fakes

        `with_labels(fake_share, labeled, real_pass, fake_pass)` gives the same probability when a share `labeled` of the fakes carries a label, as Article 50(4) asks: a fake with a label no longer passes as real. The line `real = ...` is the same as in `trust`, and the last line divides `real` by both ways together. Only the second way changes: `fake` is now the probability that a recording is a fake without a label that still sounds real. Replace the `...` with it.

        The check calls `with_labels(0.5, 0.5, 0.68, 0.27)`, which should give about `0.8344`. Then `with_labels(0.9, 0.5, 0.68, 0.27)`, which should give about `0.3588`. Then more cases, with other shares of labels among them.
        """),
        L.task("Make `fake` the probability that a recording is a fake without a label that still sounds real."),
    ])
    return


@app.cell(hide_code=True)
def exercise_labels():
    box_labels = L.code_box("labels", lines=5)
    box_labels
    return (box_labels,)


@app.cell(hide_code=True)
def check_labels(box_labels):
    result_labels = L.check("labels", box_labels.value)
    result_labels
    return (result_labels,)


@app.cell(hide_code=True)
def hints_labels():
    L.hints(
        "labels",
        [
            "A recording is a hidden fake when it is fake, with probability `fake_share`, and carries no label, with probability `1 - labeled`. Then it still has to sound real, with probability `fake_pass`. Multiply the three: how does the line `fake = ...` read?",
            "Check by hand: with `with_labels(0.5, 0.5, 0.68, 0.27)`, `real` is 0.34 and `fake` is 0.5 times 0.5 times 0.27, which is 0.0675, so the result is 0.34 divided by 0.4075, about 0.8344. A hidden case is `with_labels(0.5, 0.9, 0.68, 0.27)`, which should give about `0.9618`.",
            "`    fake = fake_share * (___ - ___) * fake_pass`",
        ],
        why="`fake_share * (1 - labeled) * fake_pass` keeps only the fakes without a label. The check first shows two cases where half the fakes carry a label, so `fake_share * labeled * fake_pass` gives the same there; but `with_labels(0.5, 0.9, 0.68, 0.27)` should give about `0.9618`, not about `0.7367`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tipping():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. When a denial gets believable

        `tipping(trusts, level)` gives the first share of fakes at which the doubt about a recording that sounds real is at least `level`, and `None` when there is none. `trusts` is a dict like `C.TRUSTS`, with the trust for each share, from small shares to large ones; the doubt is one minus the trust. The loop goes through `trusts.items()`, which gives each `share` with its trust `t`. When the condition after `if` holds, `return share` gives that share back, and Python leaves the function there; when the loop ends without a `return`, the function gives `None`. In Python, `>=` asks whether the left side is at least the right side. Replace the `...` with the condition.

        The check calls `tipping(C.TRUSTS, 0.25)`, which should give `0.5`. Then `tipping(C.TRUSTS, 0.1)`, which should give `0.3`. Then more cases, with levels that no share reaches among them.
        """),
        L.task("Make the `if` hold when the doubt, one minus `t`, is at least `level`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tipping():
    box_tipping = L.code_box("tipping", lines=6)
    box_tipping
    return (box_tipping,)


@app.cell(hide_code=True)
def check_tipping(box_tipping):
    result_tipping = L.check("tipping", box_tipping.value)
    result_tipping
    return (result_tipping,)


@app.cell(hide_code=True)
def hints_tipping():
    L.hints(
        "tipping",
        [
            "The doubt is one minus the trust `t`, and `>=` asks whether the doubt is at least `level`. How does the `if` read?",
            "Check by hand for `C.TRUSTS`: at the share `0.3`, the trust is 0.855, so the doubt is 0.145, at least 0.1; at `0.1`, the doubt is only 0.042. A hidden case is `tipping({0.1: 0.9, 0.5: 0.5, 0.9: 0.1}, 0.5)`, which should give `0.5`: there, the doubt is exactly at the level.",
            "`        if 1 - ___ ___ level:`",
        ],
        why="`1 - t >= level` holds when the doubt is at least the level, even when it is exactly at the level. The check first shows cases where no doubt is exactly at the level, so `1 - t > level` gives the same there; but `tipping({0.1: 0.9, 0.5: 0.5, 0.9: 0.1}, 0.5)` should give `0.5`, not `0.9`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    Two days before an election, a recording appears in which a candidate seems to offer a voter a job in exchange for a vote. The candidate calls it a deepfake. Experts find no sign of editing, and the voter who made the recording confirms it.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "fake": "The recording must be fake, since the candidate denies it",
            "right": "The candidate seems to cash in the liar's dividend: since fakes exist, calling a real recording fake can still sound believable",
            "label": "Without a label under the AI Act, the recording counts as real",
            "bayes": "By Bayes' rule, the recording is fake, since fakes become more common every year, and once fakes are common enough, every recording that sounds real is more likely fake than real, whatever the experts find",
        },
        correct="right",
        why={
            "right": "Right: the denial costs little, and the more fakes go around, the more people may believe it. What evidence would you want before you believe the candidate, or the recording?",
            "fake": "A denial is not evidence: a liar caught on a real recording denies just as readily. What do the experts and the voter say?",
            "label": "Article 50(4) asks makers of deepfakes for a label; a missing label proves nothing, since a deceiver leaves it off. What else would you look at?",
            "bayes": "Bayes' rule weighs the share of fakes against the evidence, and here the evidence is strong: no sign of editing, and a witness. What does the candidate gain by calling the recording fake?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Information disorder: mis-, dis- and malinformation, and slop](/course/open/soc-information-disorder?lang=en), a message was judged by whether it is genuine and whether harm is meant: a deepfake shared to deceive is disinformation, and calling a real recording fake can be disinformation too. [Bayes' rule](/course/open/prob-bayes?lang=en) turned the share of fakes into how much a recording that sounds real proves. And [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en) gave the labels, which help only when makers add them. By your `trust`, a recording that sounds real is real with probability 0.996 when 1 recording in 100 is fake, and 0.219 when 9 in 10 are. By your `with_labels`, labels on 9 in 10 fakes raise that from 0.716 to 0.962 when half the recordings are fake. By your `tipping`, the doubt reaches 0.1 at 3 fakes in 10, and one half only at 9 in 10. Next on the route of this domain comes *Bots, astroturfing and microtargeting*: fake accounts that make a few voices look like many.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_labels, result_tipping, result_trust):
    L.wrap_up(result_trust, result_labels, result_tipping, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
