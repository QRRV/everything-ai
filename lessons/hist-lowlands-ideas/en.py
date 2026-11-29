# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-lowlands-ideas. Route: course/route/lessen/mens.yaml. Checks, the map, the ants and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai.lesson import lesson

    L = lesson("hist-lowlands-ideas", "en")
    C = L.checks   # the map, the course's functions for the ants, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Three short questions about [Who writes the history of AI?](/course/open/hist-writing-history?lang=en), [A*: search with a sense of direction](/course/open/search-astar?lang=en) and [Random numbers and seeds](/course/open/np-random?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_history():
    quick_history = L.choice(
        "quick-history",
        question="Sources give 1957, 1958 and 1960 for the perceptron. What do you ask first?",
        options={
            "latest": "Which year is the latest, since that one is final?",
            "right": "What does each year mark: a report, a paper or a machine?",
            "most": "Which year do most websites give?",
            "one": "None: two of the sources must be wrong, since an invention can only have one year of birth",
        },
        correct="right",
        why={
            "right": "Each step has its own date: the report of 1957, the paper of 1958 and the machine shown in 1960. In this lesson, you meet three ideas with dates and places of their own.",
            "latest": "The latest year is not more true than the others: it marks a later step. What do you want to know about each year? See [Who writes the history of AI?](/course/open/hist-writing-history?lang=en).",
            "most": "Many websites can copy the same source. What does each year stand for? See [Who writes the history of AI?](/course/open/hist-writing-history?lang=en).",
            "one": "All three can be right at once: a report, a paper and a machine each have their own date. What does each year mark? See [Who writes the history of AI?](/course/open/hist-writing-history?lang=en).",
        },
    )
    quick_history
    return (quick_history,)


