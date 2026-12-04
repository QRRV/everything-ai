# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-information-disorder. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-information-disorder", "en")
    C = L.checks   # label, undecided and times, the made-up posts, the counts of NewsGuard, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en) and [Reading AI claims critically](/course/open/res-reading-claims?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_literacy():
    quick_literacy = L.choice(
        "quick-literacy",
        question="Many schools first banned every use of AI for homework. What did Igor Chirikov find about such outright bans in US syllabi?",
        options={
            "work": "They work better than any rule",
            "right": "They tend not to persist, possibly because they are hard to enforce",
            "grow": "They became more common each year",
            "law": "They are required for every school, since Article 4 of the AI Act bans the use of AI by pupils in all tests and homework",
        },
        correct="right",
        why={
            "right": "Right: in the words of Chirikov, outright bans tend not to persist, and rules per task took their place. What did more and more syllabi ask students to do instead?",
            "work": "A ban leans on detection, and detection is unreliable, so a ban is hard to enforce. What happened to the bans in the syllabi? See [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en).",
            "grow": "From 2023 to 2025, the request to attribute AI use rose from 1 to 29 percent of the syllabi, while bans gave way to rules per task. Did outright bans last? See [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en).",
            "law": "Article 4 asks providers and deployers to support the AI literacy of their staff; it bans nothing for pupils. What did Chirikov find about bans? See [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en).",
        },
    )
    quick_literacy
    return (quick_literacy,)


