# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-kinds-of-robots. Route: course/route/lessen/robotica.yaml. Checks, the robots, the figure and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-kinds-of-robots", "en")
    C = L.checks   # the robots as dicts, the course's body_plan and in_order, the figure of the five body plans


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Sense, think, act: a simulated robot that follows a line](/course/open/rob-line-follower?lang=en) and [Dictionaries](/course/open/py-dicts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="The robot that followed the line had two light sensors, a rule and two motors. Which of these are its actuators?",
        options={
            "right": "The two motors that turn the wheels",
            "sensors": "The two light sensors",
            "rule": "The rule turn = k · (left − right), since it decides every turn of the robot",
        },
        correct="right",
        why={
            "right": "An actuator makes the robot move, and the motors turn the wheels. The light sensors measure, and the rule decides what to do with what they measure.",
            "sensors": "The light sensors measure how dark the floor is: do they make the robot move? See [Sense, think, act: a simulated robot that follows a line](/course/open/rob-line-follower?lang=en).",
            "rule": "The rule decides how fast to turn, and it moves nothing by itself: which part of the robot turns the wheels? See [Sense, think, act: a simulated robot that follows a line](/course/open/rob-line-follower?lang=en).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='`speeds = {"vacuum": 0.3, "drone": 15.0}`. What is `speeds["drone"]`?',
        options={
            "right": "`15.0`",
            "first": "`0.3`",
            "place": '`1`: the place of `"drone"` in the dict, counted from 0',
        },
        correct="right",
        why={
            "right": 'Square brackets with a key give the value stored under that key, and under `"drone"` that is 15.0.',
            "first": '0.3 is the value under `"vacuum"`, the first key: which key do the square brackets ask for? See [Dictionaries](/course/open/py-dicts?lang=en).',
            "place": 'A dict looks a value up by its key, not by a place: what is stored under the key `"drone"`? See [Dictionaries](/course/open/py-dicts?lang=en).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The robot of [Sense, think, act: a simulated robot that follows a line](/course/open/rob-line-follower?lang=en) drove on two wheels over a flat floor. That body decided a lot before the robot sensed or thought anything: where it could go, how fast, and where it would get stuck. A robot arm in a car factory welds hundreds of car bodies a day without ever moving its base. A robot dog walks up the stairs of a power plant, and a drone photographs a field from above. Someone chose each of those bodies for its job, and the body decides which jobs a robot can do at all. In this lesson you meet the five body plans most robots have, sort robots by them, tell them apart in code with the dicts of [Dictionaries](/course/open/py-dicts?lang=en), and put three milestones of robotics in order of year.

    **An everyday example.** A robot vacuum cleans the whole ground floor of a house and stops at the first step of the stairs: its wheels can do nothing with a step of 18 cm.
    """)
    return


@app.cell(hide_code=True)
def predict_legs():
    guess_legs = L.guess(
        "legs",
        question="A robot walks on six legs. To stand still without falling over, like a stool, how many of its legs must at least be on the ground?",
        options={
            "right": "3",
            "two": "2",
            "all": "All six: every leg it lifts makes it wobble",
        },
        reveal="**3.** Three feet that are not on one line make a triangle, and the robot stands still as long as its weight is above that triangle, like a stool on three legs. On 2 feet it only has a line to stand on, and the smallest push tips it over. A robot on six legs can lift three at a time and still stand on the other three: walking that way, it never has to balance. A robot on two legs never has three feet down, so it keeps its balance all the time.",
    )
    guess_legs
    return (guess_legs,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        The body of a robot decides where it can go and what it can handle. Most robots have one of five body plans.

        A **robot arm** stays in one place: rigid links joined by joints on a fixed base, with a gripper or a tool at the end. It welds, paints, packs and lifts, fast and precise, and it only reaches what is within the length of its arm.

        A **mobile robot** moves itself around: on wheels or tracks, on legs, or through the air. Most mobile robots drive on wheels or tracks: simple, cheap and efficient on a flat floor, and a single high step can stop them. A **legged robot** walks: it steps over rocks and climbs stairs, and it has to keep its balance with every step. An **aerial robot** flies, mostly on rotors, as a drone does: walls and ditches do not stop it, and it stays up only as long as its battery lasts, minutes rather than hours.

        A **soft robot** is made of a material that bends all over, such as silicone, often moved by filling its parts with air. It grips a strawberry without bruising it, and squeezes through gaps where a hard robot gets stuck. Soft says what a robot is made of, not how it moves: a soft gripper sits still, a soft crawler moves.
        """),
        mo.Html(C.plans_html(L.lang)),
        mo.md(r"""
        | Body plan | Good at | Stuck when |
        |---|---|---|
        | robot arm | strong, fast and precise work in one place | the work is out of reach of its arm |
        | on wheels or tracks | flat floors and roads, cheaply and with little energy | stairs and high steps |
        | legged robot | stairs, rocks and rough ground | it loses its balance; on a flat floor it uses more energy than wheels |
        | aerial robot | reaching any place, and looking from above | the battery runs low, the load is heavy or the wind is strong |
        | soft robot | fragile things, narrow gaps, work close to people | the load is heavy or the work has to be fast and precise |

        ### New words and symbols

        | Word or symbol | What it means | In code |
        |---|---|---|
        | **robot arm** | a robot of rigid links joined by joints on a fixed base, with a gripper or a tool at the end | `"base": "fixed"` |
        | **mobile robot** | a robot that moves itself around: on wheels or tracks, on legs, or through the air | `"base": "moving"` |
        | **legged robot** | a mobile robot that walks on legs, so it can climb stairs and cross rough ground | `"legs"` |
        | **aerial robot** | a mobile robot that flies, such as a drone with rotors | `"rotors"` |
        | **soft robot** | a robot made of a material that bends all over, such as silicone, often moved by air | `"material": "soft"` |
        """),
        L.watch_out("Soft and mobile can go together. Soft is about what a robot is made of; the other four body plans are about where and how it moves. A soft crawler is soft and moves, and a robot dog of hard metal is legged. In this lesson, a robot of soft material counts as soft first, whatever it moves with."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the body plan of a robot, ask four questions in this order, and stop at the first yes:

    1. Is it made of a material that bends all over? Then it is a soft robot.
    2. Does its base stay in one place? Then it is a robot arm.
    3. Does it have rotors? Then it is an aerial robot.
    4. Does it have legs? Then it is a legged robot.
    5. Four times no: it drives, a mobile robot on wheels or tracks.

    The order decides for a robot that has two of these. Four legs with a wheel at the end of each count as legged here, since question 4 comes before step 5.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    In code, a robot is a dict with five keys: `"material"` (`"hard"` or `"soft"`), `"base"` (`"fixed"` or `"moving"`), and how many `"rotors"`, `"legs"` and `"wheels"` it has. The cell describes the welding robot and the robot vacuum, and asks the question of step 2 about each of them. Then it puts three milestones, each a pair of a year and a name, in order with `sorted`, which compares pairs by their first number. Run the cell.
    """)
    return


@app.cell
def example_robots():
    _welder = {"material": "hard", "base": "fixed",
               "rotors": 0, "legs": 0, "wheels": 0}
    _vacuum = {"material": "hard", "base": "moving",
               "rotors": 0, "legs": 0, "wheels": 2}

    for _name, _robot in [("welding robot", _welder), ("robot vacuum", _vacuum)]:
        if _robot["base"] == "fixed":
            print(_name, "stays in one place: a robot arm")
        else:
            print(_name, "moves itself around on", _robot["wheels"], "wheels")

    print(sorted([(2000, "ASIMO"), (1961, "Unimate"), (1966, "Shakey")]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The welding robot has `"base": "fixed"`, so the `if` gives it the robot arm. The vacuum moves, so the `else` reads how many wheels it has: 2. `sorted` put the pair of 1961 first and the pair of 2000 last, and each name kept its year. For the vacuum, a whole `body_plan` would ask about soft material, rotors and legs before it got to the wheels: that is your turn, in exercise 2.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_plans():
    mo.md(r"""
    ## Your turn

    ### Exercise 1. Ten robots

    Put each robot in the group of its body plan. The questions of the recipe help: soft material first, then a base that stays in one place, then what the robot moves with.
    """)
    return


@app.cell(hide_code=True)
def exercise_plans():
    sort_plans = L.sort("plans")
    sort_plans
    return (sort_plans,)


@app.cell(hide_code=True)
def check_plans(sort_plans):
    result_plans = L.check("plans", sort_plans)
    result_plans
    return (result_plans,)


@app.cell(hide_code=True)
def hints_plans():
    L.hints(
        "plans",
        [
            "Ask the questions of the recipe for each robot, in order: what is it made of, does its base stay in one place, and what does it move with?",
            "The welding robot and the surgical robot never leave their spot. The strawberry gripper sits still too, and it is made of silicone: which question comes first?",
            "Arms: the welding robot and the surgical robot. Soft: the strawberry gripper and the crawler. Of the other six, which drive, which walk, and which one flies?",
        ],
        why="**Robot arm:** the welding robot, the surgical robot. **On wheels or tracks:** the robot vacuum, the warehouse robot, the Mars rover. **Legged:** the robot dog, the two-legged robot. **Aerial:** the crop drone. **Soft:** the strawberry gripper, the soft crawler.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_body():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Body plans in code

        `body_plan(robot)` gets a robot as a dict, such as `WELDER`, and should give its body plan as one of five names: `"soft"`, `"arm"`, `"aerial"`, `"legged"` or `"wheels"`. It asks the questions of the recipe in that order, and the first question and the last step are already there. Replace the three `...`: the value of `"base"` for a robot that stays in one place, the name for a robot with rotors, and the question whether a robot has legs. The check calls `body_plan(WELDER)`, and tries seven other robots of the course, among them `TRACKED`, on tracks, with no wheels, legs or rotors, and `WHEEL_LEGS`, four legs with a wheel at the end of each. The picture runs your function on ten robots.
        """),
        L.task("Fill in the three `...`, so `body_plan` asks the four questions of the recipe in order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_body():
    box_body = L.code_box("body-plan", lines=11)
    box_body
    return (box_body,)


@app.cell(hide_code=True)
def check_body(box_body):
    result_body = L.check("body-plan", box_body.value)
    result_body
    return (result_body,)


@app.cell(hide_code=True)
def hints_body():
    L.hints(
        "body-plan",
        [
            "A robot arm stays in one place. Which of the two values of `\"base\"` says that: `\"fixed\"` or `\"moving\"`?",
            "A robot with rotors flies, so it gets `\"aerial\"`. A robot has legs when `robot[\"legs\"]` is more than 0.",
            "`if robot[\"base\"] == \"fixed\":`, then `return \"aerial\"` after the rotors, and `if robot[\"___\"] > 0:` before `\"legged\"`",
        ],
        why="`robot[\"base\"] == \"fixed\"` picks out the arms, `return \"aerial\"` names the robots with rotors, and `robot[\"legs\"] > 0` the ones with legs. A robot that answers no four times drives on wheels or tracks, so the last line can give `\"wheels\"` without a question.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_order():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Milestones in order

        `in_order(milestones)` gets a list of milestones, each a pair of a year and a name, such as `MILESTONES`: `[(2000, "ASIMO"), (1961, "Unimate"), (1966, "Shakey")]`. It should give back only the names, from the earliest year to the latest. Each time round, the loop gives one pair as `year` and `name`. Replace the two `...`: what the loop goes through, so the earliest year comes first, and what goes into `names` each time. The check calls `in_order(MILESTONES)`, and tries five other lists, among them an empty one. The picture puts `TIMELINE` on a line of years with your order: the three milestones and two more, SCARA, an arm for fast assembly from 1978, and Stanley, a car that drove itself through a desert in 2005.
        """),
        L.task("Make `in_order` give the names of the milestones, from the earliest year to the latest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_order():
    box_order = L.code_box("in-order", lines=6)
    box_order
    return (box_order,)


@app.cell(hide_code=True)
def check_order(box_order):
    result_order = L.check("in-order", box_order.value)
    result_order
    return (result_order,)


@app.cell(hide_code=True)
def hints_order():
    L.hints(
        "in-order",
        [
            "The worked example put three pairs in order with one function. Which one, and by which of the two parts of a pair does it compare?",
            "`sorted(milestones)` puts the pairs in order of year. Of each pair, only the name goes into the list.",
            "`for year, name in sorted(___):` and then `names.append(name)`",
        ],
        why="`sorted(milestones)` compares the pairs by their first number, the year, so the loop meets them from the earliest year to the latest, and `names.append(name)` keeps only the name of each.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stairs():
    mo.md(r"""
    ### Exercise 4. A robot for the night round
    """)
    return


@app.cell(hide_code=True)
def choice_stairs_cell():
    choice_stairs = L.choice(
        "stairs",
        question="A chemical plant wants a robot that makes a round every night to read its gauges. The round goes up and down steel stairs and along narrow walkways between pipes, indoors, under a low roof. Which body plan fits best?",
        options={
            "right": "A legged robot",
            "wheels": "A robot on wheels, since wheels are simpler, cheaper and use less energy than legs",
            "aerial": "An aerial robot",
            "arm": "A robot arm on a rail along the walkways",
        },
        correct="right",
        why={
            "right": "The stairs rule out wheels, the pipes and the low roof leave little room to fly all night, and an arm would need a rail along the whole round. Legs climb the stairs and fit on the walkways. Robot dogs make rounds like this in real plants.",
            "wheels": "Wheels are simpler and cheaper on a flat floor, but the round goes up and down stairs: what does a single step do to a robot on wheels?",
            "aerial": "A drone gets over the stairs, but the walkways are narrow, the roof is low and the round takes all night: how long does a battery keep a drone in the air?",
            "arm": "An arm reaches only as far as its length, so it would need a rail along every stair and walkway: which body plan carries itself along the whole round?",
        },
    )
    choice_stairs
    return (choice_stairs,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Where this idea comes from

    In 1954, George Devol filed a patent for a programmable arm that moves things from one place to another, and with Joseph Engelberger built it as Unimate. In 1961 a Unimate started work at a General Motors plant in Ewing Township, New Jersey, lifting hot metal parts out of a die-casting machine. From 1966 to 1972, Shakey at the Stanford Research Institute (SRI) drove on wheels between rooms, looked with a camera and a range finder, and planned its own moves; the search method A\*, by Peter Hart, Nils Nilsson and Bertram Raphael in 1968, came out of that work. On 31 October 2000, Honda showed ASIMO, a robot on two legs that walked and climbed stairs. Honda ended its development in 2018.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The robot of [Sense, think, act: a simulated robot that follows a line](/course/open/rob-line-follower?lang=en) was a mobile robot on two wheels: on its flat floor that body was all it needed, and a single stair would have stopped it. The robots of this lesson were dicts, as in [Dictionaries](/course/open/py-dicts?lang=en), read key by key. The domain *Robotics and embodied AI* comes back to each body plan: how wheels steer, how an arm reaches a point, how legs walk and how drones fly. The next lesson, *What a robot feels and sees: sensors and their data*, looks at what robots measure, and at the numbers each sensor gives.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stairs, result_body, result_order, result_plans):
    L.wrap_up(result_plans, result_body, result_order, choice_stairs)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
