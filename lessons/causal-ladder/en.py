# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson causal-ladder. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("causal-ladder", "en")
    C = L.checks   # the town, its rule, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Two columns together: an association is not a cause](/course/open/data-two-columns?lang=en) and [Learning a number with Bayes: prior, likelihood and posterior](/course/open/prob-grid-posterior?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fires():
    quick_fires = L.choice(
        "quick-fires",
        question="In a city, the fires with more fire trucks do more damage. What is the most likely reason?",
        options={
            "right": "Bigger fires bring more trucks and do more damage",
            "trucks": "The trucks cause the damage",
            "after": "The damage calls more trucks afterwards",
            "water": "The trucks, because firefighters break doors and spray water, and more of them do more of it",
        },
        correct="right",
        why={
            "right": "The size of the fire is a confounder: it drives both columns. Sending fewer trucks would not make fires smaller. This lesson measures how much of such an association is a cause.",
            "trucks": "Would a big fire do less damage with fewer trucks? What drives both the number of trucks and the damage? See [Two columns together: an association is not a cause](/course/open/data-two-columns?lang=en).",
            "after": "The trucks are sent when the fire starts, before the damage is known. What decides how many go? See [Two columns together: an association is not a cause](/course/open/data-two-columns?lang=en).",
            "water": "Some damage may come from the work itself, but what makes both columns large at once? See [Two columns together: an association is not a cause](/course/open/data-two-columns?lang=en).",
        },
    )
    quick_fires
    return (quick_fires,)


