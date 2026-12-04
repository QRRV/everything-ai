# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-bubble. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-bubble", "en")
    C = L.checks   # needed, back and comes_back, the capex figures, the course's map of deals, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en) and [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_graph():
    quick_graph = L.choice(
        "quick-graph",
        question="`graph = {\"A\": [\"B\", \"C\"], \"B\": [\"C\"], \"C\": []}` stores a directed graph as an adjacency list. What does `graph[\"B\"]` give?",
        options={
            "name": "`\"B\"`, the name of the node itself",
            "right": "`[\"C\"]`, the nodes that the edges from B lead to",
            "both": "`[\"A\", \"C\"]`, all nodes joined to B",
            "all": "`[\"A\", \"B\", \"C\"]`, since in an adjacency list each node lists every node of the graph, so that a search can find them",
        },
        correct="right",
        why={
            "right": "Right: the value of a key is the list of nodes its edges lead to, and from B one edge leads to C. In a map of deals, what would the list of a company hold?",
            "name": "The key is the name; the value under it is a list. Which nodes do the edges from B lead to? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "both": "An edge from A leads to B, but in a directed graph that edge belongs to the list of A. Which nodes do the edges from B lead to? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "all": "Each node lists only its own neighbors, the nodes its edges lead to. Which nodes do the edges from B lead to? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
        },
    )
    quick_graph
    return (quick_graph,)


