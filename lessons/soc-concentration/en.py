# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-concentration. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-concentration", "en")
    C = L.checks   # hhi, level and merged, the cloud shares, the made-up markets, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en) and [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cost():
    quick_cost = L.choice(
        "quick-cost",
        question="One training run uses 8 GPUs for 10 hours, another uses 80 GPUs for 1 hour, both at 2 dollars per GPU hour. Which run costs more?",
        options={
            "eighty": "The run on 80 GPUs, as it uses ten times as many GPUs",
            "eight": "The run on 8 GPUs, as it runs ten times as long",
            "right": "Neither: both use 80 GPU hours, so both cost 160 dollars",
            "size": "You cannot tell, since the cost depends on the size of the model and on the data it reads, not on the GPUs and the hours",
        },
        correct="right",
        why={
            "right": "Right: the cost is the GPU hours times the price, and more GPUs make a run shorter, not cheaper. Who can pay for millions of GPU hours?",
            "eighty": "The run on 80 GPUs takes only 1 hour. How many GPU hours does each run use? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "eight": "The run on 8 GPUs takes longer, but uses fewer GPUs at once. How many GPU hours does each run use? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
            "size": "The size of the model and the data decide how many GPU hours a run needs, and here the GPUs and the hours are given. What are the GPU hours of each run? See [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en).",
        },
    )
    quick_cost
    return (quick_cost,)


