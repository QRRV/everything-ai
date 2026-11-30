# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-brooks. Route: course/route/lessen/mens.yaml. Checks, the garden and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-brooks", "en")
    C = L.checks   # the course's mowing robot, its garden, its levels and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    One question about [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en), and one about [Making choices: if and else](/course/open/py-if?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expert():
    quick_expert = L.choice(
        "quick-expert",
        question="In the course's 16 driving situations, the novice's rule stalled in 9 and the expert in none. What did the expert do that the rule did not?",
        options={
            "faster": "Shift faster, with the same rule",
            "right": "Recall the remembered drive that matched the whole situation: speed, road and load",
            "model": "Work out the gear from a model of the engine",
            "rules": "Follow more rules, one for every road and every load, so the rule book covered all 16 situations",
        },
        correct="right",
        why={
            "right": "Right: `matches` counted the features a remembered drive shares with the situation, and the expert took the gear of the best match. Brooks went a step further: robots that keep no description of the world at all.",
            "faster": "The novice's rule read only the speed, however fast it shifted. What did the expert look at? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
            "model": "Neither the novice nor the expert in the course had a model of the engine. What did the expert remember? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
            "rules": "More rules are still rules on a list; the course's expert compared whole remembered drives. What did `matches` count? See [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en).",
        },
    )
    quick_expert
    return (quick_expert,)


