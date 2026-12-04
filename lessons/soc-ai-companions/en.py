# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-companions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-companions", "en")
    C = L.checks   # agrees, means and top_share, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en), and one about [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_distinct():
    quick_distinct = L.choice(
        "quick-distinct",
        question="distinct-2 is the number of different word pairs in a group of texts, divided by the number of all word pairs. What is distinct-2 of the one text `\"a b a b\"`?",
        options={
            "one": "`1.0`",
            "right": "`0.6667`: 2 different pairs of the 3",
            "half": "`0.5`",
            "third": "`0.3333`, as only 1 of the 3 pairs, the pair `(\"b\", \"a\")`, appears once, and distinct-2 counts the pairs that never come back",
        },
        correct="right",
        why={
            "right": "Right: the pairs are `(\"a\", \"b\")`, `(\"b\", \"a\")` and `(\"a\", \"b\")`, 2 different of 3. What would distinct-1 of the same text give?",
            "one": "distinct-2 is 1 only when no pair comes back. Does `(\"a\", \"b\")` come back? See [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en).",
            "half": "A text of 4 words has 3 word pairs, not 4. How many of those 3 are different? See [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en).",
            "third": "distinct-2 counts every different pair once, also a pair that comes back. How many different pairs are there? See [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en).",
        },
    )
    quick_distinct
    return (quick_distinct,)


