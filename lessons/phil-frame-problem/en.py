# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-frame-problem. Route: course/route/lessen/mens.yaml. Checks, the blocks world and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-frame-problem", "en")
    C = L.checks   # the course's blocks world and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en), and one about [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grounding():
    quick_grounding = L.choice(
        "quick-grounding",
        question="Harnad's Chinese/Chinese dictionary is a merry-go-round: every definition leads to more symbols. What did Harnad propose as the way off?",
        options={
            "more": "Add definitions until every word is explained",
            "right": "Ground a few symbols in what the senses pick up, and let definitions do the rest",
            "bigger": "Use a bigger dictionary, with longer definitions",
            "entry": "Nothing, since a dictionary that gives every word an entry of its own grounds all of its words",
        },
        correct="right",
        why={
            "right": "Harnad proposed that some symbols be grounded bottom-up in what the senses pick up; once a few are, definitions can do the rest, as zebra inherits the grounding of horse and stripes. In this lesson, a system that reasons with symbols meets a second problem: what its actions leave unchanged.",
            "more": "In the course's dictionary, every word already had a definition, and every trip still went round. What breaks the loops? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
            "bigger": "A bigger dictionary has more words, and still only words. What did Harnad say the symbols must be tied to? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
            "entry": "In a dictionary that gives every word an entry of its own, a trip can never stop: that is the merry-go-round. What did Harnad add? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
        },
    )
    quick_grounding
    return (quick_grounding,)


@app.cell(hide_code=True)
def quick_check_world():
    quick_world = L.choice(
        "quick-world",
        question="A blocks world kept as a dictionary: `world = {\"A\": \"table\", \"B\": \"table\", \"C\": \"A\"}`. A cell runs `world[\"C\"] = \"B\"`. What does `world[\"A\"]` give after that?",
        options={
            "moved": "`\"B\"`: block A moved along with C",
            "right": "`\"table\"`: the assignment changes only the entry of `C`",
            "gone": "Nothing: the assignment builds a new dictionary with only `C`",
            "error": "An error, since block A no longer has a block on top of it and the dictionary must be updated first",
        },
        correct="right",
        why={
            "right": "An assignment to one key changes that entry and leaves every other entry as it was, so `world[\"A\"]` stays `\"table\"`. In this lesson, that is the way out of the frame problem that McCarthy and Hayes saw: in a program, the facts an action does not change simply stay.",
            "moved": "The dictionary says for each block what it stands on, and `world[\"C\"] = \"B\"` only touches the key `\"C\"`. Does the entry of A change? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
            "gone": "An assignment to one key changes the dictionary in place, and the other keys stay. Which keys does `world` still have? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
            "error": "Python does not check what the blocks mean; it just changes the entry of `C`. What does the entry of A hold? See [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en).",
        },
    )
    quick_world
    return (quick_world,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A planning program has to work out what its actions do. Writing down what an action changes is easy. The trouble is everything an action does not change: painting a block does not move it, moving a block does not change its color, and a program that reasons in logic must be told so. In 1969, John McCarthy and Patrick Hayes called this the frame problem. In this lesson, you count how many rules it takes to write down what does not change, and you write the one line of code that keeps it instead.

    **An everyday example.** You carry a cup from the kitchen to your desk. You do not check whether the cup is still blue, whether the kitchen is still there, or whether your name has changed: you take it for granted that what the walk did not touch stayed as it was. A program has to be told this, fact by fact, or be given one rule that does it.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="The course's blocks world of 3 blocks has 6 facts: what each block stands on, and its color. It has 18 actions: paint a block in one of 3 colors, or move it onto the table or onto another block. Each action changes 1 fact. How many frame axioms, one for each action and each fact it does not change, does logic need?",
        options={
            "six": "6: one for each fact",
            "right": "90: 18 actions times the 5 facts each one leaves alone",
            "all": "108: every action with every fact, since even a changed fact needs a rule that says it stays",
            "eighteen": "18: one for each action",
        },
        reveal="**90: 18 actions times the 5 facts each one leaves alone.** 18 actions and 6 facts make 108 pairs, and 18 of them are effects. Each of the other 90 needs a frame axiom that says a fact stays the same. With 5 blocks, the count is 360.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The frame problem.** In "Some Philosophical Problems from the Standpoint of Artificial Intelligence", from 1969, John McCarthy and Patrick Hayes described a program that reasons in logic about situations and actions. To prove that one person can phone another, they had to add that a person who has a telephone still has it after looking up a number in the telephone book. They wrote: "In fact with n actions and m fluents we might have to write down mn such conditions." A fluent is a fact that can change from one situation to the next, such as what a block stands on. They called this difficulty the frame problem.

        **Frame axioms.** Murray Shanahan gives an example in the Stanford Encyclopedia of Philosophy. Block A is red and at the house; paint A blue, then move A to the garden. Logic with only the two effects concludes that A is in the garden, but not that A is blue, since nothing rules out that moving A changes its color. The rules that close the gap say what an action does not change: "These formulae are called frame axioms." Most actions do not change most facts, so "in a domain comprising M actions and N properties we will, in general, have to write out almost MN frame axioms."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The way out in a program.** McCarthy and Hayes saw a way out: describe each action so that "the effect of an action is described by telling which fluents are changed, all others being presumed unchanged." In a program, that comes almost for free: an assignment such as `world["C"] = "B"` from [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en) changes one entry and keeps the rest. Shanahan names the default: "This default assumption is known as the common sense law of inertia." Writing it down in logic was hard, with traps such as the Yale shooting problem of Steve Hanks and Drew McDermott (1987); by now, Shanahan writes, "the frame problem, in its technical guise, is more-or-less solved".

        **The wider frame problem.** Philosophers took the name further. Daniel Dennett told of a robot, R1, that pulled its spare battery out of a room on a wagon without noticing that the bomb was on the wagon too. Its successor, R1D1, worked out every consequence of its plan, and had just finished deducing that pulling the wagon out would not change the color of the walls when the bomb went off. The next robot, R2D1, sorted consequences into relevant and irrelevant ones, and sat outside the room saying: "I'm busily ignoring some thousands of implications I have determined to be irrelevant." Shanahan puts the wider question like this: "how do we account for our apparent ability to make decisions on the basis only of what is relevant to an ongoing situation without having explicitly to consider all that is not relevant?" Shanahan calls the narrow problem largely solved; the wider one is what philosophers and cognitive scientists still discuss.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **frame problem** | FRAYM PROB-lem | the problem of stating, in a logic of actions, everything that does not change when an action happens, without writing a separate axiom for every fact and every action | `C.frame_axioms(C.actions(3), C.facts(3))` |
        """),
        L.watch_out("The frame of the frame problem is not a frame of a film, and not the frames of Marvin Minsky's \"A Framework for Representing Knowledge\", a different idea with a similar name."),
        L.watch_out("The course's world is tidy: every action changes one fact, and the course says which. In the real world, actions have side effects, like the bomb on Dennett's wagon, and knowing which facts an action changes is part of the problem."),
        L.watch_out("Keeping every fact an action does not mention is a default, not a law. Shanahan's example: moving an object into a pot of paint changes its color, an exception the default has to allow."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Write down what actions do, and what they leave alone:

    1. List the facts of the world: what can change from one situation to the next.
    2. For each action, write down only the facts it changes: its effects.
    3. Count the frame axioms that logic would need: every pair of an action and a fact that the action leaves alone.
    4. In a program, copy every fact the action does not change and set the ones it does, so that no frame axiom is needed.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.START` is the course's blocks world as a dictionary of facts: what each block stands on, and its color. `C.actions(3)` gives every action in a world of 3 blocks, each with the fact it changes, and `C.facts(3)` gives the list of facts. Run the cell.
    """)
    return


