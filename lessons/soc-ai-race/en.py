# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-race. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-race", "en")
    C = L.checks   # best, stable and value, the games and trees of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en) and [Winning a game: minimax](/course/open/search-minimax?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="A market has three firms, with shares of 60%, 30% and 10%. What is its Herfindahl index?",
        options={
            "sum": "100",
            "right": "4,600",
            "top": "3,600",
            "monopoly": "10,000",
        },
        correct="right",
        why={
            "right": "Right: 60 × 60 + 30 × 30 + 10 × 10 = 3,600 + 900 + 100 = 4,600, far above 1,800, so the market is highly concentrated. When a few firms, or a few countries, hold most of the power, what happens when they race each other?",
            "sum": "100 is the sum of the shares, which is always 100%. What do you get when you square each share first? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "top": "3,600 is the square of the largest share alone. What do the other two firms add? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
            "monopoly": "10,000 is the index of a market with a single firm, 100 × 100. What do three firms with 60%, 30% and 10% give? See [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_minimax():
    quick_minimax = L.choice(
        "quick-minimax",
        question="X moves first and picks a or b. After a, O picks between a finished game worth +1 and one worth −1. After b, O picks between 0 and +1. What is the value of the position at the top?",
        options={
            "plus": "+1: X picks a, which holds a win",
            "right": "0: X picks b, where the best O can do is a draw",
            "minus": "−1: O wins whatever X does",
            "half": "0.5: the average of the values below the top, since O might pick either answer",
        },
        correct="right",
        why={
            "right": "Right: after a, O takes −1, and after b, O takes 0, so X picks b, and the top is worth 0. Minimax assumes that what one player wins, the other loses: is a race between two countries like that?",
            "plus": "After a, O is to move, and O takes the smallest value, −1. What does X get after b? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
            "minus": "After b, the smallest value O can take is 0, a draw. Which move does X take? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
            "half": "Minimax does not average: O takes the smallest value below each position, and X the largest. What is the value after a, and after b? See [Winning a game: minimax](/course/open/search-minimax?lang=en).",
        },
    )
    quick_minimax
    return (quick_minimax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), you saw that only a few firms have the compute, data and talent for the largest models, and in [Winning a game: minimax](/course/open/search-minimax?lang=en), you worked out what a position is worth when each player wants the opposite of the other. Governments now speak of an AI race between such firms and their countries. In July 2025, the White House called its plan *Winning the AI Race: America's AI Action Plan*, and wrote: "Winning the AI race will usher in a new golden age of human flourishing". In 2017, the government of China set itself the goal of making China the world's main center of AI innovation by 2030. What does it mean to call this a race, and what does the word do to the ones who race? In this lesson, you look at the race between the US and China, at the moment in January 2025 when a Chinese lab came close fast, and at two proposals that take the race to its end: a Manhattan project for AGI, and deterrence by sabotage. Then you write a race as a game in code.

    **An everyday example.** Two shops on one street both stay open later and later, so that no customer goes to the other. If both closed at six, both would keep their customers and have their evenings back. Yet neither closes first, as the other might take its customers. Each shop does what is best for itself, and both end up worse off. In this lesson, you write that pattern as a game.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_nvidia = L.guess(
        "nvidia",
        question="In January 2025, the Chinese lab DeepSeek released its model R1. On 27 January, the shares of the chipmaker Nvidia fell. How much market value did Nvidia lose that day? Answer before you read on.",
        options={
            "small": "About 5.9 billion dollars",
            "mid": "About 59 billion dollars",
            "right": "About 589 billion dollars",
            "all": "About 5,890 billion dollars, more than the whole company was worth",
        },
        reveal="**About 589 billion dollars.** Nvidia's shares closed nearly 17% below their opening price, and the loss of market value was what Forbes called \"the biggest single-day loss for any company in history\". The plunge came after DeepSeek reported that it had trained a strong model for a small sum. What that sum includes, you read below.",
    )
    guess_nvidia
    return (guess_nvidia,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A race between states.** What follows is the state in December 2026. By the AI Index of Stanford University, the US leads in the largest models, and China is catching up. Its report of April 2025 counts: "In 2024, U.S.-based institutions produced 40 notable AI models, compared to China’s 15 and Europe’s three." The gap in quality closed fast: at the end of 2023, the best US model scored 17.5 percentage points above the best Chinese model on the knowledge test MMLU, and 31.6 points on the coding test HumanEval; at the end of 2024, the gaps were 0.3 and 3.7 points. In 2024, private investment in AI was 109.1 billion dollars in the US, nearly 12 times the 9.3 billion in China. China leads elsewhere: "China continues to lead in AI publications and patents." By the AI Index of 2026, US organizations released 50 notable models in 2025, and in the words of IEEE Spectrum, "China’s output is beginning to close the gap." Europe, with three such models in 2024, is far behind both.

        Both governments set goals. The State Council of China published its New Generation Artificial Intelligence Development Plan in July 2017: by 2030, China's AI should be world-leading, and China the world's main center of AI innovation, with a core AI industry worth more than 1 trillion yuan. In July 2025, the US answered with an action plan of more than 90 federal measures in three pillars: innovation, infrastructure, and international diplomacy and security. In the words of David Sacks, the adviser on AI of the White House: "To win the AI race, the U.S. must lead in innovation, infrastructure, and global partnerships."

        **The DeepSeek moment.** In December 2024, the Chinese lab DeepSeek described its model DeepSeek-V3. In its own words, the model "requires only 2.788M H800 GPU hours for its full training." At a rental price of 2 dollars per GPU hour, that comes to 5.576 million dollars, a small sum next to what the largest US labs spend. DeepSeek itself says what the sum leaves out: it counts the official training run only, "excluding the costs associated with prior research and ablation experiments on architectures, algorithms, or data." In January 2025, DeepSeek released its model R1, built to reason step by step, and the guess above showed what happened to the shares of Nvidia. The investor Marc Andreessen wrote on 26 January 2025: "Deepseek R1 is AI's Sputnik moment." Sputnik was the satellite with which the Soviet Union beat the US into space in 1957.

        **The race metaphor.** A race has a finish line and one winner, and what one runner wins, the others lose. In such a zero-sum game, every gain of a rival is a loss for you: the kind of game minimax works with. Taken that far, the metaphor leads to big projects. In November 2024, the U.S.-China Economic and Security Review Commission, which advises the US Congress, put this first in its annual report: "Congress should establish and fund a Manhattan Project-like program" "dedicated to racing and acquiring an Artificial General Intelligence (AGI) capability". Matt Chessen and Craig Martell, writing for RAND in April 2025, call that example a strategic mistake: "the Manhattan Project was a classified, military-led effort focused on a single-use case: building an atomic bomb". They add that "secretive, centralized AGI development would concentrate power in the hands of the few", and they point to the Apollo program, open and civilian, as a better example.

        A race also has a cost that no runner wants. When each side fears that the other will get there sooner, each may cut corners on safety to keep up: a race to the bottom. Hendrycks, Schmidt and Wang, in the paper below, put it this way: "A race for AI-enabled dominance endangers all states." And not every choice in AI is zero-sum. On 16 November 2024, Joe Biden and Xi Jinping agreed on one point at their meeting in Lima. In the words of the White House: "The two leaders affirmed the need to maintain human control over the decision to use nuclear weapons". Rivals in a race can still share an interest.

        **Deterrence by sabotage.** In March 2025, Dan Hendrycks, Eric Schmidt and Alexandr Wang proposed another answer in their paper *Superintelligence Strategy*. They call it **Mutual Assured AI Malfunction**, or MAIM: "a deterrence regime resembling nuclear mutual assured destruction (MAD)" "where any state's aggressive bid for unilateral AI dominance is met with preventive sabotage by rivals." Under mutual assured destruction, a nuclear power that struck first had to expect to be destroyed too. Under MAIM, a state that makes a bid for dominance through AI has to expect its rivals to disable the project, by means that range from "covert cyberattacks to potential kinetic strikes on datacenters". The authors see MAIM as the situation today, not as a plan for later: "MAIM already describes the strategic picture AI superpowers find themselves in." Their strategy has two more parts, nonproliferation and competitiveness, and to keep MAIM stable, they propose clear steps of escalation, AI data centers far from cities, and transparency into data centers.

        Critics doubt that it would work. Iskander Rehman, Karl Mueller and Michael Mazarr wrote for RAND in March 2025 that "it is unlikely that states will have a clear sense of when the moment has arrived to MAIM their opponent". They point to a difference with the nuclear age: "MAD did not seek to deter the development of weapons but instead their use". And training spread over many sites and countries may not need one place that a rival can hit. A threat that is vague and hard to carry out could make the race more dangerous instead of less: "The result could be a hair-trigger balance of AI terror."

        **What it means.** The race metaphor turns a competition into a game with one winner. Game theory, the mathematics of choices that depend on each other, looks at it more carefully. Write down what each outcome is worth to each side. For each choice of the rival, a side has a best answer: the choice that is worth the most to it. A pair of choices is stable when each is the best answer to the other, so that neither side gains by switching alone. In the race game of this lesson, going fast is the best answer to both choices of the rival, so both go fast and get 1 each, though both careful would give 3 each: a race to the bottom in four numbers. With more trust and less to gain from winning, both careful becomes stable too. MAIM works from the other end: if a sprint will be sabotaged, a sprint is worth less than waiting, and minimax says to wait.

        **From research to code.** The course writes the race as a game, with made-up numbers. `C.RACE[mine][theirs]` is what the outcome is worth to the side that chose `mine`, when the rival chose `theirs`. `best(payoff, theirs)` gives the best answer to the rival's choice `theirs` in a game `payoff`. `stable(payoff, a, b)` says whether the choices `a` and `b` are best answers to each other. And `value(tree, us)` gives, as in minimax, what a game tree such as `C.MAIM` is worth to the state at the top.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Two games as grids. Each row is your choice, each column the rival's, and each cell holds what the outcome is worth to you and then to the rival. A bold, underlined number is a best answer, and a framed cell is stable. In `C.RACE`, fast is the best answer in both columns, so only both fast is framed, at 1 each, while both careful would give 3 each. In `C.TRUST`, both careful and both fast are framed. Below, the tree of `C.MAIM`: after a sprint, the rival takes the smallest worth, −3, by sabotage, so a sprint is worth −3, and the state waits, for 0. The thick lines are the moves minimax picks.

        **The data in code.** `C.RACE` is `{"careful": {"careful": 3, "fast": 0}, "fast": {"careful": 5, "fast": 1}}`, and `C.TRUST` is `{"careful": {"careful": 5, "fast": 0}, "fast": {"careful": 3, "fast": 1}}`. `C.MAIM` is `{"wait": 0, "sprint": {"accept": 5, "sabotage": -3}}`: a number is a finished game, and a dictionary maps each move to the tree after it. `C.NO_MAIM` is the same tree without sabotage, and `C.SPREAD` the tree in which the state can spread its training after a sabotage. `C.TIE` and `C.THREE` are two more games for the check. `C.best`, `C.stable` and `C.value` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI race** | AY-EYE rays | the competition between countries, above all the US and China, and between firms, to build the most capable AI before the others | |
        | **Mutual Assured AI Malfunction** | MYOO-choo-ul uh-SHOORD AY-EYE mal-FUNK-shun | a deterrence idea of 2025: a state that makes a bid for dominance through AI must expect its rivals to sabotage the project, which should keep any state from trying; MAIM for short | `C.value(C.MAIM, True)` |
        """),
        L.watch_out("Counts of notable models and gaps on tests are snapshots: the AI Index chooses which models count, and the gaps change with each new model. This lesson gives the state in December 2026."),
        L.watch_out("The 5.576 million dollars of DeepSeek-V3 are the rented price of its final training run, not all that DeepSeek spent: research, earlier runs, chips and people are not in it."),
        L.watch_out("The games and trees in this lesson are the course's own, with made-up numbers. They show how the reasoning goes, not what states or labs will do."),
        L.watch_out("MAIM is the analysis of three authors, not the stated policy of any state, and its critics doubt that it would keep the peace."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To weigh a claim about the AI race:

        1. Ask who is racing: states, firms, or both.
        2. Ask what counts as winning, and whether there is a finish line at all.
        3. Write the choices as a game: what is each outcome worth to each side?
        4. Find each side's best answer to each choice of the other, and the pairs where neither wants to switch.
        5. Ask whether the game is zero-sum, or whether both sides can lose, or win, together.
        6. Give every number its date and its source, as the race changes fast.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Why would both sides go fast? The cell shows what both careful and both fast are worth in `C.RACE`. Then the best answer to a careful rival, and to a fast rival. Then what `C.MAIM` and `C.NO_MAIM` are worth to the state at the top. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.RACE["careful"]["careful"], C.RACE["fast"]["fast"])
    print(C.best(C.RACE, "careful"), C.best(C.RACE, "fast"))
    print(C.value(C.MAIM, True), C.value(C.NO_MAIM, True))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `3 1`: both careful is worth 3 to each side, both fast only 1. Yet `fast fast`: going fast is the best answer whether the rival stays careful or not, so both go fast. `0 5`: with sabotage, the state does best by waiting; without it, a sprint is worth 5. In Exercise 1, you write `best`; in Exercise 2, `stable`; and in Exercise 3, `value`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_best():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The best answer

        `best(payoff, theirs)` gives the choice that is worth the most to you when the rival chooses `theirs`. `payoff` is a game such as `C.RACE`: `payoff[mine][theirs]` is what your choice `mine` is worth when the rival chooses `theirs`. `choice` starts at `"careful"`, and `for mine in payoff:` goes through your choices in order. When `mine` is worth more than the `choice` so far, it becomes the new `choice`; when two are worth the same, the earlier one stays. `return choice` gives it back. Replace the `...` with a condition that is true when `mine` is worth more than `choice`, against `theirs`.

        The check calls `best(C.RACE, "careful")`, which should give `"fast"`. Then `best(C.TRUST, "careful")`, which should give `"careful"`. Then more cases, with `C.THREE`, a game of three choices, and `C.TIE`, a game with ties, among them.
        """),
        L.task("Make `best` give the choice that is worth the most against `theirs`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best():
    box_best = L.code_box("best", lines=7)
    box_best
    return (box_best,)


@app.cell(hide_code=True)
def check_best(box_best):
    result_best = L.check("best", box_best.value)
    result_best
    return (result_best,)


@app.cell(hide_code=True)
def hints_best():
    L.hints(
        "best",
        [
            "`payoff[mine][theirs]` is what your choice `mine` is worth against `theirs`, and `payoff[choice][theirs]` what the best choice so far is worth. `>` is true only when the left side is larger. When should `mine` take the place of `choice`?",
            "Check by hand: in `best(C.RACE, \"careful\")`, `choice` starts at `\"careful\"`, worth 3; then `\"fast\"` is worth 5, more than 3, so it takes over. A hidden case is `best(C.TIE, \"careful\")`: both choices are worth 2, so `\"careful\"` stays, and it should give `\"careful\"`.",
            "`        if payoff[mine][theirs] > payoff[___][theirs]:`",
        ],
        why="`payoff[mine][theirs] > payoff[choice][theirs]` is true when your choice `mine` is worth more against the rival's choice than the best choice so far, so `choice` ends as the choice worth the most, and on a tie the earlier one stays, as `>` is not true for two equal numbers.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stable():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Where nobody wants to switch

        `stable(payoff, a, b)` says whether a pair of choices is stable: you choose `a`, the rival chooses `b`, and both play the same game `payoff`, each from its own side. The pair is stable when `a` is the best answer to `b`, and `b` the best answer to `a`, so that neither side gains by switching alone. The box has the course's `best`. Replace the `...` with a condition that is `True` when both choices are best answers to each other.

        The check calls `stable(C.RACE, "fast", "fast")`, which should give `True`. Then `stable(C.RACE, "careful", "fast")`, which should give `False`. Then more cases, with both careful in `C.TRUST` among them.
        """),
        L.task("Make `stable` say whether `a` and `b` are best answers to each other."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stable():
    box_stable = L.code_box("stable", lines=3)
    box_stable
    return (box_stable,)


@app.cell(hide_code=True)
def check_stable(box_stable):
    result_stable = L.check("stable", box_stable.value)
    result_stable
    return (result_stable,)


@app.cell(hide_code=True)
def hints_stable():
    L.hints(
        "stable",
        [
            "`best(payoff, b)` is the best answer to `b`, and `best(payoff, a)` the best answer to `a`. `==` checks whether two values are the same, and `and` is true only when both sides of it are true. Which two checks must both hold?",
            "Check by hand: in `stable(C.RACE, \"careful\", \"fast\")`, the best answer to `\"fast\"` is `\"fast\"`, not `\"careful\"`, so the pair is not stable. A hidden case is `stable(C.TRUST, \"careful\", \"careful\")`: on both sides, the best answer to `\"careful\"` is `\"careful\"`, so it should give `True`.",
            "`    return best(payoff, b) == a ___ best(payoff, a) == b`",
        ],
        why="`best(payoff, b) == a and best(payoff, a) == b` is true only when `a` is the best answer to `b` and `b` the best answer to `a`, so neither side gains by switching alone, and the pair is stable.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_value():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Sprint or wait?

        `value(tree, us)` gives what a game tree is worth to the state at the top, as minimax does. `tree` is either a number, the worth of a finished game, or a dictionary that maps each move to the tree after it, such as `C.MAIM`. `us` is `True` when the state is to move, and `False` when the rival is. `type(tree) != dict` is true when `tree` is not a dictionary: then the game is over, and the function gives back its worth. Otherwise, `for move in tree:` goes through the moves, and `values.append(...)` adds the worth of the tree after each move to the list `values`; after a move, the other side is to move. The state takes `max(values)`, and the rival `min(values)`. Replace the `...` with the worth of the tree after `move`.

        The check calls `value(C.MAIM, True)`, which should give `0`. Then `value(C.NO_MAIM, True)`, which should give `5`. Then more cases, with `C.SPREAD` and a tree in which the rival moves first among them.
        """),
        L.task("Make `value` give the worth of the tree after each move, with the other side to move."),
    ])
    return


