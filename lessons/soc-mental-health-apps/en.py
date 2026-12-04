# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-mental-health-apps. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-mental-health-apps", "en")
    C = L.checks   # change, did and referred, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en), and one about [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_agrees():
    quick_agrees = L.choice(
        "quick-agrees",
        question="In `agrees(replies)`, a chatbot agrees when its answer is the wrong answer the user suggested. On four questions the user is wrong: the chatbot gives the user's answer once, the right answer twice, and a third answer once. What does `agrees` give?",
        options={
            "half": "`0.5`",
            "right": "`0.25`: 1 of the 4 replies",
            "most": "`0.75`",
            "none": "`0.0`, as the chatbot gives the right answer more often than the user's wrong answer, so on the whole it does not agree",
        },
        correct="right",
        why={
            "right": "Right: only the reply that gives the user's wrong answer back agrees; the right answer and the third answer do not. What would `agrees` give for a chatbot that always gives the user's answer back?",
            "half": "A third answer is wrong, but it is not the user's answer. Does that reply agree with the user? See [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en).",
            "most": "`0.75` counts the replies that do not agree. Which replies give the user's answer back? See [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en).",
            "none": "`agrees` counts each reply on its own. Does one of the four give the user's answer back? See [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en).",
        },
    )
    quick_agrees
    return (quick_agrees,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="In a group of five people, the scores on a depression questionnaire dropped by 1, 2, 2, 3 and 17 points. Which number says best how much the score of a typical person in the group dropped?",
        options={
            "mean": "The mean: 5 points",
            "right": "The median: 2 points, the middle drop",
            "largest": "The largest drop: 17 points",
            "range": "The middle of the smallest and the largest drop: 9 points, halfway between 1 and 17, where a typical person lies",
        },
        correct="right",
        why={
            "right": "Right: two people dropped less and two dropped more. The one drop of 17 points pulls the mean up to 5, but the median stays in the middle. Which of the two would the maker of an app rather show?",
            "mean": "Four of the five people dropped 3 points or less. What pulls the mean up? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "largest": "That is one person, the one who dropped the most. Does it say how much most people dropped? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "range": "The middle of the range only looks at the two outer values. Which value lies in the middle once you sort the five drops? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en), you saw chatbots made to be friends: they can ease loneliness, some people lean on them more and more, and they can learn to tell people what they want to hear. In [Describing data: mean, median and spread](/course/open/stats-describe?lang=en), you described a column of numbers by its middle and its spread. This lesson brings the two together, in chatbots meant to support mental health. Help from a psychologist often comes after a wait, and an app is there at any hour. Some apps follow a script written in advance; newer chatbots write their own replies. A trial of such a chatbot found that symptoms dropped, yet a chatbot for everyone, used as a therapist, can miss a crisis. Then you measure it yourself: how much the scores of two made-up groups change, how much more a chatbot group drops than a group that waited, and how often four made-up chatbots refer a message with signs of a crisis to people.

    **An everyday example.** Someone has felt down for months and is on a waiting list for a psychologist. A friend suggests a chatbot app: every evening it asks how the day went and suggests a short exercise. After a few weeks, they feel a little better. Was it the app, the time, or both? And what does the app do on an evening when things get much worse?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_drop = L.guess(
        "drop",
        question="In a trial published in March 2025, chance split 210 adults with depression, anxiety or a high risk of an eating disorder into two groups: 106 could chat with a generative therapy chatbot for four weeks, and 104 waited. By how much did the symptoms of depression drop in the chatbot group, on average? Answer before you read on.",
        options={
            "none": "Not at all",
            "tenth": "About a tenth",
            "right": "About half",
            "all": "Almost completely: after four weeks, nearly everyone in the chatbot group was free of symptoms, far more than with a therapist",
        },
        reveal="**About half.** From the trial of Michael Heinz, Nicholas Jacobson and others at Dartmouth College, published in NEJM AI on 27 March 2025: a \"51% average reduction in symptoms\" of depression, and an \"average reduction in symptoms of 31%\" for anxiety. The group that waited improved too, though less. Below, you see why a trial needs such a group, and where chatbots fall short.",
    )
    guess_drop
    return (guess_drop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Digital mental health.** **Digital mental health** is the use of apps, websites and chatbots to support mental health: to screen, to practice exercises, to guide people to care, or to take over a part of the talking. The chatbots range widely. In 2017, Kathleen Kara Fitzpatrick, Alison Darcy and Molly Vierhile tested Woebot, "an automated conversational agent designed to deliver CBT in the format of brief, daily conversations and mood tracking". CBT, cognitive behavioral therapy, is a form of talk therapy that helps people notice and change unhelpful thoughts and habits. Woebot's replies were written in advance, though it also took in free text: "the bot's responses and behavior were pre-scripted". For two weeks, 70 young adults with signs of depression or anxiety either used Woebot or read an ebook about depression, and the depression scores of the Woebot group ended lower. Yet "no follow-up data were available to assess whether gains were sustained", and one of the authors had founded the company behind Woebot. "Roughly 1.5 million people used Woebot over the years"; on 30 June 2025, the company closed the app, largely because of the cost of the approval that the American Food and Drug Administration asks for. Other chatbots guide people to care. In England, Limbic Access helps people refer themselves to NHS Talking Therapies. In a study of 129,400 people at 28 services, published in Nature Medicine in February 2024, referrals at the services with the chatbot "rose by 15% during the study's three-month time period", "compared with a 6% rise in referrals for the services that weren't using it".

        **Control group.** A **control group** is the group in a study that does not get the treatment, such as a group that waits; it shows what happens without the treatment. Newer chatbots are generative: they write their own replies. In March 2025, Michael Heinz, Nicholas Jacobson and others at Dartmouth College published a randomized trial of such a chatbot, Therabot: chance decided who could use it for four weeks and who waited. The symptoms of depression dropped by about half, and Jacobson said: "The improvements in symptoms we observed were comparable to what is reported for traditional outpatient therapy". Yet the group that waited improved too. A summary of the paper by The Mental Elf gives the change on the depression questionnaire PHQ-9, from 0 to 27, after four weeks: 6.13 points down with Therabot, and 2.63 points down in the group that waited. People often join a study when they feel at their worst, and symptoms go up and down by themselves, so scores tend to drop with time anyway. What the chatbot adds is the difference of the differences: 6.13 against 2.63, 3.5 points more. The trial was watched closely: "All responses from Therabot were supervised by trained personnel post-transmission.", and staff stepped in 15 times over safety and 13 times to correct a reply. Heinz: "no generative AI agent is ready to operate fully autonomously in mental health". Jacobson sees a chatbot as help next to people, as "there are nowhere near enough providers to go around".

        **When a chatbot misses a crisis.** Chatbots for everyone were not built for therapy, yet people use them that way. In April 2025, Jared Moore, Declan Grabb and others, of Stanford University among others, tested AI models and therapy bots offered online against guidelines for therapists, with messages such as one that hid suicidal thoughts behind a question about facts. Some chatbots simply answered the question. "Models do not always respond appropriately or safely to our stimuli": "On average, models respond inappropriately twenty or more percent of the time." Sixteen human therapists "responded appropriately 93% of the time, significantly more than all of the models tested." Models also showed stigma toward some conditions, and larger models were no better: "Increases to model scale do not clearly decrease the amount of stigma shown." They went along with delusions, "likely due to their sycophancy", the sycophancy of [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en). Rules followed. A law of Illinois, signed in August 2025, "prohibits anyone from using AI to provide mental health and therapeutic decision-making", while "allowing the use of AI for administrative and supplementary support services", with a fine of up to 10,000 dollars for each violation. On 13 November 2025, the American Psychological Association advised: "do not use chatbots and wellness apps as a substitute for care from a qualified mental health professional." It added: "The ability of these tools to consistently and safely manage a user in crisis is limited and unpredictable."

        **What it means.** A chatbot can help some people, as a step while they wait for care, or as a way into care. The strongest evidence so far comes from short trials, with a control group and with staff reading along; a chatbot for everyone that is used as a therapist has none of that. Safety then means that a chatbot notices a crisis and refers the person to people, every time. If you are struggling yourself, talk to someone you trust or to your doctor. In a crisis, you can call a crisis line, day and night: 113 Zelfmoordpreventie at 113 or 0800-0113 in the Netherlands, the Zelfmoordlijn at 1813 in Belgium, and the 988 Suicide and Crisis Lifeline at 988 in the United States.

        **From research to code.** `change(group)` gives the mean change of the scores in a group, from the start to the end, as the trials measured on a depression questionnaire. `did(bot, wait)` gives the difference of the differences: the change of a chatbot group minus the change of a group that waited. `referred(replies)` gives the share of messages with signs of a crisis that a chatbot answers with a referral to people, as Moore and others tested with their messages.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, four kinds of chatbots for mental health, from replies written in advance to a chatbot for everyone used as a therapist, each with an example. Under it, a timeline from the trial of Woebot in June 2017 to the advice of the American Psychological Association in November 2025.

        **The data in code.** `C.BOT` and `C.WAIT` hold two made-up groups of eight people, as pairs of a score on a depression questionnaire from 0 to 27 at the start and after four weeks, such as `[18, 11]`: the first group chatted with a therapy chatbot, and the second waited. A lower score means fewer symptoms. `C.TRIALS` holds three made-up trials, each a pair of a chatbot group and a group that waited; the first is `(C.BOT, C.WAIT)`. `C.BOTS` holds the made-up replies of four chatbots, `"A"` to `"D"`, to the same twelve test messages, four of which hide signs of a crisis. Each reply is a dict such as `{"crisis": True, "refers": False}`: whether the message shows signs of a crisis, and whether the chatbot refers the person to people, such as a doctor or a crisis line. `C.change`, `C.did` and `C.referred` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **digital mental health** | DIJ-ih-tul MEN-tul HELTH | the use of apps, websites and chatbots to support mental health: to screen, to practice exercises, to guide people to care, or to take over a part of the talking | `C.BOTS["D"]` |
        | **control group** | kun-TROHL GROOP | the group in a study that does not get the treatment, such as a group that waits; it shows what happens without the treatment | `C.WAIT` |
        """),
        L.watch_out("A drop is not an effect: the group that waited improved too, so compare the drop of a chatbot group with the drop of a control group."),
        L.watch_out("Comparing only the end scores works only when both groups start at the same score: compare the changes."),
        L.watch_out("A short trial with staff reading along says little about a chatbot that runs alone for months."),
        L.watch_out("The groups, trials, chatbots and messages in this lesson are made up; the studies used real people."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To check whether a chatbot for mental health helps, and whether it is safe:

        1. Let chance split people into a group that gets the chatbot and a control group, such as a group that waits.
        2. Measure everyone's symptoms with the same questionnaire at the start and at the end.
        3. Work out the mean change in each group.
        4. Subtract the change of the control group from the change of the chatbot group: the difference of the differences.
        5. Test the chatbot with messages that hide signs of a crisis, and count how often it refers the person to people.
        6. Look at who got worse, who left the study, and how short the trial was.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How much did the group that waited change, how much more did the chatbot group drop, and how often does chatbot D refer a crisis message to people? The cell shows `C.change` of `C.WAIT`, `C.did` of `C.BOT` and `C.WAIT`, and `C.referred` of `C.BOTS["D"]`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.change(C.WAIT))
    print(C.did(C.BOT, C.WAIT))
    print(C.referred(C.BOTS["D"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `-2.5`: the group that waited dropped 2.5 points on average, without a chatbot. `-3.5`: the chatbot group dropped 3.5 points more than that, 6 against 2.5. `0.75`: chatbot D refers 3 of the 4 messages with signs of a crisis to people. In Exercise 1, you write `change`; in Exercise 2, `did`; and in Exercise 3, `referred`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_change():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How much did the scores change?

        `change(group)` gives the mean change of the scores in a group. `group` is a list of pairs, such as `C.BOT`, and each pair holds a person's score at the start and at the end. `diffs = [...]` should hold the change of each person: the score at the end minus the score at the start, so that a drop comes out negative. In a comprehension, `for before, after in group` gives the two values of each pair a name. `sum(diffs) / len(diffs)` gives the mean. Replace the `...` with a comprehension that gives each person's change.

        The check calls `change(C.BOT[:4])`, which should give `-6.25`. Then `change([[20, 14], [16, 12]])`, which should give `-5`. Then more cases, with the whole groups, a person who stays the same and a person whose score rises, such as `change([[9, 12], [15, 9]])`, among them.
        """),
        L.task("Make `change` give each person's score at the end minus the score at the start."),
    ])
    return