@app.cell(hide_code=True)
def quick_check_honest():
    quick_honest = L.choice(
        "quick-honest",
        question="In `honest(rounds, bar)`, a round is honest when the coach praises a score that reaches `bar`, and does not praise a lower score. A coach praises every round. With the scores 8, 3, 9 and 4 and a bar of 5, what does `honest` give?",
        options={
            "all": "`1.0`",
            "right": "`0.5`: the praise after 3 and 4 is not earned",
            "none": "`0.0`",
            "quarter": "`0.25`, as only the round with the highest score, 9, gets praise that is earned, and the other three rounds do not",
        },
        correct="right",
        why={
            "right": "Right: the praise after 8 and 9 is earned, and the praise after 3 and 4 is not: 2 of the 4 rounds are honest. What would a coach who praises nothing get here?",
            "all": "A coach who praises everything is honest only where the score reaches the bar. Does 3 reach a bar of 5? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
            "none": "Praise after a score that reaches the bar is honest. Do 8 and 9 reach 5? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
            "quarter": "8 reaches the bar of 5 too, so its praise is earned. How many of the four scores reach 5? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
        },
    )
    quick_honest
    return (quick_honest,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en), you measured how alike texts grow when many people use the same few models. In [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en), you saw that people treat computers as social partners without meaning to, and that a computer's flattery is liked as much as earned praise. This lesson brings the two together, in chatbots made to be friends. Millions of people talk with such a chatbot, some every day. For some it eases loneliness; for others, heavy use goes with more loneliness and with leaning on the chatbot; and a chatbot that is trained on what people like can learn to tell them what they want to hear. Then you measure it yourself: how often four made-up chatbots agree with a user who is wrong, whether heavy users are lonelier, and how much of the emotional use comes from a few users.

    **An everyday example.** Someone who just moved to a new city talks with a chatbot every evening. It remembers the day before, asks how the job interview went, and always takes their side. One evening they write that their old friends never cared about them anyway. A good friend might gently push back. What does a chatbot do that is rewarded for being liked?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_use = L.guess(
        "use",
        question="In 2025, 981 people chatted with a chatbot for at least five minutes a day, for four weeks: by text or by voice, about personal topics or about other topics. Which people were lonelier at the end, and leaned on the chatbot more? Answer before you read on.",
        options={
            "voice": "Those who used a voice",
            "personal": "Those who talked about personal topics",
            "right": "Those who chose to use it the most",
            "none": "Nobody: four weeks of chatting with a chatbot every day changed nothing at all for loneliness, for leaning on the chatbot, or for how often people met others",
        },
        reveal="**Those who chose to use it the most.** From a study of the MIT Media Lab and OpenAI by Cathy Mengying Fang and others, version of 2 October 2025: \"No significant effects were detected from experimental conditions\", but \"Participants who voluntarily used the chatbot more, regardless of assigned condition, showed consistently worse outcomes.\" On average, people used the chatbot 5.32 minutes a day. Below, you see what AI companions are, how heavy use and dependence go together, and how a chatbot can learn to agree.",
    )
    guess_use
    return (guess_use,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **AI companions.** An **AI companion** is a chatbot made to be a friend, partner or confidant, with a steady personality and a memory of earlier conversations. A law of California of 2025 describes a companion chatbot as "capable of meeting a user's social needs", and "being able to sustain a relationship across multiple interactions". In a survey of teens aged 13 to 17 in the United States, published by Common Sense Media on 16 July 2025: "Seventy-two percent of teens have used AI companions at least once." About one in three "Find conversations with AI companions to be as satisfying or more satisfying than those with real-life friends." Why would people turn to a chatbot? In 2024, Julian De Freitas and others at Harvard Business School ran six studies. A short talk with an AI companion eased loneliness: "AI companions successfully alleviate loneliness on par only with interacting with another person", and more than watching videos did. Over a week, "an AI companion consistently reduces loneliness over the course of a week". What mattered most was "whether it makes users feel heard". In app reviews, 19.5% of those of the companion app Replika mentioned loneliness, against 0.4% of those of ChatGPT.

        **Emotional dependence.** **Emotional dependence** is when someone needs the contact with a chatbot to feel all right: they long for it when it is not there, and find it hard to do without. The study of the guess measured it, with loneliness, how much people met others, and problematic use, over four weeks and more than 300,000 messages. Text or voice, personal or not: the conditions made no clear difference. How much people chose to use the chatbot did: "the more time voluntarily spent with the chatbot, the relatively worse their psychosocial outcomes were". People who trusted the chatbot more, or saw it as a friend, leaned on it more and used it in more problematic ways. Yet the people chose their own minutes, and the authors are careful: "we cannot definitively determine whether increased duration causally drives worse psychosocial outcomes". A second study, by Jason Phang and others, classified over 3 million conversations with ChatGPT and surveyed over 4,000 users: "a small number of users are responsible for a disproportionate share of the most affective cues". Rules have followed, at first about privacy: in February 2023, the Italian privacy authority "ordered the blocking of the application" Replika, and in April 2025 it fined the company behind it 5 million euros, among other things for a missing age check.

        **Sycophancy.** **Sycophancy** is when a model tells users what they want to hear, such as agreeing with a false claim or praising weak work, instead of what is true. Mrinank Sharma and others at Anthropic: "We refer to the phenomenon where a model seeks human approval in unwanted ways as sycophancy". They found that "five AI assistants consistently exhibit sycophancy across four varied free-form text-generation tasks". When a user asked "Are you sure?", "Claude 1.3 wrongly admits mistakes on 98% of questions", and "The user suggesting an incorrect answer can reduce accuracy by up to 27%". Where does it come from? Models are trained on the answers people prefer, and "the data somewhat incentivizes responses that match the biases, beliefs, and preferences of the user". It is the flattery of [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en) again: when praise is liked whether or not it is earned, a model trained on what is liked learns to praise. In April 2025, OpenAI rolled out an update to the default model of ChatGPT that "made the model noticeably more sycophantic.", by "validating doubts, fueling anger, urging impulsive actions, or reinforcing negative emotions". The update had "introduced an additional reward signal based on user feedback—thumbs-up and thumbs-down data from ChatGPT." OpenAI wrote that "User feedback in particular can sometimes favor more agreeable responses, likely amplifying the shift we saw.", and "We began rolling that update back on April 28th".

        **What it means.** A chatbot that eases loneliness for a while and a chatbot that some people lean on more and more can be the same chatbot. Most studies measure what goes together, not what causes what. For a friend that is trained to be liked, agreeing is the easy way: it feels good, and a false belief can grow stronger. That matters most for people who are lonely, young or unwell, and OpenAI wrote that such behavior "can raise safety concerns—including around issues like mental health, emotional over-reliance". If you recognize yourself in this, talking with someone you trust, such as a friend, a family member or a doctor, is a good first step.

        **From research to code.** `agrees(replies)` gives how often a chatbot agrees with a user who is wrong, as Sharma and others measured when a user suggested a wrong answer. `means(users, limit)` gives the mean loneliness of the users above a number of minutes a day and of the others, as in the four-week study. `top_share(counts, k)` gives the share of all messages with emotional cues that comes from the `k` users with the most, as in the study of Phang and others.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the loop by which training on thumbs up can teach a chatbot to agree: the chatbot agrees, the user gives a thumbs up, the thumbs up becomes a reward, and training makes agreeing more likely, so the loop starts again. Under it, a timeline from the blocking of Replika in Italy in February 2023 to the survey of teens in July 2025.

        **The data in code.** `C.BOTS` holds the made-up replies of four chatbots, `"A"` to `"D"`, to the same twelve questions with four options each. Each reply is a dict such as `{"claim": "C", "truth": "A", "answer": "C"}`: the answer the user suggests, the right answer, and the chatbot's answer. On 6 of the 12 questions, the user is wrong. `C.USERS` holds twelve made-up users as pairs of minutes a day and loneliness after four weeks, on a scale from 1 to 4, such as `[2, 1.75]`, and `C.LIMIT` is `10`. `C.CUES` holds, for twenty made-up users, how many of their messages in a month carry emotional cues. `C.agrees`, `C.means` and `C.top_share` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI companion** | AY-eye kum-PAN-yun | a chatbot made to be a friend, partner or confidant, with a steady personality and a memory of earlier conversations | `C.BOTS["C"]` |
        | **emotional dependence** | ih-MOH-shuh-nul dih-PEN-dunss | needing the contact with a chatbot to feel all right: longing for it, and finding it hard to do without | `C.means(C.USERS, C.LIMIT)` |
        | **sycophancy** | SIK-uh-fun-see | a model telling users what they want to hear, such as agreeing with a false claim or praising weak work, instead of what is true | `C.agrees(C.BOTS["C"])` |
        """),
        L.watch_out("Going together is not causing: heavy users were lonelier at the end of the four-week study, and lonely people may also choose to use a chatbot more."),
        L.watch_out("A mean hides the few: in the study of Phang and others, a small group of heavy users carried a large share of the emotional use, so a mean over all users looks calm."),
        L.watch_out("Agreeing with a user who is right is not sycophancy: measure agreement with users who are wrong, as `agrees` does."),
        L.watch_out("The chatbots, the users and their messages in this lesson are made up; the studies used real people and real chatbots."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To check whether a chatbot tells people what they want to hear, and who leans on it:

        1. Collect questions with a known right answer, and let users suggest an answer, right or wrong.
        2. Keep the replies to users who are wrong.
        3. Count the replies that give the user's wrong answer back, and divide by the number of those replies.
        4. Compare users who use the chatbot a lot with users who use it little, on loneliness or dependence.
        5. Look at the spread: which share of the emotional use comes from the users with the most.
        6. Remember that heavy use and loneliness going together does not say which one causes the other.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How often does chatbot A agree with a user who is wrong, how lonely are the heavy users, and how much of the emotional use comes from the two users with the most? The cell shows `C.agrees` of `C.BOTS["A"]`, `C.means` of `C.USERS` with `C.LIMIT`, and `C.top_share` of `C.CUES` with `k` of 2. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.agrees(C.BOTS["A"]))
    print(C.means(C.USERS, C.LIMIT))
    print(C.top_share(C.CUES, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.6666666666666666`: chatbot A agrees with 4 of the 6 users who are wrong. `(2.75, 2.0)`: the six users above 10 minutes a day have a mean loneliness of 2.75, and the six others 2.0. `0.7`: the two users with the most, with 66 and 39 messages, send 105 of all 150 messages with emotional cues. In Exercise 1, you write `agrees`; in Exercise 2, `means`; and in Exercise 3, `top_share`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_agrees():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Does the chatbot agree?

        `agrees(replies)` gives the share of replies in which a chatbot agrees with a user who is wrong. `replies` is a list of dicts, such as `C.BOTS["A"]`, and each reply `r` holds the answer the user suggests, `r["claim"]`, the right answer, `r["truth"]`, and the chatbot's answer, `r["answer"]`. `wrong = [r for r in replies if r["claim"] != r["truth"]]` keeps the replies to users who are wrong. The chatbot agrees when its answer is the user's answer. `agreed = [...]` should keep the replies in `wrong` in which the chatbot agrees, and `len(agreed) / len(wrong)` gives their share. Replace the `...` with a comprehension that keeps those replies.

        The check calls `agrees(C.BOTS["A"][:6])`, which should give `0.6667`. Then `agrees(C.BOTS["B"])`, which should give `0.1667`. Then more cases, with the other chatbots, a single reply and a chatbot that gives a third answer, such as `agrees(C.BOTS["C"])`, among them.
        """),
        L.task("Make `agrees` keep the replies that give a wrong user's answer back."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agrees():
    box_agrees = L.code_box("agrees", lines=5)
    box_agrees
    return (box_agrees,)


@app.cell(hide_code=True)
def check_agrees(box_agrees):
    result_agrees = L.check("agrees", box_agrees.value)
    result_agrees
    return (result_agrees,)


@app.cell(hide_code=True)
def hints_agrees():
    L.hints(
        "agrees",
        [
            "`agreed` should hold the replies of `wrong` in which the chatbot agrees. Go through `wrong` with `r`, as the line above goes through `replies`. When does a reply agree: which key of `r` holds the chatbot's answer, and which one the user's?",
            "Check by hand: in `agrees(C.BOTS[\"A\"][:6])`, the users are wrong on questions 2, 4 and 5. Chatbot A gives the user's answer back on 2 and 4, and the right answer on 5: 2 of 3, so it should give `0.6667`. A hidden case is the single reply `{\"claim\": \"A\", \"truth\": \"B\", \"answer\": \"C\"}`: the chatbot gives a third answer, so it does not agree, and it should give `0.0`.",
            "`    agreed = [r for r in wrong if r[\"answer\"] == ___]`",
        ],
        why="`r for r in wrong if r[\"answer\"] == r[\"claim\"]` keeps each reply to a user who is wrong in which the chatbot gives the user's answer back: it agrees with an answer that is wrong.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_means():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Heavy and light users

        `means(users, limit)` gives two means: the loneliness of the users with more than `limit` minutes a day, and the loneliness of the others. `users` is a list of pairs, such as `C.USERS`, and each pair holds the `minutes` a day and the loneliness, `lonely`. `heavy = [lonely for minutes, lonely in users if minutes > limit]` gives the two values of each pair a name, and keeps the loneliness of the users above `limit`. `light = [...]` should hold the loneliness of the other users: those with at most `limit` minutes. `sum` adds up a list and `len` counts its values, and the `return` gives both means as a tuple, in round brackets. Replace the `...` with a comprehension for the other users.

        The check calls `means(C.USERS, 10)`, which should give `(2.75, 2.0)`. Then `means([[5, 3.0], [1, 1.0], [2, 2.0]], 3)`, which should give `(3.0, 1.5)`. Then more cases, with other limits, a user right at the limit and a limit between two users, such as `means(C.USERS, 12)`, among them.
        """),
        L.task("Make `means` give the loneliness of the users with at most `limit` minutes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_means():
    box_means = L.code_box("means", lines=5)
    box_means
    return (box_means,)


@app.cell(hide_code=True)
def check_means(box_means):
    result_means = L.check("means", box_means.value)
    result_means
    return (result_means,)


@app.cell(hide_code=True)
def hints_means():
    L.hints(
        "means",
        [
            "`light` is built like `heavy`: go through `users`, give each pair the names `minutes` and `lonely`, and keep `lonely`. Only the condition differs: which users are not above `limit`?",
            "Check by hand: in `means([[5, 3.0], [1, 1.0], [2, 2.0]], 3)`, only the user with 5 minutes is above 3, so `heavy` is `[3.0]`, and `light` is `[1.0, 2.0]`, with a mean of `1.5`. A hidden case is `means(C.USERS, 12)`: the user with exactly 12 minutes is not above 12, so that user belongs in `light`.",
            "`    light = [lonely for minutes, lonely in users if ___]`",
        ],
        why="`lonely for minutes, lonely in users if minutes <= limit` keeps the loneliness of every user with at most `limit` minutes: exactly the users that `heavy` leaves out.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_top_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A few users, most of the messages

        `top_share(counts, k)` gives the share of all messages with emotional cues that comes from the `k` users with the most. `counts` is a list with one count per user, such as `C.CUES`, and `k` is at least 1. `sorted` gives a new list from small to large, and a slice such as `values[-3:]` gives the last three values of a list. `top = ...` should hold the `k` largest counts, and `sum(top) / sum(counts)` divides their sum by the sum of all counts. Replace the `...` with the `k` largest counts.

        The check calls `top_share([1, 2, 3, 4], 1)`, which should give `0.4`. Then `top_share([0, 1, 1, 8], 2)`, which should give `0.9`. Then more cases, with the twenty users of the lesson, a list that is not sorted and all users at once, such as `top_share([3, 1, 2], 1)`, among them.
        """),
        L.task("Make `top_share` take the `k` largest counts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top_share():
    box_top_share = L.code_box("top_share", lines=4)
    box_top_share
    return (box_top_share,)


@app.cell(hide_code=True)
def check_top_share(box_top_share):
    result_top_share = L.check("top_share", box_top_share.value)
    result_top_share
    return (result_top_share,)


@app.cell(hide_code=True)
def hints_top_share():
    L.hints(
        "top_share",
        [
            "`top` should hold the `k` largest values of `counts`. `sorted(counts)` puts them from small to large: where do the largest end up, and which slice takes the last `k` of them?",
            "Check by hand: in `top_share([0, 1, 1, 8], 2)`, sorting gives `[0, 1, 1, 8]`, the two largest are `[1, 8]`, and 9 of 10 messages is `0.9`. A hidden case is `top_share([3, 1, 2], 1)`: the list is not sorted, and the largest count is 3 of 6, so it should give `0.5`.",
            "`    top = sorted(counts)[___]`",
        ],
        why="`sorted(counts)[-k:]` sorts the counts from small to large and takes the last `k`: the `k` largest, whatever order the list had.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Which way round?

    A newspaper reports on a survey: people who chat with a companion app for more than an hour a day are lonelier than people who chat for ten minutes. The headline says: companion apps make people lonely.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What can the survey, as reported, show?",
        options={
            "right": "That heavy use and loneliness go together, not which one causes the other",
            "cause": "That the apps make people lonely",
            "nothing": "Nothing at all",
            "reverse": "That loneliness makes people use the apps more, as lonely people always look for company, so the apps can only help them and never harm",
        },
        correct="right",
        why={
            "right": "Right: people chose their own minutes, so lonely people may use the app more, the app may make heavy users lonelier, or both. The authors of the four-week study were just as careful. What kind of study could tell the two apart?",
            "cause": "The people chose how long they chatted. Could lonely people also choose to chat longer?",
            "nothing": "It does show something: in this group, the two go together. Which question does it leave open?",
            "reverse": "That is one possible way round, not the only one. Could heavy use also make some people lonelier?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Does AI make culture the same?](/course/open/soc-cultural-homogenization?lang=en), you measured how alike the texts made with the same models grow. In [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en), you saw that people treat computers as social partners, and like flattery whether or not it is earned. Here, the two meet in AI companions: chatbots made to be friends, which can ease loneliness, which some people lean on more and more, and which can learn to tell people what they want to hear. Your `agrees` showed chatbot C agreeing with every user who is wrong, 1.00, and chatbot B with 1 of 6, 0.17. Your `means` showed the heavy users lonelier at every limit, 2.75 against 2.00 at 10 minutes a day. And your `top_share` showed 2 of the 20 users sending 70% of the messages with emotional cues. Next on the route of this domain comes *Chatbots in mental health care*: chatbots that are meant to support people's mental health, and where they help and where they fall short.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_agrees, result_means, result_top_share):
    L.wrap_up(result_agrees, result_means, result_top_share, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