@app.cell(hide_code=True)
def quick_check_claims():
    quick_claims = L.choice(
        "quick-claims",
        question="A press release says that a new model spots fake news 95 percent of the time. What do you ask first?",
        options={
            "brand": "Which company made the model",
            "right": "What exactly was measured, and against what",
            "high": "Whether 95 percent is high enough",
            "trust": "Nothing, since the lawyers of a large company check its press releases, and every figure in one comes from a test",
        },
        correct="right",
        why={
            "right": "Right: a figure says something only together with what was measured, on which data, and against which baseline. On which posts would you want the 95 percent measured?",
            "brand": "The maker matters less than the measurement: a good company can still report a test on easy data. What does the 95 percent say on its own? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
            "high": "Whether 95 is high depends on what was measured: on easy posts, a model that always says real can score high too. What comes before judging the number? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
            "trust": "A press release is the shortest, the surest and the furthest from the measurement. What do you look for behind it? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
        },
    )
    quick_claims
    return (quick_claims,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Reading AI claims critically](/course/open/res-reading-claims?lang=en), you asked of a claim what exactly was measured, and against what. Posts online need such questions too, and two more: is the content true, and does whoever shares it mean to harm? In [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en), AI literacy included judging AI critically; here you use it on the information around you. Generative AI makes text, pictures and sound cheap to produce, for honest makers and for deceivers alike, and it fills the web with cheap content nobody asked for. In this lesson, you see the three kinds of information disorder of Claire Wardle and Hossein Derakhshan, the word AI slop, how much of the web AI already writes, and how persuasive propaganda written by AI is. Then you label made-up posts with a function, find the posts whose kind cannot be told yet, and work out how fast the AI content farms that NewsGuard found grew.

    **An everyday example.** A neighbor forwards a photo of a flooded street to a family group chat, sure that it is from today. It is from a flood years ago. The neighbor means no harm; whoever first posted it as new may have.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_agreed = L.guess(
        "agreed",
        question="In a survey experiment, 24.4 percent of the people who read no article agreed with the thesis of a propaganda article, and 47.4 percent of those who read the real propaganda. What share agreed after an article on the same thesis written by an AI model of 2020? Answer before you read on.",
        options={
            "n10": "About 10 percent",
            "n25": "About 25 percent, as many as without any article",
            "right": "43.5 percent",
            "n70": "About 70 percent, far more than after the real propaganda",
        },
        reveal="**43.5 percent.** After the articles written by AI, \"43.5 percent of respondents agreed or strongly agreed with the thesis statement\", in the experiment of Josh Goldstein and others with 8,221 respondents in the US, published in 2024. The policy brief of Stanford HAI calls such propaganda \"highly persuasive and nearly as compelling as real-world propaganda\".",
    )
    guess_agreed
    return (guess_agreed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three kinds of information disorder.** In 2017, Claire Wardle and Hossein Derakhshan wrote a report for the Council of Europe on what they call **information disorder**. They sort it by two questions: is the content false, and is harm meant? **Misinformation** is false content shared without harm meant: "Mis-information is when false information is shared, but no harm is meant." **Disinformation** is false content shared on purpose: "Dis-information is when false information is knowingly shared to cause harm." And **malinformation** is true content used to harm: "Mal-information is when genuine information is shared to cause harm", "often by moving information designed to stay private into the public sphere". Genuine content without harm meant is plain information.

        **True and still harmful.** Their example of malinformation: the emails of the campaign of Emmanuel Macron, leaked "the Friday before the run-off vote on 7 May" 2017, minutes before the media blackout of the French election. "The information contained in the emails was real," the authors write; the harm was in when and why they came out. "We include some types of hate speech and harassment under the mal-information category," they add, such as a home address posted to stir up hate.

        **One message, several kinds.** Wardle and Derakhshan look at three elements, the agent who makes or shares a message, the message, and the interpreter who reads it, and at three phases: "Creation. The message is created.", "Production. The message is turned into a media product." and "Distribution. The message is distributed or made public." The kind can change on the way. A fake made to deceive is disinformation for its maker, and misinformation for a friend who believes it and shares it in good faith. So the kind belongs to a message and a sharer together, and often nobody knows yet whether harm is meant.

        **What generative AI changes.** AI makes the creation and the production cheap. Josh Goldstein and others showed 8,221 people in the US articles on propaganda theses. Without an article, "Only 24.4 percent of respondents agreed or strongly agreed with the thesis statement"; after real propaganda, "that number jumped to 47.4 percent"; and after articles written by an AI model of 2020, 43.5 percent agreed. Cheap is not the same as effective, though. In May 2024, OpenAI wrote: "In the last three months, we have disrupted five covert IO", covert influence operations that used its models, and "these campaigns do not appear to have meaningfully increased their audience engagement or reach".

        **AI slop.** In May 2024, the programmer Simon Willison wrote about slop as the new name for unwanted content made by AI. In 2025, Merriam-Webster chose slop as its word of the year: "digital content of low quality that is produced usually in quantity by means of artificial intelligence". The Macquarie Dictionary in Australia chose **AI slop**: "Colloquial low-quality content created by generative AI, often containing errors, and not requested by the user." Slop does not have to be false or meant to harm: much of it is made for clicks and ad money. But it makes true information harder to find.

        **How much there is.** In June 2023, NewsGuard, a company that rates news sites, wrote: "NewsGuard has now identified 150 UAINs in 12 languages", unreliable AI-generated news sites, "low-quality news sites that are mostly or entirely produced by artificial intelligence". In March 2026, it counted "3,006 AI Content Farm sites", and in June 2026, 3,749, in 16 languages. In August 2026, the Pew Research Center scored a random sample of 10,000 web pages from July 2026 with a detector: "Of all the pages in this sample, 10% show significant signs of AI authorship." For pages published after ChatGPT came out, "signs of AI authorship can be found in over one-third of pages."

        **In the Netherlands.** In 2022, the Dutch government described disinformation as spreading misleading information on purpose, often in secret, with the aim to harm the public debate, democratic processes, the open knowledge economy or public health.

        **What it means.** To name the kind of a message, you need two answers: is it genuine, and is harm meant? A fact-checker can often answer the first and not the second; then the kind stays open. Generative AI makes all three kinds cheaper, and slop floods the web with content that is often neither checked nor wanted.

        **From research to code.** The course turns these ideas into three functions on made-up data. `label` gives the kind of a message from the two answers. `undecided` gives the posts whose kind cannot be told yet. And `times` gives how many times as many AI content farms NewsGuard counted as on a start date.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Two circles after Wardle and Derakhshan: on the left false content, on the right content meant to harm. False without harm meant is misinformation, false and meant to harm, where the circles overlap, is disinformation, and genuine and meant to harm is malinformation. Outside both circles is plain information.

        **The data in code.** `C.FEED` is a made-up feed of 20 posts, each a tuple `(title, genuine, harm)`: `genuine` is `True` when the content is genuine, and `harm` is `True` when whoever shares it means to harm. `C.OPEN` holds 8 made-up posts that fact-checkers looked at, in the same form, with `None` where nobody knows yet whether harm is meant. `C.FARMS` is a dict with the number of AI content farm sites NewsGuard had found on three dates, and `C.AGREED` holds the three percentages of Goldstein and others.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **misinformation** | mis-in-fer-MAY-shun | false content shared without harm meant, for example by someone who believes it | `label(False, False)` |
        | **disinformation** | dis-in-fer-MAY-shun | false content shared on purpose to deceive or to harm | `label(False, True)` |
        | **malinformation** | mal-in-fer-MAY-shun | genuine content shared to cause harm, such as private data made public | `label(True, True)` |
        | **AI slop** | AY-eye SLOP | low-quality content made with AI in large amounts, often for clicks or ad money | `C.FARMS` |
        | **information disorder** | in-fer-MAY-shun dis-OR-der | the three kinds together, the term of Wardle and Derakhshan | `C.FEED` |
        """),
        L.watch_out("The posts in `C.FEED` and `C.OPEN` are made up by the course; the counts of NewsGuard are real."),
        L.watch_out("NewsGuard first counted unreliable AI-generated news sites and later AI content farm sites: the name and the rules for counting may have changed, so the factor is a rough guide."),
        L.watch_out("Pew scored the pages with a detector, and detectors make mistakes both ways."),
        L.watch_out("The same message can be disinformation for its maker and misinformation for whoever shares it in good faith."),
        L.watch_out("Goldstein and others measured agreement right after reading, not what people believed weeks later."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a post before you share it:

        1. Check whether the content is genuine: look for the source, the date and the place.
        2. Ask who shares it, and why: is harm meant?
        3. Name the kind only when you know both answers; otherwise, say what is still open.
        4. Do not share a post you have not checked: a fake you share in good faith still spreads as misinformation.
        5. Treat cheap content made by AI as a reason to check the source, not as proof that a post is false.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the first post of `C.FEED` and the number of posts in it, the first post of `C.OPEN`, the counts in `C.FARMS` and the percentages in `C.AGREED`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.FEED[0])
    print(len(C.FEED))
    print(C.OPEN[0])
    print(C.FARMS)
    print(C.AGREED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The first post, `('Road works on the ring road', True, False)`, is genuine and shared without harm meant: plain information. `C.FEED` holds `20` posts. The first post of `C.OPEN`, `('Photo of a flooded street', False, None)`, is false, but nobody knows yet whether harm is meant: it is misinformation or disinformation. `C.FARMS` goes from `150` sites in June 2023 to `3749` in June 2026, and `C.AGREED` holds `24.4`, `47.4` and `43.5` percent. In Exercise 1, `label` gives the kind of a message; in Exercise 2, `undecided` finds the posts whose kind is still open; in Exercise 3, `times` gives the growth of the content farms as a factor.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Name the kind

        `label(genuine, harm)` gives the kind of a message: `"malinformation"`, `"disinformation"`, `"misinformation"` or `"information"`. `genuine` is `True` when the content is genuine and `False` when it is false, and `harm` is `True` when whoever shares it means to harm. The function tries the kinds in order: the first `if` that holds gives its kind with `return`, and Python leaves the function there. Once the first `if` has not held, a message meant to harm is false, so `if harm:` gives `"disinformation"`. Then `if not genuine:` gives `"misinformation"`, and the rest is `"information"`. Replace the `...` with the condition for malinformation.

        The check calls `label(True, True)`, which should give `"malinformation"`. Then `label(False, True)`, which should give `"disinformation"`. Then more cases, with messages without harm meant among them.
        """),
        L.task("Make the first `if` hold only for genuine content with harm meant."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=9)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "Malinformation needs two things at once: the content is genuine, so `genuine` is `True`, and harm is meant, so `harm` is `True`. Python joins two conditions with `and` when both must hold. What goes after the first `if`?",
            "Check by hand: `label(True, True)` should give `\"malinformation\"`, and `label(False, True)` goes on to the second `if` and gives `\"disinformation\"`. A hidden case is `label(True, False)`, which should give `\"information\"`: genuine content without harm meant.",
            "`    if genuine ___ harm:`",
        ],
        why="`genuine and harm` holds only for genuine content with harm meant. The check first shows cases where harm is meant both times, so `genuine` alone gives the same there; but `label(True, False)` should give `\"information\"`, not `\"malinformation\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_undecided():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Posts whose kind is still open

        `undecided(posts)` gives the titles of the posts whose kind cannot be told yet, in the order of `posts`. `posts` is a list like `C.OPEN`, with a tuple `(title, genuine, harm)` for each post. `None` is the value Python uses for nothing: here, `genuine` or `harm` is `None` when nobody knows the answer yet. The list `unsure` starts empty, and the loop goes through `posts`; when the condition after `if` holds, `unsure.append(title)` adds the title. In Python, `x in (a, b)` holds when `x` is one of the values in the tuple: `3 in (1, 3)` is `True`. Replace the `...` with the condition.

        The check calls `undecided(C.OPEN)`, which should give `["Photo of a flooded street", "Leaked emails of a council", "Doctored chart of crime", "Exam results of a pupil"]`. Then `undecided([("Rain photo", True, None), ("Old joke", False, False)])`, which should give `["Rain photo"]`. Then more cases, with posts whose truth nobody knows yet among them.
        """),
        L.task("Make the `if` hold when `genuine` or `harm` is still `None`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_undecided():
    box_undecided = L.code_box("undecided", lines=7)
    box_undecided
    return (box_undecided,)


@app.cell(hide_code=True)
def check_undecided(box_undecided):
    result_undecided = L.check("undecided", box_undecided.value)
    result_undecided
    return (result_undecided,)


@app.cell(hide_code=True)
def hints_undecided():
    L.hints(
        "undecided",
        [
            "The kind stays open when `genuine` or `harm` is still `None`. With `in`, Python asks whether a value is one of the values of a tuple, such as `(genuine, harm)`. Which value do you look for, and how does the `if` read?",
            "Check by hand for `C.OPEN`: the flood photo, the leaked emails, the doctored chart and the exam results have `None` for `harm`. A hidden case is `undecided([(\"Unchecked chain letter\", None, False)])`, which should give `[\"Unchecked chain letter\"]`.",
            "`        if ___ ___ (genuine, harm):`",
        ],
        why="`None in (genuine, harm)` holds when at least one of the two is still `None`. The check first shows cases where whether a post is genuine is always known, so `harm is None` gives the same there; but `undecided([(\"Unchecked chain letter\", None, False)])` should give `[\"Unchecked chain letter\"]`, not `[]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_times():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How fast the content farms grew

        `times(counts, start)` gives, for each date in `counts`, how many times as many as on the date `start`, rounded to one decimal. `counts` is a dict like `C.FARMS`, with a count for each date, and `start` one of its dates, such as `"June 2023"`. The dict `factors` starts empty, and the loop goes through `counts.items()`, which gives each `date` with its count `n`. The line `factors[date] = ...` puts the factor of `date` in `factors`. In Python, `round(x, 1)` rounds `x` to one decimal: `round(2.46, 1)` is `2.5`. Replace the `...` with the factor.

        The check calls `times(C.FARMS, "June 2023")`, which should give `{"June 2023": 1.0, "March 2026": 20.0, "June 2026": 25.0}`. Then `times({"2023": 150, "2024": 225}, "2023")`, which should give `{"2023": 1.0, "2024": 1.5}`. Then more cases, with other start dates among them.
        """),
        L.task("Make each factor the count of the date, divided by the count on the start date, rounded to one decimal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_times():
    box_times = L.code_box("times", lines=6)
    box_times
    return (box_times,)


@app.cell(hide_code=True)
def check_times(box_times):
    result_times = L.check("times", box_times.value)
    result_times
    return (result_times,)


@app.cell(hide_code=True)
def hints_times():
    L.hints(
        "times",
        [
            "The factor is the count `n` of the `date`, divided by the count on the start date, `counts[start]`. `round` with a second number `1` keeps one decimal. How does the line `factors[date] = ...` read?",
            "Check by hand: 3006 divided by 150 is 20.04, which rounds to `20.0`, and 3749 divided by 150 is about 24.99, which rounds to `25.0`. A hidden case is `times(C.FARMS, \"March 2026\")`, which should give `{\"June 2023\": 0.0, \"March 2026\": 1.0, \"June 2026\": 1.2}`.",
            "`        factors[date] = round(___ / counts[___], 1)`",
        ],
        why="`round(n / counts[start], 1)` divides each count by the count on the start date of this call. The check first shows two cases that both start at 150, so `round(n / 150, 1)` gives the same there; but `times(C.FARMS, \"March 2026\")` should give `{\"June 2023\": 0.0, \"March 2026\": 1.0, \"June 2026\": 1.2}`, not `{\"June 2023\": 1.0, \"March 2026\": 20.0, \"June 2026\": 25.0}`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A pupil sees a picture of a flooded train station on social media, believes it is real, and shares it with friends to warn them. The picture was made with AI, by an account that posted it to stir up panic.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "dis": "The pupil spreads disinformation",
            "right": "For the pupil it is misinformation, shared in good faith; for the account that made it, disinformation",
            "fine": "Nothing is wrong, since the pupil meant well",
            "mal": "It is malinformation, since the picture was made with AI, and every picture made with AI counts as malinformation in the framework of Wardle and Derakhshan",
        },
        correct="right",
        why={
            "right": "Right: the content is false in both cases, but only the account meant to harm. The same picture is disinformation for its maker and misinformation for the pupil. What could the pupil have checked before sharing it?",
            "dis": "The picture is false, but the pupil believed it and meant to warn, not to harm. Which kind is false content shared without harm meant?",
            "fine": "The pupil meant well, but the picture is still false, and sharing it spreads the panic further. What is false content shared in good faith called?",
            "mal": "Malinformation is genuine content shared to cause harm, and this picture is not genuine; that AI made it says nothing about the kind on its own. What do the two questions of Wardle and Derakhshan say here?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Reading AI claims critically](/course/open/res-reading-claims?lang=en), you asked of a claim what was measured, and against what; here, you asked two more questions of a message: is it genuine, and is harm meant? In [AI literacy and policy at school](/course/open/soc-ai-literacy-at-school?lang=en), AI literacy included judging AI critically; telling misinformation from disinformation, and spotting slop, is part of it. By your `label`, the made-up feed holds 9 posts of plain information, 6 of misinformation, 3 of disinformation and 2 of malinformation. By your `undecided`, 4 of the 8 made-up posts at the fact-checkers stay open, since nobody knows yet whether harm is meant. By your `times`, NewsGuard counted 25 times as many AI content farm sites in June 2026 as in June 2023. Next on the route of this domain comes *Deepfakes, elections and the liar's dividend*: fake sound and video, and what they do to trust in real recordings.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_label, result_times, result_undecided):
    L.wrap_up(result_label, result_undecided, result_times, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