@app.cell(hide_code=True)
def quick_check_paste():
    quick_paste = L.choice(
        "quick-paste",
        question="You paste a text into a chat assistant in your browser, and the same text into an open-weights model that runs on your own laptop. Where does the text go in each case?",
        options={
            "both": "To the provider's computers in both cases",
            "right": "With the assistant to the provider's computers; with the open-weights model it stays on your laptop",
            "browser": "Nowhere: a chat stays in your browser",
            "maker": "With the open-weights model to the company that made it, since such a model reports what it reads; with the assistant it stays in your browser until you close the tab",
        },
        correct="right",
        why={
            "right": "Right: a chat assistant runs on the provider's computers, so every text pasted into it reaches the provider. What does it mean when a few providers get the texts of millions of people?",
            "both": "An open-weights model runs on your own computer. Where does the text go then? See [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en).",
            "browser": "A chat assistant in a browser sends what you type to the provider's computers, where the model runs. And where does the text go with the model on your laptop? See [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en).",
            "maker": "With an open-weights model on your own computer, the text stays with you, and a chat assistant runs on the provider's computers. Which way round is it? See [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en).",
        },
    )
    quick_paste
    return (quick_paste,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en), one training run of a large model cost millions of dollars in GPU hours alone. In [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en), the chat assistants that many people use came from a handful of companies, and what you paste goes to their computers. And in [Filter bubbles and polarization](/course/open/soc-filter-bubbles?lang=en), a few platforms ranked what people saw in their feeds. So who holds the power in AI? In this lesson, you see what the largest models take, measure how concentrated a market is with one number, and meet two critiques of how a few firms gather data about everyone else.

    **An everyday example.** In a town with one bakery, the baker sets the price, and you buy bread there or not at all. In a town with ten bakeries, each baker has to watch the other nine.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cloud = L.guess(
        "cloud",
        question="Many companies rent the computers for their AI in the cloud. In the third quarter of 2025, what share of the worldwide market for cloud infrastructure did the three largest providers, Amazon, Microsoft and Google, have together? Answer before you read on.",
        options={
            "fifth": "About 20%",
            "two": "About 40%",
            "right": "About 63%",
            "most": "About 90%, as hardly any other cloud provider is left",
        },
        reveal="**About 63%.** In the words of Synergy Research Group, which follows this market: \"Amazon, Microsoft and Google together accounted for 63% of enterprise spending on cloud infrastructure services in Q3.\" All providers together took in 106.9 billion dollars in that quarter.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Compute, data and talent.** The largest models take three things that few firms have. The first is compute: thousands of GPUs, for months. The AI Now Institute writes that "The overwhelming trajectory of AI development over the past decade has trended toward larger and larger scale", and that the compute lies with "the small handful of companies which have amassed control over these resources". Others rent it from them: "small companies must secure compute credits or make other contractual arrangements with Big Tech firms". The second is data: text, images and what people do online, and a firm with many users collects much of it. The third is talent: the people who can build and train such models are few, and they go where the compute is. In the words of AI Now: "Talent is thus a significant barrier to entry related to high compute costs."

        **Market concentration.** **Market concentration** says how much of a market is in the hands of a few firms. Take the cloud, where firms rent computers by the hour. "In Q3 their worldwide market shares were 29%, 20% and 13% respectively.": Amazon, Microsoft and Google, in the third quarter of 2025. After them come many smaller providers, and "third-placed Google remains nearly four times the size of fourth-placed Alibaba". Synergy gives the three 63% together; the rounded shares add up to 62, and this lesson works with those.

        **The Herfindahl index.** How do you put one number on concentration? The US Department of Justice uses the **Herfindahl index**, or HHI, "calculated by squaring the market share of each firm competing in the market and then summing the resulting numbers." The shares count in percent, so a firm with 30% adds 30 × 30 = 900 points. The page gives an example: "for example, for a market consisting of four firms with shares of 30, 30, 20, and 20 percent, the HHI is 2,600". The index reaches "10,000 points when a market is controlled by a single firm.", 100 × 100, and comes close to 0 when a market is split over very many small firms. Squaring makes large firms count far more: one firm of 30% adds 900 points, and so do nine firms of 10% together.

        **When a market is concentrated.** The Department of Justice and the Federal Trade Commission, the two US agencies that guard competition, "consider markets in which the HHI is between 1,000 and 1,800 points to be moderately concentrated". They call a market highly concentrated when its index is "in excess of 1,800 points to be highly concentrated." The page gives no name below 1,000; this lesson calls that low.

        **Mergers.** When two firms merge, their shares add up, and the index rises by twice the product of the two shares: two firms of 15% become one of 30%, and 225 + 225 points become 900, a rise of 450. Mergers that "increase the HHI by more than 100 points in highly concentrated markets are presumed likely to enhance market power": the agencies then start from the view that the merger gives the firms more power over prices and customers, unless the firms show otherwise.

        **Surveillance capitalism.** Power is not only a matter of market shares. Shoshana Zuboff, a Harvard professor, describes in the book *The Age of Surveillance Capitalism* (2019) what some firms do with what people do online. Zuboff calls it **surveillance capitalism**: "the unilateral claiming of private human experience as free raw material for translation into behavioral data". "These data are then computed and packaged as prediction products and sold into behavioral futures markets": a firm predicts what people will do, and sells those predictions, for example to advertisers. In Zuboff's account, "It was Google that first learned how to capture surplus behavioral data, more than what they needed for services".

        **Data colonialism.** Nick Couldry and Ulises Mejias, in the book *The Costs of Connection* (2019), speak of **data colonialism**: "an emerging order for the appropriation of human life so that data can be continuously extracted from it for profit". They compare it with the colonialism of the past: "instead of natural resources and labor, what is now being appropriated is human life through its conversion into data". The data of the many flows to a few firms.

        **What it means.** A few firms hold the compute, many of the users and with them the data, and many of the people who build the largest models. Market shares and the Herfindahl index make one part of that power measurable. By the thresholds of the Department of Justice, the cloud as a whole is moderately concentrated, yet three firms hold 63% of it, and the index depends on how you draw the market. Surveillance capitalism and data colonialism are critiques of a different kind: they ask what firms do with what they collect about people, which no index measures.

        **From research to code.** The course turns this into three functions. `hhi` gives the Herfindahl index of a market from a dict of firms and their shares in percent. `level` names how concentrated a market is by its index: `"high"`, `"moderate"` or `"low"`. And `merged` gives the shares of a market after two of its firms merge.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The dashed frame of 100 by 100 stands for a market held by one firm: 10,000 points. Each of the three largest cloud providers gets a square with its share as its side, so the area of the square is its share squared: Amazon 841 points, Microsoft 400 and Google 169, together 1,410. The other 38% of the market is spread over many firms. The largest of them, Alibaba, has about 3 to 4%, since Google is nearly four times its size; even as squares of 4 by 4, the most they could be, the others add at most 148 points. So the whole market lies between 1,410 and 1,558 points, in the moderate part of the scale, though three firms hold 63% of it.

        **The data in code.** `C.CLOUD` is the dict `{"Amazon": 29, "Microsoft": 20, "Google": 13}`: the rounded shares of the three largest cloud providers in the third quarter of 2025, in percent. `C.REST` is `38`, the rest of the market by those shares. `C.TREES` holds a made-up market of seven firms named after trees, `C.FOUR` the example of the Department of Justice with four firms of 30, 30, 20 and 20 percent, and `C.TEN` ten made-up firms of 10% each. `C.HIGH` is `1800` and `C.MODERATE` is `1000`, the thresholds; `C.RISE` is `100`, the rise that the agencies watch for in a highly concentrated market, and `C.MONOPOLY` is `10000`, the index of a market with one firm.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **market concentration** | MAR-kit kon-sun-TRAY-shun | how much of a market is in the hands of a few firms | `C.CLOUD` |
        | **Herfindahl index** (HHI) | HUR-fin-dahl IN-deks | the sum of the squared market shares, in percent, of all firms in a market: from near 0 to 10,000 points | `hhi(shares)` |
        | **surveillance capitalism** | sur-VAY-lunss KAP-ih-tuh-liz-um | Zuboff's name for claiming what people do as raw material for data, and selling predictions made from it | |
        | **data colonialism** | DAY-tuh kuh-LOH-nee-uh-liz-um | the name Couldry and Mejias give to taking data from people's lives for profit, compared with colonialism of the past | |
        """),
        L.watch_out("`C.CLOUD` holds rounded shares of one quarter, and only of the three largest providers. The firms in `C.TREES` and `C.TEN`, and the mergers in the exercises, are made up by the course."),
        L.watch_out("The index depends on how you draw the market: the cloud as a whole, only GPUs for training, or one country. The same firms can hold a small share of a wide market and a large share of a narrow one."),
        L.watch_out("An index above 1,800 does not prove that firms abuse their power, and one below 1,000 does not prove that they cannot. The thresholds are a first sign, for the agencies of the United States."),
        L.watch_out("Surveillance capitalism and data colonialism are critiques: they name what their authors see in how firms use data. They are not a measurement, like the Herfindahl index."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge how much power a few firms hold in a part of AI:

        1. Name the market: what is sold, to whom, and where.
        2. Find the shares of the firms in it, and of the largest ones together.
        3. Work out the Herfindahl index: square each share in percent, and add the squares up.
        4. Compare it with the thresholds: below 1,000, from 1,000 up to 1,800, and above 1,800.
        5. For a merger, add the two shares, and see how much the index rises.
        6. Look beyond the number: who holds the compute, the data and the people, and what firms do with what they collect.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How does the example of the Department of Justice come out at 2,600? The cell squares a share of 30 and a share of 20, and adds up the squares of all four firms. Then it prints `C.CLOUD` and `C.REST`, and adds up the squares of the three largest cloud providers. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(30 * 30, 20 * 20)
    print(30 * 30 + 30 * 30 + 20 * 20 + 20 * 20)
    print(C.CLOUD, C.REST)
    print(29 * 29 + 20 * 20 + 13 * 13)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Each firm of 30% adds `900` points and each firm of 20% adds `400`, so the four firms give `2600`: above 1,800, highly concentrated. The three largest cloud providers add 841, 400 and 169 points, together `1410`: moderately concentrated, and the rest of the market adds at most 148 more. In Exercise 1, `hhi` does this for any market; in Exercise 2, `level` names the level of an index; in Exercise 3, `merged` merges two firms of a market.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hhi():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The Herfindahl index

        `hhi(shares)` gives the Herfindahl index of a market. `shares` is a dict with the name of each firm as a key and its share in percent as the value, like `C.CLOUD`. In the start code, `total` starts at `0`, and the `for` loop goes over the pairs of `shares.items()`: `firm` is the name of a firm, and `share` its share. Each firm adds its share, squared, to `total`. Replace the `...` with what one firm adds.

        The check calls `hhi(C.CLOUD)`, which should give `1410`. Then `hhi(C.TREES)`, which should give `1550`. Then more cases, with a market of one firm and an empty market among them.
        """),
        L.task("Make `hhi` add up the square of each share."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hhi():
    box_hhi = L.code_box("hhi", lines=6)
    box_hhi
    return (box_hhi,)


@app.cell(hide_code=True)
def check_hhi(box_hhi):
    result_hhi = L.check("hhi", box_hhi.value)
    result_hhi
    return (result_hhi,)


@app.cell(hide_code=True)
def hints_hhi():
    L.hints(
        "hhi",
        [
            "In the `for` loop, `share` holds the share of one firm, in percent. The index adds up the shares squared: each share times itself. In Python, `**` raises a number to a power, so `5 ** 2` is `25`. What does one firm add to `total`?",
            "Check by hand: `C.CLOUD` holds 29, 20 and 13, and 29 × 29 is 841, 20 × 20 is 400 and 13 × 13 is 169, together 1,410. A hidden case is `hhi({\"Solo\": 100})`, a market of one firm: it should give `10000`.",
            "`        total = total + share ___ 2`",
        ],
        why="`share ** 2` is the share times itself, so each firm adds its share squared to `total`, and the sum is the Herfindahl index. `share * share` gives the same.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How concentrated?

        `level(index)` names how concentrated a market is by its Herfindahl index `index`: `"high"` above 1,800, `"moderate"` from 1,000 up to and including 1,800, and `"low"` below 1,000. The start code already returns `"high"` when `index > 1800`, and `"low"` at the end. The second `if` only runs for an index of 1,800 or less, since the first `if` returned for the rest. Replace the `...` after the second `if` with the comparison that is true for a moderately concentrated market.

        The check calls `level(1410)`, which should give `"moderate"`. Then `level(500)`, which should give `"low"`. Then more cases, with the boundaries 1,000 and 1,800 themselves among them.
        """),
        L.task("Make `level` give `\"moderate\"` from 1,000 up to and including 1,800."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=7)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "The first `if` already returned `\"high\"` for every `index` above 1,800, so the second `if` only has to say where moderate begins. Does 1,000 itself count as moderate, and which comparison includes it: `>` or `>=`?",
            "Check by hand: 1,410 is at least 1,000, so `level(1410)` gives `\"moderate\"`; 500 is not, so the function goes on to `return \"low\"`. A hidden case is `level(1000)`: the Department of Justice counts 1,000 as moderate, so it should give `\"moderate\"`.",
            "`    if index ___ 1000:`",
        ],
        why="`index >= 1000` is true from 1,000 itself up, and the first `if` already took everything above 1,800, so `level` gives `\"moderate\"` from 1,000 up to and including 1,800. The check first shows cases away from the boundary, where `index > 1000` gives the same; but `level(1000)` should give `\"moderate\"`, not `\"low\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_merged():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A merger

        `merged(shares, a, b)` gives the shares of a market after the firms named `a` and `b` merge: the merged firm keeps the name `a`, and `b` is gone. In the start code, `out` starts as an empty dict, and the `for` loop copies each `firm` with its `share` from `shares.items()` into `out`, except `b`: `if firm != b` skips it, since `!=` is true when two values differ. Then `out[a]` gets the share of the merged firm. Replace the `...` with that share: the shares of `a` and `b` together.

        The check calls `merged(C.TREES, "Cedar", "Elm")`, which should give `{"Ash": 20, "Birch": 20, "Cedar": 30, "Oak": 10, "Pine": 10, "Yew": 10}`. Then `merged(C.CLOUD, "Microsoft", "Google")`, which should give `{"Amazon": 29, "Microsoft": 33}`. Then more cases, with a merger of the only two firms of a market among them.
        """),
        L.task("Make `out[a]` the shares of `a` and `b` together."),
    ])
    return


