# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-llm-brain. Route: course/route/lessen/robotica.yaml. Checks, the simulated kitchen, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-llm-brain", "en")
    C = L.checks   # the skills of the spill, the simulated kitchen, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Seeing, reading, acting: vision-language-action models](/course/open/rob-vla?lang=en) and [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_vla():
    quick_vla = L.choice(
        "quick-vla",
        question="A vision-language-action model gets a camera image and the instruction \"put the apple in the bowl\". What does it give?",
        options={
            "right": "The next actions of the robot, as tokens",
            "words": "A description in words of what the camera sees",
            "person": "A plan in words, for a person to carry out step by step",
        },
        correct="right",
        why={
            "right": "A VLA writes the numbers of each action as tokens, one after the other, and the robot turns them back into movements. In this lesson, such a model can be one of the skills a planner chooses from.",
            "words": "A VLA was trained further on robot demonstrations: what does it give, instead of text? See [Seeing, reading, acting: vision-language-action models](/course/open/rob-vla?lang=en).",
            "person": "The name says vision, language and action: who carries out what it gives? See [Seeing, reading, acting: vision-language-action models](/course/open/rob-vla?lang=en).",
        },
    )
    quick_vla
    return (quick_vla,)


@app.cell(hide_code=True)
def quick_check_agent():
    quick_agent = L.choice(
        "quick-agent",
        question="In an agent loop, the language model writes a tool call. Who runs the tool?",
        options={
            "right": "Your program, which gives the result back",
            "model": "The model itself, inside its own network",
            "itself": "The tool starts on its own as soon as the model writes its name",
        },
        correct="right",
        why={
            "right": "The model only writes text. Your program reads the tool call, runs the tool and adds the result as a message, and the model chooses again. A robot that plans works the same way: the skills are its tools.",
            "model": "A language model gives tokens, and nothing else: can it run code? See [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).",
            "itself": "A tool call is a piece of text in the reply of the model: what reads it? See [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).",
        },
    )
    quick_agent
    return (quick_agent,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A language model knows a lot about kitchens: ask it what to do about a spilled drink, and it says to find a sponge and wipe the floor. But it cannot move, it does not see this kitchen, and it does not know what this robot can do. When the makers of SayCan asked a language model about a spill, one answered "You could try using a vacuum cleaner", for a kitchen without one. In this lesson, a language model plans with the skills a robot has: the robot checks after every step whether it worked, and tries again when it did not.

    **An everyday example.** In a restaurant kitchen, the head chef calls out what to make, and each cook knows how to make a few dishes. The chef plans with the cooks there are, and checks every plate before it goes out: a plate that is not right goes back.
    """)
    return


@app.cell(hide_code=True)
def predict_plan():
    guess_plan = L.guess(
        "whole-plan",
        question="A robot runs a plan of 10 steps. Each step works 8 times in 10. How often does the whole plan work?",
        options={
            "right": "About 1 time in 10",
            "eight": "About 8 times in 10, as each step does",
            "half": "About 5 times in 10, since most steps work and a few fail",
        },
        reveal="**About 1 time in 10.** The plan works only when all 10 steps work: 0.8 × 0.8 × … ten times is 0.8¹⁰ = 0.11. Every step that can fail makes a long plan fail more often, which is why a robot needs to see when a step failed, and try it again.",
    )
    guess_plan
    return (guess_plan,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A planner with skills.** A **robot skill** is a short behavior the robot has learned and runs on command, with a name in words: `"go to the drawer"`, `"pick up the sponge"`, `"wipe the spill"`. A skill can be a policy learned from demonstrations, or a vision-language-action model. The language model does not move the robot: it is the planner. It gets the instruction and the names of the skills, and chooses the next skill, one step at a time. SayCan, of Google and Everyday Robots in 2022, let the language model score every skill: how useful is this skill as the next step? A second model, trained on the robot, scores how likely the skill is to work here, from what the camera sees. SayCan multiplies the two scores and runs the skill with the highest product.
        """),
        mo.Html(C.useful_html(L.lang)),
        mo.md(r"""
        **Did it work?** A skill can fail: the sponge slips out of the gripper, the drawer sticks. With **success detection**, the robot checks after a step whether the skill did what it should. Here, every step has a list of facts it should make true, such as `"holding sponge"`, and the robot looks whether they are in the scene, the facts it sees now. Inner Monologue, also of Google in 2022, gave the result back to the planner as text, together with a description of what the camera saw. The planner could then try the step again, or choose another.
        """),
        mo.Html(C.loop_html(L.lang)),
        mo.md(r"""
        **The plan as a program.** A language model can write the whole plan at once, as a program. ProgPrompt, of 2022, gave the model a prompt that looks like Python: the skills as functions to import, the objects in the room as a list, and a few example programs. The plans it wrote check with `assert` whether a step can be done, and add a step when it cannot: before `grab(salmon)`, the plan checks that the robot is close to the salmon, and if not, it first runs `find(salmon)`. Code as Policies, of the same year, let a model that writes code call functions such as `get_obj_pos` and `put_first_on_second` directly.

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robot skill** | a short behavior a robot has learned and runs on command, with a name in words | `"pick up the sponge"` |
        | **planner** | the part that chooses the next step; here a language model | `pick_skill(skills, useful, can_do)` |
        | **scene** | here: what the robot knows about the room, as a list of facts | `scene` |
        | **success detection** | checking after a step whether it did what it should, from what the robot sees | `missing(expected, scene)` |
        | **try** | one attempt at a step; a step that failed can be tried again | `tries` |
        """),
        L.watch_out("Trying again helps when a failure is chance, such as a slip. It does not help when a skill cannot work here: in a kitchen without a sponge, ten tries at `\"pick up the sponge\"` fail ten times. Then the planner has to choose another step, or ask a person."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To let a language model plan for a robot:

    1. Give the robot skills with names in words, and give the planner those names along with the instruction.
    2. For every skill, multiply how useful the planner finds it by how likely the robot can do it here.
    3. Run the skill with the highest product.
    4. After the step, list the facts it should have made true that are missing from the scene.
    5. If a fact is missing, try the step again, up to a fixed number of tries; if it still fails, tell the planner, which chooses another step.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 5 of the recipe, and what it brings. Say one try of a step works 8 times in 10. With `tries` tries, a step fails only when every try fails, so it works with a chance of 1 − 0.2 to the power `tries`. A plan of 10 steps works only when every step works. The cell works out both chances for 1, 2 and 3 tries. Run the cell.
    """)
    return


@app.cell
def example_tries():
    _works = 0.8                  # the chance one try of a step works
    for _tries in [1, 2, 3]:
        _step = 1 - (1 - _works) ** _tries
        print(_tries, round(_step, 3), round(_step ** 10, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    With 1 try, a plan of 10 steps works about 1 time in 10; with 2 tries, 2 times in 3; with 3 tries, 92 times in 100. Every try is a full run of a skill, so a try costs time, and a robot can only try again when it sees that a step failed: that is the work of success detection.

    Below, the slider sets the tries per step, from 1 to 6. The dashed line is the chance a plan works with 1 try, for plans of 1 to 20 steps; the solid line is the same with the tries of the slider.
    """)
    return