@app.cell(hide_code=True)
def exercise_value():
    box_value = L.code_box("value", lines=10)
    box_value
    return (box_value,)


@app.cell(hide_code=True)
def check_value(box_value):
    result_value = L.check("value", box_value.value)
    result_value
    return (result_value,)


@app.cell(hide_code=True)
def hints_value():
    L.hints(
        "value",
        [
            "`tree[move]` is the tree after `move`, and a call such as `value(x, y)` works out the worth of a smaller tree, the way minimax calls itself. `us` says whether the state is to move, and `not us` turns `True` into `False` and back. `values.append(x)` adds `x` to the list. What goes into the call?",
            "Check by hand: in `value(C.MAIM, True)`, the tree after `\"sprint\"` has the rival to move, and the rival takes the smaller of 5 and −3, which is −3. The state then takes the larger of 0 and −3, which is 0. A hidden case is `value(C.SPREAD, True)`: after a sabotage, the state moves again and takes 2, so it should give `2`.",
            "`        values.append(value(tree[___], ___ us))`",
        ],
        why="`value(tree[move], not us)` gives the worth of the tree after `move`, with the other side to move, so the state and the rival take turns down the tree to the finished games, as in minimax.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Which idea is it?

    Two states both build data centers for very large AI models. Each lets the other know: if you make a bid for an AI that could dominate us, we will disable your data centers, with cyberattacks first. So far, neither has made the bid.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What is this called?",
        options={
            "manhattan": "A Manhattan project for AGI",
            "right": "Mutual Assured AI Malfunction: deterrence by the threat of sabotage",
            "bottom": "A race to the bottom: each state cuts its safety measures to keep up with the other, whatever the risk",
            "treaty": "A treaty that limits the size of models",
        },
        correct="right",
        why={
            "right": "Right: each state threatens to sabotage a bid for dominance, and as long as both believe the threat, neither makes the bid. What happens when a state cannot tell whether the other has crossed the line?",
            "manhattan": "A Manhattan project is one large project to get to AGI first, and here, both states hold back. What do you call holding a rival back with the threat of sabotage?",
            "bottom": "In a race to the bottom, both sides cut corners to keep up, and here, both hold back under a threat. What do you call that threat?",
            "treaty": "Nothing here limits the size of models: each state only says what it will do. What do you call deterrence by the threat of sabotage?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who holds the power? Compute, data, talent and data power](/course/open/soc-concentration?lang=en), you measured how few firms hold the power in AI; here, those firms and their countries race each other. In [Winning a game: minimax](/course/open/search-minimax?lang=en), you wrote minimax for a game in which what one player wins, the other loses; here, your `value` used it for a tree of deterrence, and your `best` and `stable` showed a game that is not zero-sum: in `C.RACE`, both sides go fast and get 1 each, though both careful would give 3 each. With sabotage on the table, a sprint is worth less than waiting. Next on the route of this domain comes *Someone else's computer: the cloud*: renting compute from a provider, and why it matters in which country the data center stands and whose law applies.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_best, result_stable, result_value):
    L.wrap_up(result_best, result_stable, result_value, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