@app.cell(hide_code=True)
def exercise_merged():
    box_merged = L.code_box("merged", lines=8)
    box_merged
    return (box_merged,)


@app.cell(hide_code=True)
def check_merged(box_merged):
    result_merged = L.check("merged", box_merged.value)
    result_merged
    return (result_merged,)


@app.cell(hide_code=True)
def hints_merged():
    L.hints(
        "merged",
        [
            "`shares` still holds every firm, `b` among them, while `out` has no `b`. Look up the share of `a` and the share of `b` in `shares` with square brackets, and add the two. What goes after `out[a] =`?",
            "Check by hand: in `C.TREES`, Cedar has 15 and Elm has 15, so the merged Cedar has 30. A hidden case is `merged({\"A\": 60, \"B\": 40}, \"A\", \"B\")`: the two firms become one, so it should give `{\"A\": 100}`.",
            "`    out[a] = shares[a] ___ shares[b]`",
        ],
        why="`shares[a] + shares[b]` adds the share of `b` to that of `a`, so the merged firm holds both, and the shares of the market still add up to the same total.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A free app for directions records where its users go, every day. Its maker uses the trips to predict where people will be soon, and sells shops the chance to show an ad to people the app expects to pass by.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which description fits the lesson best?",
        options={
            "high": "A highly concentrated market, as the app has many users",
            "right": "Surveillance capitalism: behavior is claimed as raw material and sold as predictions",
            "fuse": "A merger, as the maker and the shops work together",
            "hygiene": "Privacy hygiene, as the users decided to share where they go, after checking what the app does with each trip and leaving out what is not for everyone",
        },
        correct="right",
        why={
            "right": "Right: the trips are behavioral data, and the predictions made from them are sold to shops, as in Zuboff's description. Which firms can collect such data from millions of people?",
            "high": "The Herfindahl index looks at the shares of the firms in a market, and this case says nothing about other firms. What does the maker do with the trips of its users?",
            "fuse": "Nobody merges here: the shops buy ads, and the firms stay apart. What does the maker do with the trips of its users?",
            "hygiene": "Privacy hygiene is what a user does before sharing; here, the question is what the maker does with the trips it records. What did the lesson call that?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Why training costs millions](/course/open/sys-why-training-costs-millions?lang=en), one training run cost millions of dollars in GPU hours; here, you saw that few firms have that compute, and that three firms rent out 63% of the cloud. In [Which AI tool for what](/course/open/start-ai-tools-landscape?lang=en), what you paste into a chat assistant goes to its provider; here, critics call claiming what people do as raw material surveillance capitalism. In [Filter bubbles and polarization](/course/open/soc-filter-bubbles?lang=en), a feed learned from what people clicked; those clicks are the kind of behavioral data that Zuboff writes about. By your `hhi`, the three largest cloud providers give 1,410 points; by your `level`, that is moderately concentrated; and by your `merged`, a made-up merger of Microsoft and Google would raise the index by 520 points, to 1,930: highly concentrated. Next on the route of this domain comes *Open or closed: models as a question of power*: whether open models spread the power that this lesson measured.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_hhi, result_level, result_merged):
    L.wrap_up(result_hhi, result_level, result_merged, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