@app.cell(hide_code=True)
def quick_check_pills():
    quick_pills = L.choice(
        "quick-pills",
        question="A new pill helped 9 of 10 patients, an old one 85 of 100. With a flat prior on a grid, which one is clearly better?",
        options={
            "right": "Neither: the interval of 9 of 10 is wide and holds that of the other",
            "new": "The new one: 90 % is more than 85 %",
            "old": "The old one: it helped more patients",
            "peak": "The new one, because its posterior is highest at 0.9 and the posterior of the old one at 0.85, so the new one wins",
        },
        correct="right",
        why={
            "right": "After 9 of 10, the 90 % credible interval runs from about 0.64 to 0.97: wide enough to hold the whole interval of 85 of 100. This lesson asks another question: even with many patients, does a comparison show what the pill itself does?",
            "new": "With 10 patients, how sure is 90 %? What does the credible interval say? See [Learning a number with Bayes: prior, likelihood and posterior](/course/open/prob-grid-posterior?lang=en).",
            "old": "More patients make the interval of the old pill narrow, but does that make the old pill better? See [Learning a number with Bayes: prior, likelihood and posterior](/course/open/prob-grid-posterior?lang=en).",
            "peak": "The peak is only the most believable share. How wide is the interval around it after 10 patients? See [Learning a number with Bayes: prior, likelihood and posterior](/course/open/prob-grid-posterior?lang=en).",
        },
    )
    quick_pills
    return (quick_pills,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A model learns from data what goes together: people who buy this also buy that, scans with this spot often come with that disease. A decision asks something else: what happens if we change something? Give everyone a pill, close a road, raise a price. Data can show a strong association while the change does little, or the other way around. This lesson climbs a ladder of three kinds of questions, and shows which ones data you only watch can answer.

    **An everyday example.** The rooster crows every morning just before the sun comes up. Watching says the two go together. Lock the rooster up for a morning, and the sun rises anyway: changing something shows that the crowing does not cause the sunrise.
    """)
    return


@app.cell(hide_code=True)
def predict_everyone():
    guess_everyone = L.guess(
        "everyone",
        question="In the town of this lesson, the people who take a vitamin pill score 7.6 points higher on a fitness test than the people who do not. If everyone in the town took the pill, how much would the average score rise?",
        options={
            "right": "By less than 7.6",
            "same": "By 7.6",
            "double": "By about 15",
            "more": "By more than 7.6, because the people who do not take it yet have the most to gain",
        },
        reveal="**By 3.2.** In this town, sporty people take the pill more often, and they score higher anyway. Part of the 7.6 comes from sport, not from the pill. This lesson pulls the two apart.",
    )
    guess_everyone
    return (guess_everyone,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three rungs.** The computer scientist Judea Pearl sorts questions about causes into the three rungs of a ladder, the **ladder of causation**. The first rung is seeing: what goes together with what? The second is doing: what happens if I change something? The third is imagining: what would have happened if things had gone otherwise? Each rung needs more than the one below it, and data you only watch reaches the first.

        **The town.** This lesson uses a town of 2,000 made-up people, and you know its rule, because the course made it. 40 % of the people are sporty, and they score 10 points higher on a fitness test anyway. A vitamin pill adds 4 points for someone without sport and 2 for someone with sport, who is fit already. Sporty people take the pill more often: 70 % of them, against 20 % of the rest. Everyone also gets some luck, the `noise`. In code, the fitness of a person is `world(pill, sporty, noise)`, which works out `60 + (4 - 2 * sporty) * pill + 10 * sporty + noise`.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Seeing.** Compare the people who took the pill with the rest: 69.8 against 62.2, a difference of 7.6. But most people with the pill are sporty, and sporty people score higher anyway. The comparison mixes the pill with sport: sport is a confounder.

        **Doing.** An **intervention** sets the pill from outside, for everyone, whatever each person would have chosen. Pearl writes it as do(pill = 1). In the town you can do it twice: give everyone the pill, then no one, and compare the means: 3.20. That is the effect of the pill itself, on average over this town.

        **A coin.** In the real world nobody can run the same town twice. A **randomized controlled trial** lets chance decide who gets the pill: a coin for each person. Sport then has no say in who takes it, so the two groups differ in the pill alone, apart from chance. Seeing in the town of the coin gives 3.20 as well.

        **Imagining.** Sam took the pill, does no sport and scores 71.6. What would Sam have scored without the pill? A question about one person and a choice that was not made is a **counterfactual**. No experiment answers it, because Sam lived only one way. The rule of the town does: without the pill, Sam would have had 4 points less, 67.6.
        """),
        L.watch_out("A coin experiment gives the average effect over a group: 3.20 here. For one person the effect can differ: 4 points without sport, 2 with sport. The third rung needs a model of how the outcome comes about, not only more data."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **ladder of causation** | Pearl's three rungs of questions about causes: seeing, doing and imagining | most machine learning stays on the first rung |
    | **intervention** | setting a cause from outside, whatever each person would have chosen; written do(pill = 1) | give everyone the pill |
    | **counterfactual** | a question about what would have happened with a choice that was not made | Sam without the pill |
    | `fitness[took == 1]` | the values of `fitness` where `took == 1` is `True`: one `True` or `False` per person picks | the fitness of everyone with the pill |
    | `world(1, sporty, noise)` | the 1 counts for every person in the arrays `sporty` and `noise` | the fitness of everyone with the pill |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you climb the ladder with a world you can simulate:

    1. Seeing: compare the mean outcome of the people with the cause and without it.
    2. Doing: set the cause for everyone, then for no one, and compare the means. Without a simulation, let a coin decide who gets the cause.
    3. Imagining: take one person, change the cause in the rule of the world, and keep the rest of that person the same.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 for six people of a smaller town, and the same comparison for sport. Run the cell.
    """)
    return


@app.cell
def example_six():
    import numpy as np

    took = np.array([1, 1, 1, 0, 0, 0])
    sporty = np.array([1, 1, 0, 1, 0, 0])
    fitness = np.array([72.0, 70.0, 62.0, 71.0, 60.0, 58.0])
    print(fitness[took == 1].mean(), fitness[took == 0].mean())
    print(fitness[sporty == 1].mean(), fitness[sporty == 0].mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The three people with the pill score 68.0 on average, the three without 63.0: 5 points apart. But two of the three with the pill are sporty, against one of the three without, and the sporty people score 71.0 against 60.0. Part of the 5 points is sport, and from these six numbers alone nobody can say how much.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_seeing():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Seeing

        `seeing(took, fitness)` takes two arrays of the same length: `took`, 1 for everyone who took the pill and 0 for the rest, and `fitness`, the score of each person. Replace the two `...`: `with_pill`, the fitness of everyone who took the pill, and `without`, the fitness of everyone who did not. The last line, `return with_pill.mean() - without.mean()`, compares the means.

        `TOOK` and `FITNESS` hold the 2,000 people of the town. The check calls `seeing(TOOK, FITNESS)`, and about 7.63 must come back. Then five more, among them the town of the coin and the six people of the worked example.
        """),
        L.task("Compare the mean fitness of the people with the pill and without it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seeing():
    box_seeing = L.code_box("seeing", lines=4)
    box_seeing
    return (box_seeing,)


@app.cell(hide_code=True)
def check_seeing(box_seeing):
    result_seeing = L.check("seeing", box_seeing.value)
    result_seeing
    return (result_seeing,)


@app.cell(hide_code=True)
def hints_seeing():
    L.hints(
        "seeing",
        [
            "In the worked example, `fitness[took == 1]` picked the fitness of the three people with the pill.",
            "`took == 0` is `True` for everyone without the pill. It goes between the square brackets of `fitness` as well.",
            "`    with_pill = fitness[took == 1]` and `    without = fitness[___]`",
        ],
        why="`fitness[took == 1]` keeps the fitness of everyone with the pill, and `fitness[took == 0]` the fitness of everyone without: in the town, their means are 7.63 apart.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_doing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Doing

        `doing(sporty, noise)` takes the sport and the luck of every person, and plays the town twice with its rule `world`: once with the pill for everyone, once for no one. `world(1, sporty, noise)` gives the fitness of every person with the pill, in one array. Replace the two `...`: `everyone`, the mean fitness if everyone takes the pill, and `no_one`, the mean fitness if no one does. The last line, `return everyone - no_one`, gives the effect of the pill.

        `SPORTY` and `NOISE` hold the sport and the luck of the 2,000 people of the town. The check calls `doing(SPORTY, NOISE)`, and `3.203` must come back. Then four more, among them a town without sporty people.
        """),
        L.task("Play the town with the pill for everyone and for no one, and compare the means."),
    ])
    return


@app.cell(hide_code=True)
def exercise_doing():
    box_doing = L.code_box("doing", lines=4)
    box_doing
    return (box_doing,)


@app.cell(hide_code=True)
def check_doing(box_doing):
    result_doing = L.check("doing", box_doing.value)
    result_doing
    return (result_doing,)


@app.cell(hide_code=True)
def hints_doing():
    L.hints(
        "doing",
        [
            "In the new words, `world(1, sporty, noise)` gave the fitness of everyone with the pill: one number per person.",
            "An array has a method that gives its mean: `.mean()`. For no one, the first value of `world` is 0.",
            "`    everyone = world(1, sporty, noise).mean()` and `    no_one = world(___, sporty, noise).mean()`",
        ],
        why="`world(1, sporty, noise).mean()` is the mean fitness of the town if everyone takes the pill, and `world(0, sporty, noise).mean()` if no one does: 3.20 apart, less than half of the 7.63 that seeing gave.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### When sport decides who takes the pill

    Move the slider: the chance that a sporty person takes the pill. The rest keep a chance of 0.2. See what seeing gives, and what the coin and doing give. Once your `seeing` and `doing` pass their checks, the picture uses your own functions.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_p = mo.ui.slider(steps=C.P_STEPS, value=0.7, show_value=True, label="Chance that a sporty person takes the pill")
    explore_p
    return (explore_p,)


@app.cell(hide_code=True)
def explore_picture(box_doing, box_seeing, explore_p):
    mo.Html(C.explore_html(explore_p.value, L.lang, C.learner_fn("seeing", box_seeing.value),
                           C.learner_fn("doing", box_doing.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    At 0.2, sporty people take the pill as often as the rest, and seeing comes close to doing: 3.48 against 3.20, the rest is chance. The more sport decides who takes the pill, the further seeing drifts off: 9.21 at 0.9. The coin and doing stay at 3.20, because in both, sport has no say in who takes the pill.

    ### Exercise 3. Why the coin works
    """)
    return


@app.cell(hide_code=True)
def choice_coin_cell():
    choice_coin = L.choice(
        "coin",
        question="In the town of the coin, a coin decides for each person whether they take the pill. Why does seeing there give the effect of the pill itself, 3.20?",
        options={
            "right": "The coin, not sport, decides who takes the pill",
            "fewer": "Fewer sporty people take part",
            "better": "The coin makes the pill work better",
            "luck": "It only works by luck: with another coin the two groups would differ again by about 7.6",
        },
        correct="right",
        why={
            "right": "The coin pays no attention to sport, so about 40 % of both groups is sporty, and the groups differ in the pill alone, apart from chance. This is what makes a randomized controlled trial work.",
            "fewer": "The town of the coin has the same 2,000 people, with the same sport. What changes is who takes the pill: what decides that now?",
            "better": "The rule of the town stays the same: 4 points without sport, 2 with sport. What changed is who takes the pill: what decides that?",
            "luck": "Another coin would give a slightly different number, but close to 3.20, not 7.6. Does a coin look at sport?",
        },
    )
    choice_coin
    return (choice_coin,)


@app.cell(hide_code=True)
def text_exercise_instead():
    mo.vstack([
        mo.md(r"""
        ### Exercise 4. Imagining

        `instead(fitness, took, sporty)` takes one person: the fitness the person had, 1 or 0 for the pill, and 1 or 0 for sport. It gives the fitness with the other choice. The first line, `effect = 4 - 2 * sporty`, is what the pill adds for this person: 4 without sport and 2 with sport. Replace the two `...`: for someone who took the pill, the fitness without it, and for someone who did not, the fitness with it.

        The check calls `instead(71.6, 1, 0)`: Sam, and `67.6` must come back. Then five more, among them someone of every mix of pill and sport.
        """),
        L.task("Give one person the other choice, and keep the rest of the person the same."),
    ])
    return


@app.cell(hide_code=True)
def exercise_instead():
    box_instead = L.code_box("instead", lines=5)
    box_instead
    return (box_instead,)


@app.cell(hide_code=True)
def check_instead(box_instead):
    result_instead = L.check("instead", box_instead.value)
    result_instead
    return (result_instead,)


@app.cell(hide_code=True)
def hints_instead():
    L.hints(
        "instead",
        [
            "Sam took the pill and does no sport: without the pill, Sam would have had `effect` points less, 4.",
            "Someone who did not take the pill would have had `effect` points more with it. Sport and luck stay as they were.",
            "`        return fitness - effect` and `    return fitness ___ effect`",
        ],
        why="`fitness - effect` takes the pill away from someone who took it, and `fitness + effect` gives it to someone who did not, with sport and luck left as they were: Sam goes from 71.6 to 67.6.",
    )
    return


@app.cell(hide_code=True)
def text_rung():
    mo.md(r"""
    Your `instead` answered a question about one person. The ladder sorts such questions by what they need.

    ### Exercise 5. Which rung?
    """)
    return


@app.cell(hide_code=True)
def choice_rung_cell():
    choice_rung = L.choice(
        "rung",
        question="Which question is on the third rung, imagining?",
        options={
            "right": "Would Sam score lower now if Sam had not taken the pill?",
            "seeing": "Do people with the pill score higher than people without?",
            "doing": "How much would the town gain if everyone took the pill?",
            "within": "Do sporty people who take the pill score higher than sporty people who do not take it?",
        },
        correct="right",
        why={
            "right": "A question about one person and a choice that was not made: a counterfactual. A model of the town answers it, and no experiment can.",
            "seeing": "This question compares two groups as they are. Which rung only watches?",
            "doing": "This question sets the pill for everyone: an intervention. Which rung is that?",
            "within": "This compares groups as they are, within sport. It still watches: which rung asks about a choice that was not made?",
        },
    )
    choice_rung
    return (choice_rung,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    The computer scientist Judea Pearl worked out a mathematics of causes, with do(X) for an intervention, and received the Turing Award for 2011 for work on probabilistic and causal reasoning. In *The Book of Why* (2018), written with the science writer Dana Mackenzie, Pearl lays out the ladder of causation for a wide audience. Letting chance decide who gets a treatment is much older: in 1948 the British Medical Research Council published a trial of streptomycin against tuberculosis in which random numbers decided which patients got the drug, an early randomized controlled trial in medicine that is still cited as a model.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Two columns together: an association is not a cause](/course/open/data-two-columns?lang=en) found a confounder by looking per group; here a town with a known rule showed how much of an association is the cause itself, and a coin got the same answer without knowing the rule. [Learning a number with Bayes: prior, likelihood and posterior](/course/open/prob-grid-posterior?lang=en) learned a share from data; data you only watch stays on the first rung, however much of it there is. The next lesson, *Confounder, mediator or collider: reading a causal diagram*, draws what causes what, and shows when comparing within groups helps and when it hurts.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_coin, choice_rung, result_doing, result_instead, result_seeing):
    L.wrap_up(result_seeing, result_doing, choice_coin, result_instead, choice_rung)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