@app.cell
def example_world():
    print(C.START)
    print(C.actions(3)["move C to table"])
    print(len(C.actions(3)), len(C.facts(3)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    C stands on A, and the action `"move C to table"` changes one fact, `"C on"`. 18 actions and 6 facts make 108 pairs of an action and a fact. In Exercise 1, you write the state after an action; in Exercise 2, you count the frame axioms.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_apply():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Keep what does not change

        `apply(state, changes)` gives the state after an action. `state` holds every fact, and `changes` holds only the facts the action changes, with their new values. `new` starts as an empty dictionary. For each `fact` in `state`, the `if` checks whether `fact in changes`, and if so, `new[fact] = changes[fact]` sets the new value. At the end, `return new` gives the new state. Replace the `...` with the value for a fact the action does not change.

        The check calls `apply({"color": "red", "place": "house"}, {"color": "blue"})`, which should give `{"color": "blue", "place": "house"}`, and `apply({"A on": "table", "B on": "table", "C on": "A", "A color": "red"}, {"C on": "table"})`, which should give `{"A on": "table", "B on": "table", "C on": "table", "A color": "red"}`. Then other states. The picture shows your states through a plan of three actions in the course's blocks world.
        """),
        L.task("Keep the old value of a fact the action does not change."),
    ])
    return


@app.cell(hide_code=True)
def exercise_apply():
    box_apply = L.code_box("apply", lines=9)
    box_apply
    return (box_apply,)


@app.cell(hide_code=True)
def check_apply(box_apply):
    result_apply = L.check("apply", box_apply.value)
    result_apply
    return (result_apply,)


@app.cell(hide_code=True)
def hints_apply():
    L.hints(
        "apply",
        [
            "`state` holds the facts before the action, and `fact` is the name of one of them. How do you look up the value of `fact` in `state`, and which value belongs in `new[fact]`?",
            "Work out the first case by hand: the action changes `\"color\"`, and `\"place\"` is not in `changes`. What did `\"place\"` hold before?",
            "`            new[fact] = ___`",
        ],
        why="`state[fact]` keeps the value from before. That one line does the work of a frame axiom for every fact the action does not change: in the course's plan, each action changes one fact and keeps the other five.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_frame_axioms():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Count the frame axioms

        `frame_axioms(effects, facts)` counts the frame axioms that logic would need. `effects` gives each action with the facts it changes, as `C.actions` does, and `facts` is the list of facts. `count` starts at 0. For each `action` in `effects` and each `fact` in `facts`, `count = count + 1` adds one, and `return count` gives the total. `effects[action]` is the dictionary of changes of `action`, and `in` tells whether a fact is one of its keys. Replace the `...` with the condition for a frame axiom: the action does not change the fact.

        The check calls `frame_axioms({"paint": {"color": "blue"}, "move": {"place": "garden"}}, ["color", "place"])`, which should give `2`: Shanahan's pair of frame axioms, since painting does not move a block and moving does not paint it. And `frame_axioms({"paint A blue": {"A color": "blue"}, "move C to table": {"C on": "table"}, "move A to B": {"A on": "B"}}, ["A on", "C on", "A color", "C color"])`, which should give `9`. Then other worlds. The picture shows your count for worlds of 1 to 5 blocks.
        """),
        L.task("Count a pair when the action does not change the fact."),
    ])
    return