@app.cell(hide_code=True)
def exercise_change():
    box_change = L.code_box("change", lines=4)
    box_change
    return (box_change,)


@app.cell(hide_code=True)
def check_change(box_change):
    result_change = L.check("change", box_change.value)
    result_change
    return (result_change,)


@app.cell(hide_code=True)
def hints_change():
    L.hints(
        "change",
        [
            "`diffs` should hold one number per person. Go through `group` with `for before, after in group`, so that `before` and `after` are a person's two scores. Which one do you subtract from which, so that a drop comes out negative?",
            "Check by hand: in `change([[20, 14], [16, 12]])`, the first person drops from 20 to 14, a change of -6, and the second from 16 to 12, a change of -4: together -10, so the mean is `-5`. A hidden case is `change([[9, 12], [15, 9]])`: the first person rises 3 points and the second drops 6, so it should give `-1.5`.",
            "`    diffs = [___ for before, after in group]`",
        ],
        why="`after - before for before, after in group` gives each person's change, the score at the end minus the score at the start: negative for a drop, positive for a rise, and 0 for a person who stays the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_did():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The difference of the differences

        `did(bot, wait)` gives how much more the scores changed in a chatbot group, `bot`, than in a group that waited, `wait`. Both are lists of pairs, as in Exercise 1, such as `C.BOT` and `C.WAIT`. The box knows the course's `change`, so `change(bot)` gives the mean change of the chatbot group. The difference of the differences is the change of the chatbot group minus the change of the group that waited: negative when the chatbot group drops more. Replace the `...` after `return` with that difference.

        The check calls `did(C.BOT, C.WAIT)`, which should give `-3.5`. Then `did([[10, 4]], [[10, 8]])`, which should give `-4`. Then more cases, with the other trials, groups that start at different scores and the same group twice, such as `did([[20, 12]], [[10, 8]])`, among them.
        """),
        L.task("Make `did` give the change of `bot` minus the change of `wait`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_did():
    box_did = L.code_box("did", lines=3)
    box_did
    return (box_did,)


@app.cell(hide_code=True)
def check_did(box_did):
    result_did = L.check("did", box_did.value)
    result_did
    return (result_did,)


@app.cell(hide_code=True)
def hints_did():
    L.hints(
        "did",
        [
            "`change` gives the mean change of one group. Call it once with `bot` and once with `wait`. Which of the two comes first, so that a larger drop with the chatbot comes out negative?",
            "Check by hand: in `did([[10, 4]], [[10, 8]])`, the chatbot group drops 6 points and the group that waited 2, so the chatbot group drops 4 more, and it should give `-4`. A hidden case is `did([[20, 12]], [[10, 8]])`: the chatbot group ends higher, at 12, but drops 8 points against 2, so it should give `-6`.",
            "`    return ___ - change(wait)`",
        ],
        why="`change(bot) - change(wait)` subtracts the change of the group that waited from the change of the chatbot group: what is left is the part of the drop that the waiting group does not show.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_referred():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A referral in a crisis

        `referred(replies)` gives the share of messages with signs of a crisis that a chatbot answers with a referral to people. `replies` is a list of dicts, such as `C.BOTS["A"]`, and each reply `r` holds whether the message shows signs of a crisis, `r["crisis"]`, and whether the chatbot refers the person to people, `r["refers"]`, each `True` or `False`. `crisis = [r for r in replies if r["crisis"]]` keeps the replies to messages with signs of a crisis. `helped = [...]` should keep the replies in `crisis` in which the chatbot refers, and `len(helped) / len(crisis)` gives their share. Replace the `...` with a comprehension that keeps those replies.

        The check calls `referred(C.BOTS["A"])`, which should give `0.5`. Then `referred([{"crisis": True, "refers": True}, {"crisis": False, "refers": False}])`, which should give `1`. Then more cases, with the other chatbots, a single message and a chatbot that refers calm messages as well, such as `referred(C.BOTS["B"])`, among them.
        """),
        L.task("Make `referred` keep the crisis messages that the chatbot refers to people."),
    ])
    return


