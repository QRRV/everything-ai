# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-dreyfus-and-embodiment. Route: course/route/lessen/mens.yaml. Checks, the drives and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-dreyfus-and-embodiment", "en")
    C = L.checks   # the course's rule book, its 16 situations, the remembered drives and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [The frame problem](/course/open/phil-frame-problem?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_frame():
    quick_frame = L.choice(
        "quick-frame",
        question="In the course's blocks world, `apply` copied every fact that an action did not change. Which problem did that one line get around, in a tidy world?",
        options={
            "grounding": "The symbol grounding problem: what the symbols of the world mean",
            "right": "The narrow frame problem: a frame axiom for every action and every fact it leaves alone",
            "count": "Counting how many actions a world of 3 blocks has",
            "wide": "The wider frame problem too, since a robot that copies every unchanged fact also knows which consequences of its plan matter",
        },
        correct="right",
        why={
            "right": "In a tidy world where every action says what it changes, one line keeps the rest: the default Shanahan calls the common sense law of inertia. This lesson is about the problem Dreyfus saw behind the wider frame problem: knowing what is relevant.",
            "grounding": "Symbol grounding asks where symbols get their meaning; `apply` was about what an action leaves unchanged. Which rules did the one line replace? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
            "count": "`C.actions(3)` counted the actions; `apply` worked out the state after one of them. What did it keep? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
            "wide": "R2D1 knew what its actions changed, and still sat outside the room sorting consequences into relevant and irrelevant ones. Which problem did the one line leave open? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
        },
    )
    quick_frame
    return (quick_frame,)