@app.cell(hide_code=True)
def exercise_frame_axioms():
    box_frame_axioms = L.code_box("frame_axioms", lines=8)
    box_frame_axioms
    return (box_frame_axioms,)


@app.cell(hide_code=True)
def check_frame_axioms(box_frame_axioms):
    result_frame_axioms = L.check("frame_axioms", box_frame_axioms.value)
    result_frame_axioms
    return (result_frame_axioms,)


@app.cell(hide_code=True)
def hints_frame_axioms():
    L.hints(
        "frame_axioms",
        [
            "`effects[action]` holds the facts that `action` changes, and `fact` is one fact of `facts`. `in` tells whether a key is in a dictionary, and `not in` gives the opposite. What do you write after `if` to count the pairs where `action` leaves `fact` alone?",
            "Work out the first case by hand: 2 actions and 2 facts make 4 pairs. Which 2 of them are effects?",
            "`            if ___:`",
        ],
        why="`fact not in effects[action]` holds for the facts an action leaves alone. In the course's world of 3 blocks, that is 90 of the 108 pairs, and with 5 blocks, 360 of 400: almost every action with every fact, as McCarthy and Hayes found.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_relevance():
    mo.md(r"""
    ### Exercise 3. What matters

    Your `apply` solves the narrow problem for a tidy world, where each action says what it changes. A robot in the real world first has to find out what matters.
    """)
    return


@app.cell(hide_code=True)
def choice_relevance_cell():
    choice_relevance = L.choice(
        "relevance",
        question="Dennett's robot R2D1 sat outside the room with the bomb, busy ignoring thousands of consequences it had judged irrelevant. What does this wider frame problem ask?",
        options={
            "count": "How many frame axioms a world of n actions and m facts needs",
            "right": "How a system finds what matters for an action without checking all that does not",
            "battery": "Whether the robot's battery lasts long enough to finish its plan",
            "list": "Nothing new, since a list of what each action changes already tells a robot which consequences matter",
        },
        correct="right",
        why={
            "right": "That is the wider frame problem of the philosophers. Jerry Fodor asked how a robot's program decides which beliefs to look at again after an action, and Shanahan asks how we decide on the basis of what is relevant without considering all that is not. A list of effects answers this only in a world where someone already wrote the list.",
            "count": "That is the narrow problem, the one you counted in Exercise 2, and in a program the default of keeping what an action does not change handles it. What did R2D1 fail at?",
            "battery": "R2D1 had time and power; the bomb went off while it was sorting consequences. What was it unable to do fast enough?",
            "list": "R1's wagon carried the bomb as well as the battery, a side effect nobody had listed. Who writes the list of effects for a world that is not tidy?",
        },
    )
    choice_relevance
    return (choice_relevance,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en), symbols needed something outside the symbols to mean anything; here, a system of symbols needs rules for everything an action does not change. In [The golden years: LISP, microworlds and SHRDLU](/course/open/hist-golden-years?lang=en), the blocks world was small enough for rules to work; the frame axioms you counted show how fast the rules grow when the world does. In *What computers can't do: Dreyfus and embodied cognition*, you read a philosopher who argued that human expertise is not following rules at all.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_relevance, result_apply, result_frame_axioms):
    L.wrap_up(result_apply, result_frame_axioms, choice_relevance)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