@app.cell(hide_code=True)
def quick_check_astar():
    quick_astar = L.choice(
        "quick-astar",
        question="A* takes from its priority queue the path with the smallest f = g + h. What is g?",
        options={
            "h": "An estimate of the steps still to go",
            "queue": "The number of paths in the queue",
            "right": "The steps the path has taken so far",
            "goal": "The length of the shortest path from the start to the goal, known before the search begins",
        },
        correct="right",
        why={
            "right": "g counts what the path has cost so far, and h estimates what is still to come. In this lesson, you meet the algorithm that uses g alone.",
            "h": "That is h, the estimate. What does the other part of f count? See [A*: search with a sense of direction](/course/open/search-astar?lang=en).",
            "queue": "The size of the queue is not part of f. What does f add to the estimate h? See [A*: search with a sense of direction](/course/open/search-astar?lang=en).",
            "goal": "If that length were known before the search, there would be nothing left to search. Which part of f does A* know for sure? See [A*: search with a sense of direction](/course/open/search-astar?lang=en).",
        },
    )
    quick_astar
    return (quick_astar,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="Two runs of a simulation both start with `np.random.default_rng(7)`. What do their random numbers do?",
        options={
            "differ": "They differ, since they are random",
            "seven": "They are all 7",
            "right": "They are the same in both runs",
            "half": "The first few are the same, and after that they differ, since the generator forgets its seed",
        },
        correct="right",
        why={
            "right": "The same seed gives the same numbers, every run. In this lesson, the ants choose with seed 7, so you and the course see the same run.",
            "differ": "They look random, but they follow from the seed. What does a fixed seed do? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "seven": "The 7 is the seed, not the numbers. What does the seed decide? See [Random numbers and seeds](/course/open/np-random?lang=en).",
            "half": "The generator does not forget: every number follows from the seed. What happens with the same seed in two runs? See [Random numbers and seeds](/course/open/np-random?lang=en).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A route planner finds the fastest way home, a delivery company plans the routes of its vans, and a program reasons with facts that are only probably true. Ideas behind such programs came from the Netherlands and Belgium: shortest paths from Amsterdam, ant colony optimization from Brussels, and logic with probabilities from Leuven. In this lesson, you meet the people and the ideas, and you let simulated ants find the shorter of two routes.

    **An everyday example.** In a park, people cross the grass where others walked before them. A path worn into the grass invites the next walker, and a path nobody uses grows back. The crossing that most people take ends up the most worn. Ants do something like this with a scent.
    """)
    return


@app.cell(hide_code=True)
def predict_bridges():
    guess_bridges = L.guess(
        "bridges",
        question="Biologists gave a colony of Argentine ants two routes from their nest, one twice as long as the other. What did the ants do after a while, in most of the trials?",
        options={
            "half": "About half took each route",
            "long": "Most took the long route",
            "right": "Nearly all took the short route",
            "stay": "Each ant kept to the route it took first, so the split stayed where chance put it at the start",
        },
        reveal="**Nearly all took the short route.** In most of the trials, all the ants ended up on the shorter path. With two routes of the same length, nearly all the ants ended up on one of the two, and which one was a matter of chance. In this lesson, you find out how a colony does this without any ant knowing the lengths.",
    )
    guess_bridges
    return (guess_bridges,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Shortest paths: Amsterdam, 1956.** Edsger Dijkstra worked at the Mathematisch Centrum in Amsterdam from 1952 to 1962. In 1956, the institute had a new computer, the ARMAC, and for its official presentation, Dijkstra wanted a problem that people without a computer could understand: "What is the shortest way to travel from Rotterdam to Groningen?" Dijkstra designed the algorithm one morning in Amsterdam, on a café terrace, together with Ria, Dijkstra's fiancée. In an interview, Dijkstra called it "a twenty-minute invention", designed "without pencil and paper". For the ARMAC, it ran on a slightly simplified map of 64 cities in the Netherlands, and in 1959, it appeared in a paper of three pages.

        Dijkstra's algorithm works like the A* of [A*: search with a sense of direction](/course/open/search-astar?lang=en), without the estimate: it always takes from the priority queue the path with the smallest length so far, g, and a place is finished when it comes out of the queue for the first time. The roads have lengths, so the path with the fewest roads is not always the shortest. On this small map with made-up lengths, the direct road from A to B has length 4, and the way through C has length 3:
        """),
        mo.Html(C.map_picture(L.lang)),
        mo.md(r"""
        | Step | Finished | Distance from A | Comes from | Fewest roads from A |
        |---|---|---|---|---|
        | 1 | A | 0 | | 0 |
        | 2 | C | 1 | A | 1 |
        | 3 | B | 3 | C | 1 |
        | 4 | D | 4 | B | 2 |
        | 5 | E | 7 | D | 3 |

        In 1968, Peter Hart, Nils Nilsson and Bertram Raphael published A*, which adds the estimate h; Nilsson is the researcher whose history of AI you met in [Who writes the history of AI?](/course/open/hist-writing-history?lang=en). Dijkstra's algorithm is A* with h = 0 for every place.

        **Ants: Brussels and Milan.** In many species of ants, ants walking to and from food lay a substance on the ground called **pheromone**, and other ants tend to follow where there is more of it. In 1989 and 1990, biologists around Jean-Louis Deneubourg of the Université Libre de Bruxelles, with Simon Goss and others, tested this with Argentine ants. With two bridges of the same length between the nest and food, after a while nearly all the ants used the same bridge, and which one was a matter of chance. With one bridge much longer, the ants that by chance took the short bridge were back first, so the short bridge got its pheromone sooner, and in most trials the colony ended up on it.

        In a PhD thesis of 1992 at the Politecnico di Milano, Marco Dorigo turned this into an algorithm, Ant System: simulated ants build routes step by step, and a number on each road plays the part of pheromone. It was first tested on the traveling salesman problem: the shortest round trip that visits every city once. Dorigo later became a co-director of IRIDIA, the AI lab of the Université Libre de Bruxelles, and in 1999, Dorigo, Di Caro and Gambardella described **ant colony optimization** as a general method. Two rules come back in it: the pheromone on every road evaporates a little each round, and good routes get new pheromone. Without evaporation, pheromone laid early, partly by chance, keeps counting forever: in this lesson's run without evaporation, the long route still holds 51.5 after 40 rounds, and with it, 1.5.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Logic with chances: Leuven, 2007.** A logic program, in a language such as Prolog, is a list of facts and rules, and a query asks whether something follows from them: the answer is yes or no. In 2007, Luc De Raedt, Angelika Kimmig and Hannu Toivonen presented **ProbLog**, from the DTAI lab of KU Leuven; Toivonen was also at the University of Helsinki. In ProbLog, a fact can carry a probability. In this made-up example, the road from `a` to `b` is open with probability 0.6, and the road from `b` to `c` with probability 0.9:

        ```
        0.6::open(a, b).
        0.9::open(b, c).
        route(X, Y) :- open(X, Y).
        route(X, Z) :- open(X, Y), route(Y, Z).
        ```

        Think of the program as drawn at random: each fact is in it with its probability. The probability of a query is the chance that it succeeds in such a program. The query `route(a, c)` needs both roads: in 60 of 100 programs the first road is open, and in 9 of every 10 of those the second one too, so the answer is 0.54. The authors used ProbLog to find links in real biological networks.

        **Whose ideas?** As in [Who writes the history of AI?](/course/open/hist-writing-history?lang=en), a label such as "from the Low Countries" is a choice of what to count. Ant System was first written in Milan, from experiments with ants in Brussels, and it grew further in Brussels; ProbLog had an author in Helsinki too. A place is one way to say where an idea comes from, not the only one.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **Dijkstra's algorithm** | DIKE-struh | finds the shortest paths from one place to all others, when no road has a negative length, by always finishing the closest place that is not finished yet | `C.dijkstra(C.ROADS, "A")` |
        | **pheromone** | FAIR-uh-mohn | a substance an ant lays on the ground; other ants tend to follow where there is more of it | `pheromone["short"]` |
        | **evaporation rate** | ee-vap-uh-RAY-shun rayt | the part of the pheromone that disappears each round | `rho` |
        | **ant colony optimization** | ant KOL-uh-nee op-tuh-muh-ZAY-shun | a method in which simulated ants build solutions step by step, guided by pheromone that grows on good solutions and slowly evaporates | |
        | **ProbLog** | PROB-log | a logic programming language in which facts can carry a probability, so that a query gives a probability instead of yes or no | `0.6::open(a, b).` |
        """),
        L.watch_out("Dijkstra's algorithm counts on lengths that are never negative. A place that is finished is never looked at again, so a road with a negative length, found later, could make an earlier answer wrong."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    One round of the lesson's colony:

    1. The chance that an ant takes the short route is the pheromone on the short route divided by the pheromone on both routes.
    2. Each of the 20 ants draws a random number from 0 to 1, and takes the short route when the number is below that chance.
    3. Evaporation: each route keeps the part `1 - rho` of its pheromone.
    4. Each ant lays 1 divided by the length of its route: an ant on a route twice as long makes half as many trips in the same time.
    5. Start the next round with the new pheromone.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.START` holds the pheromone at the start: 1.0 on each route, so the chance of the short route is 0.5. The cell makes a random number generator with seed 7, as the lesson's run does, and lets 20 ants choose with `C.choose`. Then it shows the two halves of an update, with `rho` at 0.1: `C.evaporated` gives what is left after evaporation, and `C.laid` what the ants lay, with `C.LENGTHS` for the lengths of the routes. Run the cell.
    """)
    return


@app.cell
def example_round():
    _rng = np.random.default_rng(7)
    _short = C.choose(_rng, 0.5, 20)
    _ants = {"short": _short, "long": 20 - _short}
    print(_ants)
    print(C.evaporated(C.START, 0.1))
    print(C.laid(_ants, C.LENGTHS))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In round 1, only 8 of the 20 ants took the short route, by chance. Still, the short route gets more new pheromone: 8 ants on the short route lay 8.0, and 12 ants on the long route lay 6.0. With the 0.9 that is left on each, the short route goes into round 2 with 8.9 and the long route with 6.9. In Exercise 1, you write the chance of the short route; in Exercise 2, the whole update.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The chance of the short route

        `chance(pheromone)` gets a dictionary with the pheromone on the two routes, under the keys `"short"` and `"long"`. `total` is the pheromone on both routes together. Replace the `...` with the chance that an ant takes the short route: the part of `total` that lies on the short route.

        The check calls `chance({"short": 3.0, "long": 1.0})`, which should give `0.75`: 3 of the 4. Then other dictionaries. The picture runs the lesson's 40 rounds with your function.
        """),
        L.task("Write the chance of the short route."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=4)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "`pheromone[\"short\"]` is the pheromone on the short route, and `total` the pheromone on both. A chance is a part of the whole, a number from 0 to 1.",
            "Divide the part by the whole: with 3.0 on the short route and 4.0 in all, the chance is 0.75.",
            "`    return ___`",
        ],
        why="`return pheromone[\"short\"] / total` gives the part of all the pheromone that lies on the short route. At the start, with 1.0 on each route, that is 0.5; in round 2 of the lesson's run, 8.9 of 15.8, about 0.56.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Evaporate and lay

        `update(pheromone, ants, lengths, rho)` gets four values: the pheromone on each route, how many `ants` took each route, the `lengths` of the routes and the evaporation rate `rho`. It makes a new dictionary `new`, with the pheromone for the next round for each `route` in `pheromone`. Replace the `...` with what is left of `pheromone[route]` after evaporation, plus what the ants on that route lay: 1 divided by the length of the route, for each ant.

        The check calls `update({"short": 6.0, "long": 4.0}, {"short": 15, "long": 5}, {"short": 1, "long": 2}, 0.25)`, which should give `{"short": 19.5, "long": 5.5}`: on the short route, 4.5 is left and 15 ants lay 15.0; on the long route, 3.0 is left and 5 ants lay 2.5. Then other values, among them a case with three routes. The picture runs the lesson's 40 rounds with your function.
        """),
        L.task("Write the pheromone of a route for the next round."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=6)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "`new[route]` is the pheromone of `route` in the next round. Two parts make it up: what is left of `pheromone[route]` after evaporation, and what the `ants[route]` ants on the route lay.",
            "A part `rho` evaporates, so the part `1 - rho` stays: multiply. Each ant lays 1 divided by the length: divide `ants[route]` by `lengths[route]`. Then add the two parts.",
            "`        new[route] = ___`",
        ],
        why="`new[route] = (1 - rho) * pheromone[route] + ants[route] / lengths[route]` keeps the part `1 - rho` of the old pheromone and adds 1 for each ant, divided by the length of its route. In round 1 of the lesson's run, that turns 1.0 into 8.9 on the short route and into 6.9 on the long route.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_problog():
    mo.md(r"""
    ### Exercise 3. A fact with a probability

    Back to the ProbLog example of this lesson, with its two roads.
    """)
    return


@app.cell(hide_code=True)
def choice_problog_cell():
    choice_problog = L.choice(
        "problog",
        question="What does the line `0.6::open(a, b).` say?",
        options={
            "length": "The road from a to b is 0.6 long",
            "order": "The road is open in the first 6 of every 10 runs",
            "right": "The road from a to b is open with probability 0.6",
            "every": "Every route through the road from a to b gets probability 0.6, however many other roads it needs too",
        },
        correct="right",
        why={
            "right": "That is a fact with a probability: `open(a, b)` holds with probability 0.6. A query that needs the fact gets its probability from all the facts it needs: 0.54 for `route(a, c)`.",
            "length": "The 0.6 before `::` is not a length: it says how likely the fact is to hold. What does a number before a fact give in ProbLog?",
            "order": "ProbLog does not take turns in a fixed order: the program is drawn at random, and 0.6 is the chance that the fact is in it. Which word fits that number?",
            "every": "A route that needs more roads gets a smaller probability: `route(a, c)` needs both roads and gets 0.54, not 0.6. What does the 0.6 belong to?",
        },
    )
    choice_problog
    return (choice_problog,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who writes the history of AI?](/course/open/hist-writing-history?lang=en), you asked who tells a history; here, you met three ideas told by place. The A* of [A*: search with a sense of direction](/course/open/search-astar?lang=en) is Dijkstra's algorithm with an estimate added, and the random numbers of [Random numbers and seeds](/course/open/np-random?lang=en) let 20 ants choose, the same way in every run. In the next lesson, *Knowledge engineering, language games and institutions in the Low Countries*, you meet more of AI in the Netherlands and Belgium: methods, labs and the institutions around them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_problog, result_chance, result_update):
    L.wrap_up(result_chance, result_update, choice_problog)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
