# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-countermeasures. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-countermeasures", "en")
    C = L.checks   # side_share, bridged and saved, the made-up ratings and reposts, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_astroturfing():
    quick_astroturfing = L.choice(
        "quick-astroturfing",
        question="Franziska Keller and others studied the 702 accounts of a secret campaign during the election of 2012 in South Korea. What gave the campaign away?",
        options={
            "profile": "The profile pictures of the accounts",
            "bots": "That nearly all of its accounts were bots, posting every few seconds",
            "right": "The traces of coordination, such as the same tweet by two accounts within one minute",
            "ads": "Its ads, since every ad on Twitter named the intelligence service as the buyer, with the money it spent, so anyone could look the campaign up",
        },
        correct="right",
        why={
            "right": "Right: each account on its own looked ordinary, and the network gave itself away. What could help the people who meet the posts of such a campaign?",
            "profile": "The study looked at what the accounts did together, not at each profile. Which traces did the network leave? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
            "bots": "Only 94 of the 702 accounts would have been flagged as highly automated; most were run by people. What gave them away? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
            "ads": "The campaign hid who was behind it; its accounts posed as ordinary citizens. What gave the network away? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
        },
    )
    quick_astroturfing
    return (quick_astroturfing,)


@app.cell(hide_code=True)
def quick_check_nunique():
    quick_nunique = L.choice(
        "quick-nunique",
        question="`posts` is a table of posts with the columns `account` and `text`. What does `posts.groupby(\"text\")[\"account\"].nunique()` give?",
        options={
            "rows": "The number of rows of the table",
            "right": "For each text, the number of different accounts that posted it",
            "posts": "For each text, the number of posts, with an account that posts it twice counted two times",
            "names": "For each text, the names of the accounts that posted it, from A to Z and each name once, the way a list of members would show them",
        },
        correct="right",
        why={
            "right": "Right: `.nunique()` counts each account once per text. How would you count, for each note, the share of the raters of one side who found it helpful?",
            "rows": "`len(posts)` gives the number of rows; `groupby(\"text\")` first splits the posts by text. How many numbers do you get then? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
            "posts": "Counting the posts of each text is `.count()`; `.nunique()` counts each account once. What does it give per text? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
            "names": "`.nunique()` gives a number per group, not the names. Which number? See [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en).",
        },
    )
    quick_nunique
    return (quick_nunique,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en), campaigns faked support with many accounts, and a test found the texts that many accounts posted within a few minutes. Finding a campaign is one thing; what helps the people who meet its posts? In this lesson, you see three answers that researchers tested: warning people about a trick before they meet it, notes that readers add under a post, and conversations with a large language model. Then you write the rule behind such notes: a note is shown only when raters who usually disagree both find it helpful.

    **An everyday example.** A friend tells you before the holidays that scammers call and pretend to be your bank, and that they always make you hurry. When such a call comes, you recognize the trick, even though nobody told you what the caller would say.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_notes = L.guess(
        "notes",
        question="Researchers followed 40,000 posts on X for which readers suggested a note with context. Once a note was shown under a post, its reposts dropped by 46% on average. By how much did the notes cut the reposts over the whole life of a post? Answer before you read on.",
        options={
            "n46": "Also by about 46%",
            "n30": "By about 30%",
            "right": "By about 12%",
            "n0": "Not at all",
        },
        reveal="**By about 12%.** In the study of Isaac Slaughter and others, over the whole life of a post, \"the drops were 12% for reposts, 13% for likes, 7% for replies and 6% for views\". Most reposts came before the note appeared, and \"Notes that take 48 hours or so to go up have almost no effect.\" A note helps, but only for what comes after it.",
    )
    guess_notes
    return (guess_notes,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Before and after.** A false claim can be answered after people meet it, by a fact-check or a correction: that is called debunking. Or people can be warned before they meet it. Both have been tested, in the lab and on real platforms.

        **Prebunking.** **Prebunking** warns people about a manipulation technique before they meet it, the way a vaccine shows the body a weak form of a virus. It teaches the trick, not the facts of one claim. Jon Roozenbeek, Sander van der Linden and others "created 90-second clips designed to familiarise users with manipulation techniques", among them scapegoating and deliberate incoherence. "Six initial controlled experiments featured 6,464 participants". Then, in a field test, "Google Jigsaw exposed around 5.4 million US YouTubers to an inoculation video"; "In total, 22,632 users answered a question." On average, viewers recognized the techniques 5% better: a small effect per person, but cheap to reach millions.

        **Debunking with AI.** Thomas Costello, Gordon Pennycook and David Rand used a large language model "to engage more than 2,000 conspiracy believers in personalized, evidence-based dialogues". The model answered the reasons each person gave. "These conversations, lasting an average of 8.4 minutes", lowered belief "in a chosen conspiracy theory by about 20%", and "these reductions last for at least two months".

        **Community notes.** **Community notes** are short notes that readers write under a post to add context, such as the real date of a photo. Other readers rate whether a note is helpful, and a note is shown only when raters who usually disagree find it helpful. X runs them under the name Community Notes; the system began as Birdwatch. In January 2025, Meta announced: "Starting in the U.S., Meta will end its fact-checking program with independent third parties." It moved to community notes too.

        **Bridging.** A **bridging algorithm** shows or ranks content by the support it gets from groups that usually disagree, not by the total number of votes. In the documentation of Community Notes: "Matrix factorization identifies notes that are liked by people who normally disagree". A note "must be rated helpful by raters with a diversity of viewpoints (factor embeddings)", and notes "with a Note Helpfulness Score of 0.40 and above earn the status of Helpful". Nobody fills in a party: the model learns a viewpoint for each rater from earlier ratings. Stefan Wojcik and others found that such notes "are found subjectively helpful by individuals from diverse political viewpoints".

        **In time?** Notes work once they are shown. Thomas Renault and others found that a note cut the retweets of a post afterward: "this translates to a 49.1% reduction in retweet numbers", and "Community Notes also increase by 80% the probability that a tweet is deleted by its creator". But a note came late: the delay "is around 15.5 hours (the median is 14.3 hours)", and by then most retweets had happened. Over the whole life of the posts, "Our analysis suggests a 16.34% reduction in the total number of retweets".

        **Majority or bridging.** Why not show a note when most raters find it helpful? Because the bigger side then decides alone. The course simplifies the rule: each rater has a side, Blue or Red, and a note is shown when at least a level of the raters of each side finds it helpful. With 8 Blue raters and 4 Red ones, a note that all of Blue likes and all of Red rejects still gets two thirds of all ratings.

        **What it means.** Each tool helps a little, and none is enough on its own. Prebunking reaches many people, with a small effect on each. Notes are trusted across sides, but on a claim the sides never agree on, no note is shown, and a note that comes late saves little. And a model that talks people out of a conspiracy theory can also talk them into one.

        **From research to code.** The course turns this into three functions. `side_share` gives, for each note in a table of ratings, the share of the raters of one side who found it helpful. `bridged` gives the notes whose smaller share is at least a level. And `saved` gives how many reposts a note saves, given the hour it appears.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Each made-up note sits at its share of helpful ratings among the 8 Blue raters, across, and among the 4 Red raters, up. Bridging shows the notes in the frame, where both shares are at least 60%: the photo and the poll. A majority of all 12 ratings shows the five notes to the right of the dashed line, among them the cut quote and the note on the party, which Red rejects. The note on satire, which all of Red but few of Blue find helpful, is shown by neither rule.

        **The data in code.** `C.RATINGS` is a table of 72 made-up ratings with the columns `rater`, `side`, `note` and `helpful`: who rated, on which side, which note, and `1` for helpful or `0` for not. Each of the 12 raters rates each of the 6 notes. `C.LATE` holds 7 more ratings, where not every rater rates every note. `C.BLUE` and `C.RED` are dicts with the share of each note among Blue and among Red, and `C.LEVEL` is `0.6`. `C.REPOSTS` is a Series with the hour of each of 40 made-up reposts of a false post, as they would come without a note; `C.DROP` is `0.46` and `C.NOTE_HOUR` is `15`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **prebunking** | PREE-bunk-ing | warning people about a manipulation technique or a false claim before they meet it, so they resist it better | |
        | **community notes** | kuh-MYOO-ni-tee NOHTS | short notes that readers add under a post for context, shown when raters who usually disagree find them helpful | `side_share(ratings, side)` |
        | **bridging algorithm** | BRIJ-ing AL-guh-rith-um | a rule that shows or ranks content by its support from groups that usually disagree, not by the total of votes | `bridged(blue, red, level)` |
        | **min** | MIN | the smallest of the values you give it | `min(a, b)` |
        """),
        L.watch_out("The notes, the ratings in `C.RATINGS` and `C.LATE`, the sides Blue and Red, the level of 60% and the reposts in `C.REPOSTS` are made up by the course. The real algorithm learns a viewpoint for each rater from earlier ratings and gives each note a score; the course gives each rater a side."),
        L.watch_out("The drop of 46% is an average over many posts in one study; the course applies it to the reposts after the note, as a simplification."),
        L.watch_out("A rule that asks both sides to agree can leave the most divisive claims without a note: if the sides never agree, no note is shown."),
        L.watch_out("The model of Costello and others lowered belief in conspiracy theories in an experiment; a model can also be wrong, and the same skill to persuade can spread falsehoods."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To answer a false claim that spreads, or one you expect, such as a fake photo just before a vote:

        1. Before: warn people about the trick with a short, made-up example, before the real claim arrives.
        2. After: add context fast; a note or a correction that comes after the first hours misses most of the sharing.
        3. Ask reviewers from different sides, and show a note only when both find it helpful.
        4. Answer the reasons people give, with evidence, as the conversations with a model did.
        5. Measure what changed: the sharing before and after, not only whether people liked the note.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the first four rows of `C.RATINGS`, the number of ratings and of different raters, the share of helpful ratings of each note among all raters, and then `C.LEVEL`, the number of reposts, `C.DROP` and `C.NOTE_HOUR`. The mean of a column of `1` and `0` is the share of `1`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.RATINGS.head(4))
    print(len(C.RATINGS), C.RATINGS["rater"].nunique())
    print(C.RATINGS.groupby("note")["helpful"].mean())
    print(C.LEVEL, len(C.REPOSTS), C.DROP, C.NOTE_HOUR)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The first rows show four Blue raters, `b1` to `b4`, who all found the note on the photo helpful. The table has `72` ratings by `12` different raters. Among all raters, the photo gets a share of `0.916667`, four notes get two thirds, and the note on satire gets `0.583333`: a majority rule with a level of `0.6` would show five notes. In Exercise 1, `side_share` splits these shares by side; in Exercise 2, `bridged` asks both sides; in Exercise 3, `saved` asks how many reposts a note saves when it appears.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_side_share():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One side at a time

        `side_share(ratings, side)` gives, for each note, the share of the raters of one side who found it helpful. `ratings` is a table like `C.RATINGS`, and `side` is `"Blue"` or `"Red"`. The line after `return` groups the rows of `mine` by note with `groupby` and takes the `.mean()` of `helpful`: with `1` for helpful and `0` for not, the mean is the share. Replace the `...` after `mine =` with the rows of `ratings` whose column `side` holds `side`.

        The check calls `side_share(C.RATINGS, "Blue")`, which should give, per note, `{"Per year, not per month": 0.75, "Photo is from 2019": 0.875, "Poll asked 40 people": 0.625, "Quote is cut short": 0.875, "This party always lies": 1.0, "Video is satire": 0.375}`. Then `side_share(C.RATINGS, "Red")`, which should give `{"Per year, not per month": 0.5, "Photo is from 2019": 1.0, "Poll asked 40 people": 0.75, "Quote is cut short": 0.25, "This party always lies": 0.0, "Video is satire": 1.0}`. Then more cases, with ratings where not every rater rates every note among them.
        """),
        L.task("Make `mine` hold the rows of `ratings` whose side is `side`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_side_share():
    box_side_share = L.code_box("side_share", lines=4)
    box_side_share
    return (box_side_share,)


@app.cell(hide_code=True)
def check_side_share(box_side_share):
    result_side_share = L.check("side_share", box_side_share.value)
    result_side_share
    return (result_side_share,)


@app.cell(hide_code=True)
def hints_side_share():
    L.hints(
        "side_share",
        [
            "A condition between square brackets keeps the rows of a table where it holds: `ratings[...]`. Which condition holds for the rows whose column `\"side\"` equals `side`? The rows go into `mine`.",
            "Check by hand: in `C.RATINGS`, 7 of the 8 Blue raters found the note on the photo helpful, a share of `0.875`. A hidden case is `side_share(C.LATE, \"Red\")`, where no Red rater rated the note on the paid ad: it should give `{\"Map is old\": 1.0}`, without that note.",
            "`    mine = ratings[ratings[___] == ___]`",
        ],
        why="`ratings[ratings[\"side\"] == side]` keeps the rows of one side; the `.mean()` of `helpful` in each group of notes is then the share of those raters who found the note helpful.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bridged():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Both sides

        `bridged(blue, red, level)` gives the list of notes that both sides find helpful enough: the share among Blue and the share among Red are each at least `level`. `blue` and `red` are dicts like `C.BLUE` and `C.RED`. The list `shown` starts empty; the loop goes through each `note` of `blue`, and `shown.append(note)` adds a note to `shown`. In Python, `min(a, b)` gives the smaller of two numbers, and `>=` asks whether the left side is at least the right side. Replace the `...` after `if` with the condition.

        The check calls `bridged(C.BLUE, C.RED, 0.6)`, which should give `["Photo is from 2019", "Poll asked 40 people"]`. Then `bridged(C.BLUE, C.RED, 0.8)`, which should give `["Photo is from 2019"]`. Then more cases, with other levels among them.
        """),
        L.task("Make the `if` hold when the smaller of the two shares is at least `level`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bridged():
    box_bridged = L.code_box("bridged", lines=7)
    box_bridged
    return (box_bridged,)


@app.cell(hide_code=True)
def check_bridged(box_bridged):
    result_bridged = L.check("bridged", box_bridged.value)
    result_bridged
    return (result_bridged,)


@app.cell(hide_code=True)
def hints_bridged():
    L.hints(
        "bridged",
        [
            "The share of a note among Blue is `blue[note]`, and among Red `red[note]`. Both reach `level` when the smaller of the two does: `min` gives the smaller one, and `>=` asks whether it is at least `level`. How does the `if` read?",
            "Check by hand for `C.BLUE` and `C.RED`: the note on the quote has `0.875` among Blue and `0.25` among Red, so its smaller share is `0.25`, below `0.6`. A hidden case is `bridged(C.BLUE, C.RED, 0.5)`, where the note on per year has exactly `0.5` among Red: it should be shown.",
            "`        if ___(blue[note], red[note]) ___ level:`",
        ],
        why="`min(blue[note], red[note]) >= level` shows a note only when both shares reach the level, a share of exactly `level` included. The check first shows cases where no share is exactly the level, so `min(blue[note], red[note]) > level` gives the same there; but `bridged(C.BLUE, C.RED, 0.5)` should give `[\"Per year, not per month\", \"Photo is from 2019\", \"Poll asked 40 people\"]`, not `[\"Photo is from 2019\", \"Poll asked 40 people\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_saved():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A note in time

        `saved(times, hour, drop)` gives how many reposts a note saves when it appears `hour` hours after the post. `times` is a Series like `C.REPOSTS`, with the hour of each repost as it would come without a note, and `drop` is the share of the later reposts that a note stops, such as `C.DROP`. A note cannot stop the reposts that came before it. The line after `return` counts the reposts in `later` with `len` and multiplies their number by `drop`. Replace the `...` after `later =` with the reposts at or after `hour`: as with the rows of a table, a condition between square brackets keeps the values of a Series where it holds.

        The check calls `saved(C.REPOSTS, 15, 0.46)`, which should give `1.38`. Then `saved(C.REPOSTS, 7, 0.46)`, which should give `3.22`. Then more cases, with other hours among them.
        """),
        L.task("Make `later` hold the reposts at or after `hour`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_saved():
    box_saved = L.code_box("saved", lines=4)
    box_saved
    return (box_saved,)


@app.cell(hide_code=True)
def check_saved(box_saved):
    result_saved = L.check("saved", box_saved.value)
    result_saved
    return (result_saved,)


@app.cell(hide_code=True)
def hints_saved():
    L.hints(
        "saved",
        [
            "A condition between square brackets keeps the values where it holds, as with the rows of a table: `times[...]`. Which condition holds for a repost in `times` at or after `hour`? The reposts go into `later`.",
            "Check by hand: in `C.REPOSTS`, three reposts come at hour 15 or later, at 17, 19 and 26, so a note at hour 15 saves 3 times 0.46, which is 1.38 reposts. A hidden case is `saved(C.REPOSTS, 2, 0.46)`, where six reposts come in hour 2 itself: it should give `11.5`.",
            "`    later = times[times ___ hour]`",
        ],
        why="`times[times >= hour]` keeps the reposts from `hour` on, the reposts in that very hour included. The check first shows cases where no repost comes in the hour of the note, so `times[times > hour]` gives the same there; but `saved(C.REPOSTS, 2, 0.46)` should give `11.5`, not `8.74`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In the weeks before a vote, a video platform shows millions of people a short animation. With a made-up example, it shows how a false choice between only two options tricks viewers. Later, viewers are asked to spot the trick in a headline.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "debunk": "Debunking, since the video corrects a false claim",
            "right": "Prebunking: warning people about a manipulation technique before they meet it",
            "note": "A community note, since many people see it",
            "ban": "Censorship, since the platform decides what people see, removes the headline with the trick, and blocks the accounts that spread it before anyone can rate it",
        },
        correct="right",
        why={
            "right": "Right: the video teaches the trick with a made-up example, before people meet it in a real headline, as in the study on YouTube. Why does it not need to know which false claim comes next?",
            "debunk": "Debunking answers a claim after people met it; here, the video comes first and uses a made-up example. What is warning people in advance called?",
            "note": "A community note sits under one real post, written and rated by readers; here, the platform shows a video about a trick. What is that called?",
            "ban": "Nothing is removed here: people see a short video and decide for themselves. What did the lesson call warning people about a technique in advance?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Bots, astroturfing and microtargeting](/course/open/soc-influence-operations?lang=en), a test found the texts that many accounts posted within a few minutes; here, you saw what helps the people who meet such posts, and you grouped ratings by note the way you grouped posts by text. By your `side_share`, the note on the party gets all of Blue and none of Red, and the note on the photo gets support from both. By your `bridged`, a level of 60% shows two notes, the photo and the poll, where a majority of all raters would show five. And by your `saved`, a note right away saves 18.4 of the 40 reposts, and a note after 15 hours just 1.38: a note has to come fast. Next on the route of this domain comes *Filter bubbles and polarization*: whether a feed that shows more of what you click narrows what you see.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_bridged, result_saved, result_side_share):
    L.wrap_up(result_side_share, result_bridged, result_saved, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