@app.cell(hide_code=True)
def quick_check_if():
    quick_if = L.choice(
        "quick-if",
        question="`ahead = \"long\"`. Then `if ahead == \"blocked\":` prints `turn`, and its `else:` prints `forward`. What does Python print?",
        options={
            "turn": "`turn`, since `ahead` has a value",
            "right": "`forward`: `ahead == \"blocked\"` is `False`, so the `else` part runs",
            "both": "Both, first `turn` and then `forward`, since Python runs every line it reads from the top down",
            "error": "An error: `==` only compares numbers",
        },
        correct="right",
        why={
            "right": "Right: `==` gives `True` only when the two texts are the same, and `\"long\"` is not `\"blocked\"`. Your `avoid` in Exercise 1 makes the same kind of comparison, with `return` instead of `print`.",
            "turn": "The `if` runs its line only when the condition is `True`. Is `\"long\" == \"blocked\"` `True`? See [Making choices: if and else](/course/open/py-if?lang=en).",
            "both": "Of an `if` and its `else`, exactly one part runs. Which one, when the condition is `False`? See [Making choices: if and else](/course/open/py-if?lang=en).",
            "error": "`==` compares texts too: `\"a\" == \"a\"` is `True`. What does it give for `\"long\"` and `\"blocked\"`? See [Making choices: if and else](/course/open/py-if?lang=en).",
        },
    )
    quick_if
    return (quick_if,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The usual way to build a robot was to slice the problem: sense the world, build a model of it, plan, and then act. In 1986, Rodney Brooks at MIT sliced it the other way: levels of simple behavior, each going straight from the sensors to the motors, with no model of the world in the middle. In this lesson, you build a mowing robot from two such levels and see how much of a garden it mows without a map.

    **An everyday example.** When you cross a dark room, you do not draw a map first. You put out a hand, and when it touches a wall, you turn. The wall itself tells you where it is.
    """)
    return


@app.cell(hide_code=True)
def predict_edge():
    guess_edge = L.guess(
        "edge",
        question="The course's robot mows a garden of 45 grass cells around a small flower bed, from the top-left corner. With only level 0, which drives forward and turns right when the cell ahead is blocked, how many cells does it cut in 60 steps?",
        options={
            "all": "All 45, since 60 steps are more than enough to pass every cell once",
            "right": "24: the cells along the edge, round and round",
            "row": "8: one row, and then it stops at the edge",
            "bed": "About 30: the flower bed turns it inward now and then",
        },
        reveal="**24: the cells along the edge, round and round.** The robot drives east along the top row, turns right at the edge, and turns right again at every corner. The flower bed is not on the edge, so level 0 never meets it, and after one round the robot drives over the same 24 cells again.",
    )
    guess_edge
    return (guess_edge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two ways to slice the problem.** In "A Robust Layered Control System For A Mobile Robot" (1986), Brooks wrote: "The usual approach to building control systems for such robots is to decompose the problem into a series (roughly) of functional units." The slices were sensing, turning sensor data into a model of the world, planning, carrying out the plan, and motor control. Brooks chose differently: "we have decided to use task-achieving behaviors as our primary decomposition of the problem." Each behavior is a level of competence, from "0) Avoid contact with objects (whether the objects move or are stationary)." and "1) Wander aimlessly around without hitting things." to level 2, which explores "the world by seeing places in the distance that look reachable and heading for them."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Subsumption.** Every level runs by itself, from the sensors to the motors. A higher level can take over from a lower one: "This is the mechanism by which higher level layers subsume the role of lower levels." The higher level's signal "suppresses the usual input and provides a replacement". The lower levels never stop: "Lower levels that have been well debugged continue to run when higher levels are added." In 1991, Brooks wrote: "Layers are combined through mechanisms we call suppression (whence the name subsumption architecture) and inhibition."

        **Intelligence without representation.** That 1991 paper, received by its journal in September 1987, argued: "When we examine very simple level intelligence we find that explicit representations and models of the world simply get in the way." And: "It turns out to be better to use the world as its own model." The robot Allen had a lowest layer that kept it from hitting things, and a next layer that "makes the robot wander about, when not busy avoiding objects." Brooks called such robots Creatures, and set them a bar: "A Creature must cope appropriately and in a timely fashion with changes in its dynamic environment." The approach Brooks promoted around 1990 is called nouvelle AI. In a parable in the same paper, researchers on artificial flight from the 1890s get a few hours in the passenger cabin of a Boeing 747, copy the seats and the windows, and miss what keeps the plane in the air; Brooks used it to argue that AI research looked at the wrong things.

        **Dreyfus on Brooks.** Hubert Dreyfus gave a talk at the MIT AI Lab in March 1986, the year Brooks published the paper on levels. Looking back in 2007, Dreyfus called Brooks's approach "an important advance". But the robots "respond only to fixed features of the environment, not to context or changing significance", and so, in Dreyfus's view, they "finesse rather than solve the frame problem."

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **subsumption architecture** | sub-SUMP-shun AR-ki-tek-cher | Rodney Brooks's design for behavior-based robotics: simple behaviors are stacked in levels, and a higher level can take over from a lower one, such as 'explore' overruling 'wander around' | `subsume(proposals)` |
        | **nouvelle AI** | noo-VEL ay-EYE | the approach Rodney Brooks promoted around 1990; build robots that act directly in the real world from simple behaviors, without a central description of the world in symbols | — |
        """),
        L.watch_out("The course's level 1, `mow`, is not one of Brooks's levels: it is the course's own example. It turns toward long grass, and the cut grass shows where the robot has been, so the garden is the robot's only memory."),
        L.watch_out("No map has a price. With a square flower bed of 4 cells in the middle, the same two levels cut 42 of the 44 cells and never come back for the last 2. Brooks's own list put \"Build a map of the environment and plan routes from one place to another\" at level 3: a map can come later, on top of the levels below it."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        Build a robot from levels of behavior:

        1. Write the lowest level first: a function from what the sensors see to an action, so the robot gets around without bumping into anything.
        2. Give each higher level a function of its own, which says nothing, `""`, when it has no reason to act.
        3. Put the proposals in a list from the lowest level to the highest; the highest level that says something takes over.
        4. Act, then look again: the robot keeps no map, since the world shows what changed.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.avoid` is the course's level 0 and `C.mow` its level 1; `C.subsume` picks the action. A reading of the sensors is a dictionary with `"ahead"`, `"left"` and `"right"`. The cell runs both levels on two readings and prints their proposals and the action that wins. Run the cell.
    """)
    return


@app.cell
def example_levels():
    first = {"ahead": "cut", "left": "long", "right": "blocked"}
    print([C.avoid(first), C.mow(first)], C.subsume([C.avoid(first), C.mow(first)]))
    second = {"ahead": "long", "left": "long", "right": "cut"}
    print([C.avoid(second), C.mow(second)], C.subsume([C.avoid(second), C.mow(second)]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        In the first reading, the cell ahead is already cut and there is long grass on the left: level 0 proposes `"forward"`, level 1 proposes `"left"`, and level 1 takes over. In the second, the cell ahead has long grass, so level 1 says nothing, `""`, and level 0 drives on. In Exercise 1, you write level 0; in Exercise 2, the rule that lets a higher level take over.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_avoid():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Level 0: don't bump

        `avoid(sensors)` is level 0 of the course's robot. `sensors` is a dictionary with what the three sensors see: `sensors["ahead"]`, `sensors["left"]` and `sensors["right"]`, each `"blocked"` (the edge of the garden or the flower bed), `"long"` or `"cut"`. The `if` gives back `"turn"`, a quarter turn to the right; otherwise, `return "forward"` drives one cell on. Replace the `...` with the condition for turning: the cell ahead is blocked.

        The check calls `avoid({"ahead": "blocked", "left": "long", "right": "cut"})`, which should give `"turn"`, and `avoid({"ahead": "long", "left": "blocked", "right": "blocked"})`, which should give `"forward"`. Then other readings. The picture shows the garden after 60 steps with your `avoid` as the only level.
        """),
        L.task("Turn when the cell ahead is blocked, and drive on otherwise."),
    ])
    return


@app.cell(hide_code=True)
def exercise_avoid():
    box_avoid = L.code_box("avoid", lines=5)
    box_avoid
    return (box_avoid,)


@app.cell(hide_code=True)
def check_avoid(box_avoid):
    result_avoid = L.check("avoid", box_avoid.value)
    result_avoid
    return (result_avoid,)


@app.cell(hide_code=True)
def hints_avoid():
    L.hints(
        "avoid",
        [
            "`sensors[\"ahead\"]` is what the sensor ahead sees, and `\"blocked\"` means the robot cannot go there. Which comparison after `if` tells that the cell ahead is blocked?",
            "Work out the first case by hand: ahead is `\"blocked\"`, left `\"long\"` and right `\"cut\"`. Which of the three sensors decides whether the robot turns?",
            "`    if ___:`",
        ],
        why="`sensors[\"ahead\"] == \"blocked\"` turns the robot at the edge and at the flower bed. Alone, level 0 keeps to the edge of the garden: it cuts 24 of the 45 cells, round and round, and never bumps into anything.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_subsume():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A higher level takes over

        `subsume(proposals)` combines the levels. `proposals` is a list with one proposal from each level, from the lowest to the highest: an action such as `"turn"`, or `""` when the level has nothing to say. `action` starts as `""`. The `for` goes through each `proposal`, and `action = proposal` lets it take over. `return action` gives the action. Replace the `...` with the condition for taking over: the level says something.

        The check calls `subsume(["forward", ""])`, which should give `"forward"`, and `subsume(["turn", "left"])`, which should give `"left"`. Then other lists, also with three levels or none. The picture shows the garden after 60 steps with the course's `avoid` and `mow`, combined by your `subsume`.
        """),
        L.task("Let every level that says something take over from the levels below it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_subsume():
    box_subsume = L.code_box("subsume", lines=7)
    box_subsume
    return (box_subsume,)


@app.cell(hide_code=True)
def check_subsume(box_subsume):
    result_subsume = L.check("subsume", box_subsume.value)
    result_subsume
    return (result_subsume,)


@app.cell(hide_code=True)
def hints_subsume():
    L.hints(
        "subsume",
        [
            "`proposal` is what one level proposes, and `\"\"` means the level says nothing. Which comparison after `if` tells that a level says something?",
            "Work out the second case by hand: `\"turn\"` comes first and `\"left\"` last, and neither is `\"\"`. Which one should be in `action` at the end?",
            "`        if ___:`",
        ],
        why="`proposal != \"\"` lets each level that says something take over, so the highest one wins. With level 1 on top, the robot has cut all 45 cells after 53 steps, and it never needed a map: the cut grass shows where it has been.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_critique():
    mo.md(r"""
    ### Exercise 3. What the robot cannot see

    Your mower cuts the whole garden without a map. Dreyfus said something about what such robots still miss.
    """)
    return


@app.cell(hide_code=True)
def choice_critique_cell():
    choice_critique = L.choice(
        "critique",
        question="Dreyfus held that Brooks's robots respond only to fixed features of the environment. What does that mean for your mower?",
        options={
            "map": "It needs a map of the garden to know where it has been",
            "right": "It reacts only to three fixed readings, `\"blocked\"`, `\"long\"` or `\"cut\"`, and cannot notice when something else starts to matter",
            "plan": "It plans every turn in advance, as the usual approach does",
            "luck": "It cannot really work without a model of the garden, so the 45 cut cells were luck that a different garden would soon show, since behavior without any representation is impossible",
        },
        correct="right",
        why={
            "right": "Right. In Dreyfus's words, the robots respond \"not to context or changing significance\": a mower that sees only `\"blocked\"`, `\"long\"` and `\"cut\"` cannot tell when something new turns up that matters. Dreyfus concluded that such robots \"finesse rather than solve the frame problem.\"",
            "map": "Your mower has no map: the cut grass shows where it has been, the world as its own model. What can its sensors not tell it?",
            "plan": "Your mower plans nothing: at every step, the levels react to what the sensors see. What can those three readings not capture?",
            "luck": "The robot cut all 45 cells every time, and Dreyfus called Brooks's approach an important advance. What did Dreyfus say it still misses?",
        },
    )
    choice_critique
    return (choice_critique,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What computers can't do: Dreyfus and embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=en), an expert responded to the whole situation instead of following rules. Brooks built robots that respond to the world directly, without a model of it in the middle, and Dreyfus welcomed them as an advance that still misses context. Each of your levels is a few `if`s, as in [Making choices: if and else](/course/open/py-if?lang=en), and together they mow a garden without a map. In *Do language models understand? Parrots and octopuses*, the question turns to programs that learn from text alone.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_critique, result_avoid, result_subsume):
    L.wrap_up(result_avoid, result_subsume, choice_critique)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