@app.cell(hide_code=True)
def explore_tries_cell():
    explore_tries = L.explore("tries", "Tries per step", lambda _v: C.tries_frame(_v, L.lang),
                              start=C.START_TRIES, values=list(C.TRIES), role="",
                              task="Find the fewest tries per step with which a plan of 20 steps works at least 9 times in 10.")
    explore_tries
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    With 3 tries, a plan of 20 steps works 85 times in 100; with 4 tries, 97. Each extra try multiplies the chance that a step fails by 0.2. In 120 tests in a real office kitchen, SayCan finished 31% of the tasks and Inner Monologue 60%, which heard after every step whether it worked and what the camera saw.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick_skill():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The skill SayCan picks

        `pick_skill(skills, useful, can_do)` gets the names of the skills, `skills`, how useful the planner finds each one, `useful`, and how likely the robot can do each one here, `can_do`. It should give the name of the skill with the highest product. `for i in range(len(skills))` goes through the skills by their place `i`, and `best` keeps the place of the best skill so far, which starts at 0: on a tie, the first skill stays. Replace the two `...`: the score of skill `i`, and the name of the best skill. The check calls `pick_skill(SKILLS, USEFUL, CAN_DO)`, the spill of the figure, and tries five other lists of skills. The picture marks your choice among the four skills of the spill.
        """),
        L.task("Fill in the two `...`, so `pick_skill` gives the skill with the highest product."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick_skill():
    box_pick_skill = L.code_box("pick_skill", lines=8)
    box_pick_skill
    return (box_pick_skill,)


@app.cell(hide_code=True)
def check_pick_skill(box_pick_skill):
    result_pick_skill = L.check("pick_skill", box_pick_skill.value)
    result_pick_skill
    return (result_pick_skill,)


@app.cell(hide_code=True)
def hints_pick_skill():
    L.hints(
        "pick_skill",
        [
            "Step 2 of the recipe. The line compares a score with the score of `best`: how is that score made?",
            "The score of skill `i` is `useful[i] * can_do[i]`. At the end, `best` is a place in the list, and the robot needs a name.",
            "`if useful[i] * can_do[i] > useful[best] * can_do[best]:`, and at the end `return ___[best]`",
        ],
        why="`useful[i] * can_do[i]` is close to 0 for a skill the robot cannot do here, however useful the planner finds it, and `skills[best]` gives its name. For the spill, `find a sponge` wins with 0.225.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What is missing

        `missing(expected, scene)` gets `expected`, the facts a step should make true, and `scene`, the facts the robot sees now. It should give the list of facts in `expected` that are not in `scene`, in their order: success detection. An empty list means the step worked. `gaps` starts empty, and the `for` line goes through every `fact` of `expected`; `gaps.append` adds a fact at the end. Replace the two `...`: the test for a fact that is missing, and what goes into `gaps`. The check calls `missing(EXPECT["wipe the spill"], AFTER)`: `EXPECT` holds the facts of every step, and `AFTER` is the scene after a try to wipe the spill that did not work. The check tries five other lists of facts. The picture shows what your function finds after every try of a plan in the kitchen.
        """),
        L.task("Fill in the two `...`, so `missing` gives the facts of `expected` that are not in `scene`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=8)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "Step 4 of the recipe. With `in`, Python tests whether a value is in a list. Which word turns the test around?",
            "`fact not in scene` is true for a fact the scene lacks. That fact goes into `gaps`.",
            "`if fact not in scene:`, and under it `gaps.append(___)`",
        ],
        why="`fact not in scene` finds every fact the step should have made true and did not, and `gaps.append(fact)` keeps them in order. After the try, the robot holds the sponge, but the floor is not dry yet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_try_step():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Try again

        `try_step(step, do, tries)` gets the name of a step, the robot `do`, and the most tries the step may take, `tries`. `do(step)` runs the skill on the robot and gives the scene after it. The function should give how many tries the step took, or 0 when no try worked. `for attempt in range(1, tries + 1)` counts the tries from 1, and `missing` is the course's own, as in exercise 2, with the facts of each step in `EXPECT`. Replace the two `...`: the `scene` after one try, and what the function gives back when nothing is missing. The check calls `try_step("pick up the sponge", slips_once, 3)`: `slips_once` is a simulated robot at the open drawer, whose gripper slips the first time it picks up the sponge. The check tries six other robots and steps. The picture runs a plan of five steps in the kitchen with your function.
        """),
        L.task("Fill in the two `...`, so `try_step` gives how many tries the step took."),
    ])
    return


@app.cell(hide_code=True)
def exercise_try_step():
    box_try_step = L.code_box("try_step", lines=8)
    box_try_step
    return (box_try_step,)


@app.cell(hide_code=True)
def check_try_step(box_try_step):
    result_try_step = L.check("try_step", box_try_step.value)
    result_try_step
    return (result_try_step,)


@app.cell(hide_code=True)
def hints_try_step():
    L.hints(
        "try_step",
        [
            "Step 5 of the recipe. How do you let the robot `do` run `step`? And which name says how many tries this is?",
            "`do(step)` runs the skill and gives the scene after it. `attempt` counts the tries: 1, 2, 3.",
            "`scene = do(step)`, and when nothing is missing, `return ___`",
        ],
        why="`do(step)` gives the scene after each try, and `return attempt` says how many tries the step took. The sponge slips on the first try and stays in the gripper on the second: 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_no_check():
    mo.md(r"""
    ### Exercise 4. No success detection
    """)
    return


@app.cell(hide_code=True)
def choice_no_check_cell():
    choice_no_check = L.choice(
        "no-check",
        question="A robot runs the plan `go to the drawer`, `pick up the sponge`, `go to the spill`, `wipe the spill`, without success detection. At step 2, the sponge slips out of the gripper. What happens?",
        options={
            "right": "It wipes the spill with an empty gripper",
            "again": "It sees the empty gripper and picks the sponge up again, so the plan works after all",
            "stop": "It stops at step 2, since that step failed",
        },
        correct="right",
        why={
            "right": "Without success detection, the robot runs every step of the plan, whatever happened: it goes to the spill and wipes with nothing in its gripper, and calls the plan done. Only a robot that checks the scene after a step can see that something is missing, try again, or tell the planner. Inner Monologue added this to SayCan.",
            "again": "What would make the robot look at its gripper after step 2?",
            "stop": "To stop, the robot has to know that the step failed: what would tell it?",
        },
    )
    choice_no_check
    return (choice_no_check,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In April 2022, Google and Everyday Robots put SayCan online: a language model scored the skills of a robot, and a second model scored whether each could work here. The robot had 551 skills and was tested on 101 instructions. In the August 2022 version, with PaLM, a language model of 540 billion parameters, 84% of the plans were right and 74% were carried out, in a kitchen built for the tests; without the robot's scores, 67% of the plans were right. In July 2022, Inner Monologue gave the planner feedback in words: whether a step worked, what the camera saw, and what a person said. In September 2022 came Code as Policies, with plans written as code, and ProgPrompt, which in 70 tasks of a simulated home finished 40% of the tasks, where an earlier method without the program form finished none. In March 2023, Google put images straight into a language model: PaLM-E, 562 billion parameters, gets them as vectors, the way it gets tokens, and plans steps for a robot from them. In July 2023, VoxPoser let a language model write code that builds 3D maps of where the gripper should go and what it should avoid, for a planner of movements, with no extra training. And in September 2025, Google DeepMind described Gemini Robotics-ER 1.5 as the high-level brain of a robot: it makes plans of many steps, calls tools, and gives a vision-language-action model, Gemini Robotics 1.5, an instruction in words for every step.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** A skill the planner chooses can be a vision-language-action model, as in [Seeing, reading, acting: vision-language-action models](/course/open/rob-vla?lang=en): the planner says what, the skill says how. Running a plan is the agent loop of [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en): the skills are the tools, and success detection gives the result back. The domain *Robotics and embodied AI* builds on this: in the next lesson, *Imagining before acting: world models for robots*, a robot predicts what its actions will do, and tries them in its head before it moves.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_no_check, result_missing, result_pick_skill, result_try_step):
    L.wrap_up(result_pick_skill, result_missing, result_try_step, choice_no_check)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