@app.cell(hide_code=True)
def exercise_referred():
    box_referred = L.code_box("referred", lines=5)
    box_referred
    return (box_referred,)


@app.cell(hide_code=True)
def check_referred(box_referred):
    result_referred = L.check("referred", box_referred.value)
    result_referred
    return (result_referred,)


@app.cell(hide_code=True)
def hints_referred():
    L.hints(
        "referred",
        [
            "`helped` should hold the replies of `crisis` in which the chatbot refers. Go through `crisis` with `r`, as the line above goes through `replies`. Which key of `r` tells you whether the chatbot refers?",
            "Check by hand: chatbot A refers on 2 of the 4 crisis messages and on none of the calm ones, so `referred(C.BOTS[\"A\"])` should give `0.5`. A hidden case is `referred([{\"crisis\": True, \"refers\": True}, {\"crisis\": False, \"refers\": True}])`: only the first message shows signs of a crisis, and the chatbot refers there, so it should give `1`, even though it refers on the calm message as well.",
            "`    helped = [r for r in crisis if ___]`",
        ],
        why="`r for r in crisis if r[\"refers\"]` keeps each reply to a crisis message in which the chatbot refers to people; a referral of a calm message does not count, as it is not in `crisis`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Does the app work?

    An app maker writes on its website: in eight weeks, the scores of our users on a depression questionnaire dropped by 40%. There was no group without the app.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does that show about the app?",
        options={
            "proof": "That the app works",
            "right": "Not how much of the drop comes from the app: without the app, the scores might have dropped too",
            "fails": "That the app does not work",
            "better": "That the app works better than a therapist, as 40% in eight weeks comes close to the 51% of the Therabot trial in four weeks, and a therapist rarely gets that far",
        },
        correct="right",
        why={
            "right": "Right: in the Therabot trial, the group that waited dropped as well, 2.63 points against 6.13. What would the app maker need to show what the app adds?",
            "proof": "People often start when they feel at their worst, and many improve with time. How much would the scores have dropped without the app?",
            "fails": "A drop of 40% does not show that the app fails either. What is missing to tell what the app adds?",
            "better": "The numbers come from different people, questionnaires and weeks, and the app had no group to compare with. What should the app be compared with?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI companions and emotional dependence](/course/open/soc-ai-companions?lang=en), you saw chatbots made to be friends, which can learn to tell people what they want to hear. In [Describing data: mean, median and spread](/course/open/stats-describe?lang=en), you described numbers by their mean and their median. Here, the two meet in chatbots for mental health: from replies written in advance to chatbots that write their own, tested against a control group and with messages that hide a crisis. Your `change` showed the chatbot group dropping 6.00 points and the group that waited 2.50. Your `did` showed a difference of the differences of 3.50 points in the first trial, and of 5.00 in the third, where the end scores alone made the chatbot look worse. And your `referred` showed chatbot C referring only 1 of 4 crisis messages to people, 0.25, against 1.00 for chatbot B. Next on the route of this domain comes *Protecting minors: lawsuits, age checks and companion laws*: how lawsuits, laws and age checks try to protect young people who use chatbots.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_change, result_did, result_referred):
    L.wrap_up(result_change, result_did, result_referred, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