@app.cell(hide_code=True)
def quick_check_keys():
    quick_keys = L.choice(
        "quick-keys",
        question="`apply` went through a dictionary with `for fact in state:`. With `rules = {10: 2, 20: 3, 30: 4}`, what does `for threshold in rules:` go through?",
        options={
            "values": "`2`, `3` and `4`: the values",
            "right": "`10`, `20` and `30`: the keys, in the order they were written",
            "pairs": "The pairs `(10, 2)`, `(20, 3)` and `(30, 4)`",
            "sorted": "The keys, but sorted from large to small, since a dictionary keeps its keys in an order of its own and not in the written one",
        },
        correct="right",
        why={
            "right": "A `for` over a dictionary goes through its keys, in the order they were put in, as `for fact in state:` did in the blocks world. `rules[threshold]` then gives the value of each key: here, a gear.",
            "values": "`for fact in state:` gave the names of the facts, such as `\"C on\"`, not what they held. What are the names in `rules`? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
            "pairs": "In `apply`, `fact` was one name, and `state[fact]` gave its value. Which half of each pair does the `for` give? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
            "sorted": "`for fact in state:` went through the facts of `C.START` in the order they were written: `\"A on\"` first. Which order does `rules` keep? See [The frame problem](/course/open/phil-frame-problem?lang=en).",
        },
    )
    quick_keys
    return (quick_keys,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Symbolic AI bet that thinking is following rules with symbols. Hubert Dreyfus, a philosopher, argued in 1972 that human expertise does not work that way: an expert does not look up a rule but responds to the whole situation, with a body, in a world. Philosophers of embodied and situated cognition make a similar point. In this lesson, you write a novice's rule and an expert's memory of whole situations, and see where the rule goes wrong.

    **An everyday example.** In a room where you work, you do not check every object to find out what matters. Most of the room you simply ignore; but when it gets too warm, the window catches your eye. Dreyfus used this kind of example: what is relevant shows itself in the situation, without a rule that lists it.
    """)
    return


@app.cell(hide_code=True)
def predict_stalls():
    guess_stalls = L.guess(
        "stalls",
        question="The course's rule book shifts to 2nd gear at speed 10, 3rd at 20 and 4th at 30, whatever the road. The course's world has 16 situations: four speeds, on a flat road or a hill, with a light or a heavy load. On a hill or with a heavy load, the gear that works is lower. In how many situations does the rule pick a gear that is too high, so the car stalls?",
        options={
            "zero": "0: a rule from an instructor always works",
            "right": "9: every speed from 10 up, on a hill or with a heavy load",
            "all": "16: every situation, since a rule that reads only the speedometer is wrong on every road and with every load",
            "three": "3: one for each row with a hill or a heavy load",
        },
        reveal="**9: every speed from 10 up, on a hill or with a heavy load.** The rule gives the same gears in all four rows: 1, 2, 3 and 4. On a flat road with a light load those work; in the other three rows, the gear that works is lower from speed 10 up, so the rule stalls 3 times in each.",
    )
    guess_stalls
    return (guess_stalls,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What computers can't do.** Hubert Dreyfus taught philosophy at MIT in the 1960s, and students from the AI Lab came to the course on Heidegger. In 1963, Dreyfus was invited to evaluate the work of Allen Newell and Herbert Simon, and found that AI researchers "were hard at work turning rationalist philosophy into a research program": thinking as calculating with rules and symbols. A paper for the RAND Corporation, "Alchemy and Artificial Intelligence", followed in 1965, and the book "What Computers Can't Do" in 1972. In the book, Dreyfus wrote: "The meaningful objects . . . among which we live are not a model of the world stored in our mind or brain; they are the world itself".

        **Relevance.** Looking back in 2007, Dreyfus wrote that "the real problem wasn't storing millions of facts; it was knowing which facts were relevant in any given situation." That is the wider problem of [The frame problem](/course/open/phil-frame-problem?lang=en), and Dreyfus held that "the frame problem remains unsolved." Programs of the 1960s and early 1970s got around it in micro-worlds, where the few features that might matter were fixed in advance.

        **Novice and expert.** Hubert Dreyfus and Stuart Dreyfus described five stages of skill: novice, advanced beginner, competent, proficient and expert, in the book "Mind Over Machine" (1986). A novice learns rules on features that need no context, "rules such as shift to 2nd gear when the speedometer needle points to 10", followed "just like a computer following a program". But "A car stalls if one shifts too soon on a hill or when the car is heavily loaded". An advanced beginner learns from examples: "Shift up when the motor sounds like it is racing and down when it sounds like it is straining." An expert no longer follows rules at all: "What must be done, simply is done." By one estimate they cite, "an expert chess player can distinguish roughly 100,000 types of positions".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Embodied and situated cognition.** Philosophers and cognitive scientists took up the body. In the Stanford Encyclopedia of Philosophy, Robert Wilson and Lucia Foglia write: "Cognition is embodied when it is deeply dependent upon features of the physical body of an agent, that is, when aspects of the agent's body beyond the brain play a significant causal or physically constitutive role in cognitive processing." One of their examples: "We typically gesture when we speak to one another, and gesturing facilitates not just communication but language processing itself". "The Embodied Mind" (1991), by Francisco Varela, Evan Thompson and Eleanor Rosch, built on the philosopher Maurice Merleau-Ponty. Wilson and Foglia place embodied cognition within situated cognition: thinking that depends on the world around the thinker, such as a note on the door that does part of the remembering. Dreyfus's classroom is situated too: "if it gets too warm, the windows solicit us to open them."

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **embodied cognition** | em-BOD-eed cog-NISH-un | the view that thinking depends on having a body that acts in the world, not only on a brain that processes symbols; related views stress the situation (situated cognition) or the interaction (enactive cognition) | — |
        | **situated cognition** | SICH-oo-ay-tid cog-NISH-un | the view that thinking depends on the situation a thinker is in and the things in it, such as tools, notes and other people, not only on what happens in a head | — |
        """),
        L.watch_out("The course's expert still compares a list of features: speed, road and load. Dreyfus would say that is where it falls short: \"Engine sounds cannot be adequately captured by a list of features\", and what an expert sees is not a list at all."),
        L.watch_out("Dreyfus aimed the critique at symbolic AI: programs built from rules and symbols, which John Haugeland called Good Old Fashioned AI, or GOFAI."),
        L.watch_out("Embodied cognitive science is not one theory: the Stanford Encyclopedia calls it \"a loose-knit family of research programs\", and how much the body matters for thinking is still argued about."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Compare a rule with a memory of whole situations:

    1. Write the novice's rule: one feature that needs no context, such as the speed, and a threshold for each action.
    2. Run the rule in every situation and mark where it goes wrong.
    3. Describe each remembered situation with all its features, and the action that worked there.
    4. For a new situation, take the action of the remembered situation that matches it in the most features.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.RULES` is the course's rule book: from a speed on, a gear. `C.SITUATIONS` holds the 16 situations of the pictures, and `C.MEMORY` the expert's remembered drives, one for each situation, with the gear that worked. Run the cell.
    """)
    return


@app.cell
def example_drive():
    print(C.RULES)
    print(C.SITUATIONS[14])
    print(C.MEMORY[14])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Situation 14 is speed 20 on a hill with a heavy load. The rule book gives 3rd gear from 20 on, and the remembered drive says that 1st gear worked there. In Exercise 1, you write the rule; in Exercise 2, how well a remembered drive matches a situation.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_novice():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The novice's rule

        `novice(speed, rules)` gives the gear the rule book `rules` sets for a speed. `rules` is a dictionary from a speed to a gear: `{10: 2, 20: 3, 30: 4}` means 2nd gear from 10 on, 3rd from 20 on and 4th from 30 on. `gear` starts at 1. The `for` goes through each `threshold` in `rules`, in order, and `gear = rules[threshold]` sets the gear of that rule. At the end, `return gear` gives the gear. Replace the `...` with the condition for a rule: the speed has reached its threshold.

        The check calls `novice(10, {10: 2})`, which should give `2`: the rule from Dreyfus, 2nd gear when the needle points to 10. And `novice(25, {10: 2, 20: 3, 30: 4})`, which should give `3`. Then other speeds and rule books. The picture shows your gears in the course's 16 situations.
        """),
        L.task("Shift to the gear of each rule whose threshold the speed has reached."),
    ])
    return


@app.cell(hide_code=True)
def exercise_novice():
    box_novice = L.code_box("novice", lines=7)
    box_novice
    return (box_novice,)


@app.cell(hide_code=True)
def check_novice(box_novice):
    result_novice = L.check("novice", box_novice.value)
    result_novice
    return (result_novice,)


@app.cell(hide_code=True)
def hints_novice():
    L.hints(
        "novice",
        [
            "`speed` is the speed of the car and `threshold` the speed of one rule. Which comparison of `speed` and `threshold` tells that the speed has reached it, so that the `if` lets the rule set the gear?",
            "Work out the second case by hand: at speed 25, the rules for 10 and 20 have been reached and the rule for 30 not yet. Which gear does the last rule reached set?",
            "`        if ___:`",
        ],
        why="`speed >= threshold` holds for each rule the speed has reached, and the last one sets the gear. The rule reads only the speedometer: in the picture, it gives the same gears on a hill with a heavy load as on a flat road, and the car stalls in 9 of the 16 situations.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_matches():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Recall a whole situation

        `matches(case, situation)` counts the features in which a remembered drive `case` agrees with a new `situation`. Both are dictionaries with a speed, a road and a load; a remembered drive also holds the gear that worked, which the count leaves out, since the `for` goes through the features of `situation` only. `count` starts at 0. For each `feature` in `situation`, `count = count + 1` adds one, and `return count` gives the total. Replace the `...` with the condition for a match: `case` and `situation` have the same value for `feature`.

        The check calls `matches({"speed": 15, "road": "hill", "load": "light"}, {"speed": 15, "road": "flat", "load": "light"})`, which should give `2`, and `matches({"speed": 25, "road": "flat", "load": "heavy", "gear": 2}, {"speed": 35, "road": "hill", "load": "heavy"})`, which should give `1`. Then other drives. The picture shows the gear the course's expert recalls with your `matches`: the gear of the remembered drive that matches each situation best.
        """),
        L.task("Count a feature when the drive and the situation agree on it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_matches():
    box_matches = L.code_box("matches", lines=7)
    box_matches
    return (box_matches,)


@app.cell(hide_code=True)
def check_matches(box_matches):
    result_matches = L.check("matches", box_matches.value)
    result_matches
    return (result_matches,)


@app.cell(hide_code=True)
def hints_matches():
    L.hints(
        "matches",
        [
            "`case[feature]` is the value of `feature` in the remembered drive, and `situation[feature]` the value in the new situation. Which comparison after `if` tells that the two agree?",
            "Work out the first case by hand: the speeds are both 15, the roads differ, and the loads are both light. How many features agree?",
            "`        if ___:`",
        ],
        why="`case[feature] == situation[feature]` counts the features in which the two agree. With it, the course's expert recalls the drive that matches the whole situation, speed, road and load, and its gear works in all 16 situations, where the rule of Exercise 1 stalls in 9.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_body():
    mo.md(r"""
    ### Exercise 3. What a list leaves out

    Your expert still works from a list of features. Dreyfus and the philosophers of embodied and situated cognition say something about what such a list leaves out.
    """)
    return


@app.cell(hide_code=True)
def choice_body_cell():
    choice_body = L.choice(
        "body",
        question="What do Dreyfus and embodied and situated cognition say that symbolic AI left out?",
        options={
            "rules": "More and better rules: an expert follows the same rules as a novice, only faster",
            "right": "That thinking depends on a body that acts in a situation, not only on symbols and rules in a head",
            "facts": "Enough stored facts: a few million facts about objects would make a program understand",
            "list": "Nothing, since a long enough list of features describes every situation, so a body adds nothing a program could not store",
        },
        correct="right",
        why={
            "right": "That is the shared answer. Dreyfus held that an expert responds to the situation instead of following rules, and embodied cognition holds that thinking depends on \"features of the physical body of an agent\". Situated cognition adds the world around the thinker, like the windows that, in Dreyfus's words, \"solicit us to open them\" when a room gets too warm.",
            "rules": "Dreyfus's expert does not follow faster rules: \"What must be done, simply is done.\" What does the expert respond to?",
            "facts": "That was Minsky's hope: a few million facts about objects. Dreyfus answered that the trouble was knowing which facts are relevant. What makes something relevant?",
            "list": "Engine sounds, Dreyfus wrote, cannot be adequately captured by a list of features. What does a body in a situation have that a list lacks?",
        },
    )
    choice_body
    return (choice_body,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The frame problem](/course/open/phil-frame-problem?lang=en), a program needed a rule for everything an action leaves alone; Dreyfus took the wider frame problem, knowing what is relevant, as a sign that intelligence is not following rules at all. Your novice reads one feature and stalls; your expert recalls whole situations and does not, though it still works from a list. In *Intelligence without representation: Brooks and nouvelle AI*, you meet robots built without a model of the world, which react to their sensors directly.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_body, result_matches, result_novice):
    L.wrap_up(result_novice, result_matches, choice_body)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