@app.cell(hide_code=True)
def quick_check_dotcom():
    quick_dotcom = L.choice(
        "quick-dotcom",
        question="From March 2000 to October 2002, the NASDAQ Composite fell by 78%: the dot-com bubble burst. What happened to the internet itself?",
        options={
            "gone": "It went away with the bubble",
            "law": "It stopped growing for ten years, as every hype cycle must",
            "right": "It kept growing: the prices fell, the technology stayed",
            "record": "It was forgotten until 2015, when the index set a new record, as the users left with the investors and only came back with the prices",
        },
        correct="right",
        why={
            "right": "Right: a bubble is about prices, and a crash in prices does not make a technology useless. Could the same hold for the data centers built for AI today?",
            "gone": "The prices of the companies fell, but people kept using the internet. What fell, and what stayed? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
            "law": "The hype cycle is a picture, not a law, and the internet did not stop growing. What fell, and what stayed? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
            "record": "The record of 2015 was about the index, the prices of shares, not about the use of the internet. What fell, and what stayed? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
        },
    )
    quick_dotcom
    return (quick_dotcom,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Open or closed: models as a question of power](/course/open/soc-open-vs-closed?lang=en), open weights spread some power, while the compute and the data to train a model from scratch stayed with a few firms. Those firms now spend more on that compute every year. In [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en), money ran ahead of results twice, and the dot-com bubble burst while the internet stayed. Is today's spending on AI a wave that builds what the future needs, or a bubble? In this lesson, you see how much the largest tech companies spend, how much revenue that spending asks for, and why some deals go round in a circle. With the adjacency lists and the search of [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en), you follow the money through the deals.

    **An everyday example.** A town builds a huge stadium before it has a team that can fill it. If the crowds come, it was a wise bet; if not, the money is gone. Now suppose the builder lends the team the money to buy the first season's tickets: the stands look full, but part of the money only went round.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_capex = L.guess(
        "capex",
        question="In February 2026, Alphabet, Amazon, Meta and Microsoft planned their spending on buildings, servers and chips for the year. About how much was it, for the four together? Answer before you read on.",
        options={
            "small": "About 65 billion dollars",
            "right": "About 650 billion dollars",
            "huge": "About 6,500 billion dollars",
            "flat": "About 30 billion dollars, the same as a decade ago, as the money for AI comes mostly from startups and not from the largest firms",
        },
        reveal="**About 650 billion dollars.** In the words of Axios, after sums by Bloomberg, the four \"are together anticipating capital spending of around\" 650 billion dollars this year, up from 359 billion in 2025. And: \"A decade ago, that number was only\" 31 billion.",
    )
    guess_capex
    return (guess_capex,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Capex.** Capital expenditure, **capex** for short, is money a company spends on things that last for years, such as buildings, servers and chips, as opposed to the money for this year's wages and power. For AI, capex is mostly data centers: buildings full of GPUs, with the power and cooling to run them. In 2025, Alphabet, Amazon, Meta and Microsoft spent 359 billion dollars on capex together. In February 2026, Bloomberg counted plans of about 650 billion for 2026: Alphabet as much as 185 billion, Amazon 200 billion and Meta as much as 135 billion, while analysts expected almost 105 billion for Microsoft in its year to June. Bloomberg called it "a boom without a parallel this century". Meta alone spent 72.22 billion on capex in 2025, more than a third of its revenue of 200.97 billion.

        **The revenue question.** Spending pays off only if someone pays for what the data centers make. In June 2024, David Cahn of the investment firm Sequoia gave a rule of thumb: "take Nvidia's run-rate revenue forecast and multiply it by 2x to reflect the total cost of AI data centers", as GPUs are half of what a data center costs over its life; the other half is energy, buildings and the rest. "Then you multiply by 2x again, to reflect a 50% gross margin for the end-user of the GPU": the firms that run AI on the GPUs want to keep half of what they earn. So one dollar for GPUs asks for four dollars of revenue from the end users. In 2023, Cahn started from 50 billion of GPU revenue and found 200 billion; in 2024, the same rule turned about 150 billion into 600 billion. In 2026, as TechCrunch reported in July, Cahn counted 1.5 trillion dollars of spending on AI for the year, so the industry would have to earn 3 trillion, "probably an underestimate". Against that, OpenAI reportedly earned 13 billion in 2025, and Anthropic "is thought to have hit" a yearly rate of 60 billion in 2026.

        **Circular deals.** A **circular deal** is a deal in which money from one company comes back to it as revenue: a chip maker invests in a lab, and the lab buys the chip maker's chips. In September 2025, Nvidia and OpenAI signed a "letter of intent": OpenAI would deploy "at least 10 gigawatts of AI data centers with NVIDIA systems", and Nvidia would invest up to 100 billion dollars in OpenAI "progressively as each gigawatt is deployed." In October 2025, AMD gave OpenAI a warrant, the right to up to 160 million AMD shares, "structured to vest as specific milestones are achieved.": the more AMD chips OpenAI deploys, the more AMD shares it gets. NBC News traced a loop of three: "Nvidia plans to invest in OpenAI, which is buying cloud computing from Oracle, which is buying chips from Nvidia". The Register put it like this: "The arrangement of these deals is so circular that dollars spent by one player often return as revenue for another." And NBC added: "there is also a risk that the money flowing between these companies is creating a mirage of growth." Revenue that comes from your own investment says little about how many customers outside want your product.

        **Wave or bubble?** As a wave, the spending builds data centers that will be used for years, as railroads and the cables of the internet were used after the busts that came with them; Bloomberg compared today's spending with both. In the piece of June 2024, Cahn wrote: "Speculative frenzies are part of technology, and so they are not something to be afraid of." As a bubble, the revenue lags far behind what the spending asks for, and part of it goes round in a circle. Yet in that piece, Cahn also wrote that "The AI bubble is reaching a tipping point." and that "speculative investment frenzies often lead to high rates of capital incineration.": money burned. In 2026, Torsten Slok of the investment firm Apollo warned that a slower payoff "would risk tipping the economy into recession". Whether it is a bubble depends on demand that nobody knows yet, and it shows only afterward.

        **What it means.** If the demand comes, the data centers carry the next years of AI; if it does not, investors lose money, and a crash can reach people who never bought a share. Following the money through the deals shows how much of the revenue comes from customers outside, and how much only goes round.

        **From research to code.** The course turns this into three functions. `needed` gives the revenue that a spending on GPUs asks for, by Cahn's rule of thumb. `back` gives the companies that pay a company back directly. And `comes_back` follows the money through a chain of deals, with breadth-first search, and says whether it comes back.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the capex of the four companies together: 31 billion dollars in 2016, 359 billion in 2025, more than eleven times as much, and about 650 billion planned for 2026, 1.8 times as much as in 2025. Below, the course's simplified map of deals: an arrow is money, as an investment or as a payment for chips or cloud. Two arrows between two companies are a pair that pay each other, such as Nvidia and OpenAI: Nvidia invests, and OpenAI buys its chips. The bold arrows are the loop of three: Oracle buys chips from Nvidia, Nvidia invests in OpenAI, and OpenAI buys cloud from Oracle. The dashed box, `customers`, is the one source of money from outside the map.

        **The data in code.** `C.CAPEX` is `{2016: 31, 2025: 359, 2026: 650}`, in billions of dollars. `C.DEALS` is the map of deals as an adjacency list: each company is a key, and its value is the list of companies it pays, such as `C.DEALS["Oracle"]`, which is `["Nvidia"]`. `C.GPU_SHARE` is `0.5`, the share of the GPUs in the cost, and `C.MARGIN` is `0.5`, the margin of the end users: Cahn's numbers.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **capex** | KAP-eks | capital expenditure: money a company spends on things that last for years, such as data centers, servers and chips | `C.CAPEX[2026]` |
        | **circular deal** | SUR-kyuh-ler DEEL | a deal in which money from one company comes back to it as revenue, as when a chip maker invests in a lab that buys its chips | `comes_back(deals, start)` |
        """),
        L.watch_out("The map of deals is the course's simplification: real deals differ in size and timing, many are plans or letters of intent, and an arrow says nothing about how much money flows. AMD's arrow to OpenAI is a warrant, paid in shares."),
        L.watch_out("Capex plans are plans: firms raise and cut them every quarter, and the figure for Microsoft is an estimate by analysts."),
        L.watch_out("Cahn's rule of thumb is rough: the share of the GPUs in the cost and the margin of the end users differ by firm and by year. Change them a little, and the revenue the spending asks for changes a lot."),
        L.watch_out("A circular deal is not fake or illegal by itself: the chips are real, and so are the data centers. The question is how much of the revenue comes from customers outside the circle."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge whether spending on AI is a wave or a bubble:

        1. Find the capex: how much the firms spend, on what, and from which source and date.
        2. Work out the revenue that spending asks for: divide by the share of the GPUs in the cost, and then by the part of each dollar of revenue left after the margin.
        3. Compare that with the revenue there is, from sources with dates.
        4. Draw the deals as a graph: who pays whom, as an investment or for chips or cloud.
        5. Follow the money: which part comes back, and which part comes from customers outside.
        6. Say what would have to come true for the spending to pay off; whether it was a bubble shows only afterward.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    How do 150 billion dollars for GPUs become 600 billion? The cell divides the spending by the share of the GPUs, then by the part of each dollar left after a margin of 50%. Then it prints the lists of Oracle and Nvidia in `C.DEALS`, and asks whether Oracle is in the list of OpenAI. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(150 / 0.5)
    print(150 / 0.5 / (1 - 0.5))
    print(C.DEALS["Oracle"], C.DEALS["Nvidia"])
    print("Oracle" in C.DEALS["OpenAI"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `150 / 0.5` is `300.0`: with GPUs as half of the cost, the data centers cost 300 billion in all. Dividing by `1 - 0.5` gives `600.0`: with a margin of 50%, the end users must earn twice that cost. Oracle pays `['Nvidia']`, Nvidia pays `['OpenAI', 'CoreWeave']`, and `True` says that OpenAI pays Oracle: the money of Oracle comes back after three steps. In Exercise 1, `needed` works out the revenue for any spending; in Exercise 2, `back` finds the companies that pay each other; in Exercise 3, `comes_back` follows the money through the whole map.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_needed():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The revenue the spending asks for

        `needed(spend, gpu_share, margin)` gives the revenue that a spending on GPUs asks for, by Cahn's rule of thumb, in billions of dollars. `spend` is the spending on GPUs, `gpu_share` the share of the GPUs in the whole cost, such as `0.5`, and `margin` the part of each dollar of revenue that the end users keep, such as `0.5`. In the start code, `cost` is already the whole cost: the spending divided by `gpu_share`. The end users keep `margin` of the revenue, and the rest has to pay for exactly `cost`. Replace the `...` with that revenue.

        The check calls `needed(50, 0.5, 0.5)`, which should give `200.0`. Then `needed(1500, 1, 0.5)`, which should give `3000.0`. Then more cases, with a margin of 60% and a spending of 0 among them.
        """),
        L.task("Make `needed` give the revenue that leaves the margin `margin` on top of the cost `cost`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_needed():
    box_needed = L.code_box("needed", lines=4)
    box_needed
    return (box_needed,)


@app.cell(hide_code=True)
def check_needed(box_needed):
    result_needed = L.check("needed", box_needed.value)
    result_needed
    return (result_needed,)


@app.cell(hide_code=True)
def hints_needed():
    L.hints(
        "needed",
        [
            "`cost` is the whole cost of the data centers, and `margin` the part of each dollar of revenue that the end users keep. So `1 - margin` is the part of each dollar that pays for the cost: with a margin of `0.5`, half a dollar. Which revenue leaves exactly `cost` when only that part of it pays for the cost?",
            "Check by hand: with a margin of 50%, half of each dollar pays for the cost, so the revenue is twice the cost: 50 / 0.5 is 100, and twice that is 200. A hidden case is `needed(100, 0.5, 0.6)`: the cost is 200, and only 40% of each dollar pays for it, so it should give `500.0`.",
            "`    return cost / (1 ___ margin)`",
        ],
        why="`cost / (1 - margin)` divides the cost by the part of each dollar that pays for it, so the end users keep `margin` of the revenue and the rest is exactly the cost. The check first shows cases with a margin of 50%, and there `cost / margin` gives the same; but `needed(100, 0.5, 0.6)` should give `500.0`, not `333.33`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_back():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who pays whom back?

        `back(deals, a)` gives the companies that the company `a` pays and that pay `a` in turn, in the order of `deals[a]`. `deals` is like `C.DEALS`: each company as a key, and the list of companies it pays as the value. The function starts with an empty list `found`, goes through each company `b` in `deals[a]`, and adds `b` to `found` with `found.append`. Replace the `...` with a condition that is true when `b` pays `a` in turn.

        The check calls `back(C.DEALS, "OpenAI")`, which should give `["Nvidia", "AMD", "Microsoft"]`. Then `back(C.DEALS, "Oracle")`, which should give `[]`. Then more cases, with a company that pays itself and companies without deals among them.
        """),
        L.task("Make `back` keep the companies `b` that pay `a` in turn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_back():
    box_back = L.code_box("back", lines=7)
    box_back
    return (box_back,)


@app.cell(hide_code=True)
def check_back(box_back):
    result_back = L.check("back", box_back.value)
    result_back
    return (result_back,)


@app.cell(hide_code=True)
def hints_back():
    L.hints(
        "back",
        [
            "`b` is a company that `a` pays, and `deals[b]` is the list of companies that `b` pays. In Python, `in` asks whether a value is in a list: `\"Oracle\" in C.DEALS[\"OpenAI\"]` is `True`. Which name should be in the list of `b`?",
            "Check by hand: OpenAI pays Oracle, but `C.DEALS[\"Oracle\"]` is `[\"Nvidia\"]`, without OpenAI, so Oracle is not in the first list. A hidden case is `back({\"A\": [\"A\"]}, \"A\")`, a company that pays itself: A is in its own list, so it should give `[\"A\"]`.",
            "`        if a ___ deals[b]:`",
        ],
        why="`a in deals[b]` is true when `b` pays `a`, so the function keeps exactly the companies that `a` pays and that pay `a` back.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_comes_back():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Does the money come back?

        `comes_back(deals, start)` says whether money from the company `start` comes back to it through a chain of deals: `True` or `False`. It works like the breadth-first search of [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en). `frontier` holds the companies the money still has to visit, and starts as `list(deals[start])`, a copy of the list of companies that `start` pays; `seen` holds the companies already visited. `while len(frontier) > 0:` goes on while companies are left, and `frontier.pop(0)` takes the first company off the list and gives it back, here as `company`. When `company` is `start`, the money has come back. Otherwise, the first time the search meets `company`, the function adds it to `seen` with `seen.append` and puts the companies that `company` pays at the end of `frontier`. Replace the `...` with that list.

        The check calls `comes_back(C.DEALS, "Oracle")`, which should give `True`. Then `comes_back(C.DEALS, "customers")`, which should give `False`. Then more cases, with money that goes round between two companies without coming back to `start` among them.
        """),
        L.task("Make `comes_back` add the companies that `company` pays to `frontier`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_comes_back():
    box_comes_back = L.code_box("comes_back", lines=12)
    box_comes_back
    return (box_comes_back,)


@app.cell(hide_code=True)
def check_comes_back(box_comes_back):
    result_comes_back = L.check("comes_back", box_comes_back.value)
    result_comes_back
    return (result_comes_back,)


@app.cell(hide_code=True)
def hints_comes_back():
    L.hints(
        "comes_back",
        [
            "`company` is the company just taken off `frontier`, and `deals` holds the list of companies that each company pays: `deals[\"Oracle\"]` is `[\"Nvidia\"]`. `frontier + [\"X\"]` is a new list with `\"X\"` at the end of `frontier`. Which list holds the companies that `company` pays?",
            "Check by hand: from Oracle, `frontier` starts as `[\"Nvidia\"]`; Nvidia adds `[\"OpenAI\", \"CoreWeave\"]`, and OpenAI adds Oracle among others, so the money comes back. A hidden case is `comes_back({\"A\": [\"B\"], \"B\": [\"C\"], \"C\": [\"B\"]}, \"A\")`: the money goes round between B and C and never back to A, so it should give `False`.",
            "`            frontier = frontier + deals[___]`",
        ],
        why="`deals[company]` is the list of companies that `company` pays, so the search goes one step further from each company it visits, and meets `start` again when a chain of deals leads back to it. `seen` makes sure that each company adds its deals once, so the search ends.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A chip maker invests 10 billion dollars in an AI lab. The lab uses the money to rent data centers full of the chip maker's chips, and the chip maker reports record revenue.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What does the record revenue show?",
        options={
            "demand": "That customers want the chips more than ever",
            "right": "Little: part of it is the chip maker's own money coming back",
            "fraud": "That the deal is fraud, and illegal",
            "nothing": "Nothing at all, since revenue from an investor never counts, and the chips the lab rents will stand unused",
        },
        correct="right",
        why={
            "right": "Right: a circular deal turns the investor's own money into revenue; how much demand there is shows in what customers outside the circle pay. Which money in the map of the lesson comes from outside?",
            "demand": "The lab pays with the chip maker's own money, so the revenue does not show what customers outside want. Where does the money for the chips come from?",
            "fraud": "A circular deal is not illegal by itself: the chips and the data centers are real. What does the revenue fail to show?",
            "nothing": "The chips are real and will be used; only part of the revenue is the chip maker's own money. Which part shows demand from outside?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Open or closed: models as a question of power](/course/open/soc-open-vs-closed?lang=en), the compute to train models from scratch stayed with a few firms; here, those firms plan about 650 billion dollars a year for it. In [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en), an adjacency list stored a graph and breadth-first search found a path; here, the same search follows the money through a map of deals. In [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en), money ran ahead of results twice; here, you measure how far the revenue lags behind the spending. By your `needed`, 150 billion dollars for GPUs ask for 600 billion of revenue; by your `back`, four pairs of companies pay each other; and by your `comes_back`, the money of every company in the map comes back, except that of the customers. Next on the route of this domain comes *Competition law and AI: partnerships, acqui-hires and colluding algorithms*: how authorities look at stakes in AI labs, at hiring a whole team, and at algorithms that set prices.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_back, result_comes_back, result_needed):
    L.wrap_up(result_needed, result_back, result_comes_back, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
