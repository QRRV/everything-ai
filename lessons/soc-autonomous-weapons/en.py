# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-autonomous-weapons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-autonomous-weapons", "en")
    C = L.checks   # loop, tier and passes, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en) and [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unpaid():
    quick_unpaid = L.choice(
        "quick-unpaid",
        question="A worker earns 3.60 dollars in two paid hours, with 20 unpaid minutes for every paid hour. What does `with_unpaid(3.6, 2, 20)` give?",
        options={
            "paid": "`1.8`",
            "right": "`1.35`: 3.60 dollars over 160 minutes of work",
            "once": "`1.5429`",
            "less": "`2.7`, as `with_unpaid` takes the unpaid minutes off the paid time, so that two paid hours count as 80 minutes of work",
        },
        correct="right",
        why={
            "right": "Right: two paid hours with 20 unpaid minutes each make 160 minutes, about 2.67 hours, and 3.60 dollars over that is 1.35 dollars an hour. What would `with_unpaid(3.6, 2, 40)` give?",
            "paid": "`1.8` is 3.60 dollars over the two paid hours alone. Does the unpaid time count as working time? See [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en).",
            "once": "`1.5429` counts the 20 unpaid minutes once, for both hours together. Do they come with every paid hour? See [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en).",
            "less": "Unpaid work adds working time, and takes none away. What does that do to the pay per hour? See [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en).",
        },
    )
    quick_unpaid
    return (quick_unpaid,)


@app.cell(hide_code=True)
def quick_check_position():
    quick_position = L.choice(
        "quick-position",
        question="A decision must be made within 5 seconds. A person needs 30 seconds to judge it, and 3 seconds to notice it and stop it. What does `position(5, 30, 3)` give?",
        options={
            "in": "`\"in\"`",
            "right": "`\"on\"`: too little time to judge, enough to stop",
            "out": "`\"out\"`",
            "share": "`0.17`, as `position` gives the share of the 30 seconds for judging that fits in the 5 seconds before the deadline",
        },
        correct="right",
        why={
            "right": "Right: 30 seconds to judge do not fit in 5, and 3 seconds to stop do. What would `position(2, 30, 3)` give?",
            "in": "In the loop needs the time to judge the decision. Do 30 seconds fit in 5? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
            "out": "Out of the loop is when even stopping does not fit in time. Do 3 seconds fit in 5? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
            "share": "`position` gives a place, `\"in\"`, `\"on\"` or `\"out\"`, and not a share. Which place? See [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en).",
        },
    )
    quick_position
    return (quick_position,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en), you saw the people behind AI whom its users never see. In [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en), you placed a person in, on or out of the loop of a system by the time there is to judge a decision. This lesson asks the same question where the stakes are highest: weapons that can choose and attack targets by themselves. Who decides when such a system uses force, and what does it take for a person to stay in control? Since 2014, states have discussed these weapons at the United Nations, and so far no treaty binds them. Then you work it out yourself: where a person stands for a system, what a proposal of the Red Cross does with it, and when a vote of 166 to 3 is enough, and when it is not.

    **An everyday example.** A car with a parking assistant steers into a space by itself. The driver watches and can brake at any moment, but does not approve each turn of the wheel. Is the driver in control of the car, or only able to stop it?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_against = L.guess(
        "against",
        question="In December 2024, the General Assembly of the United Nations voted on a resolution on lethal autonomous weapons systems, weapons that choose and attack targets without a person deciding each time. How many of the 193 member states voted against it? Answer before you read on.",
        options={
            "thirty": "About 30",
            "right": "3 states",
            "none": "None",
            "half": "About 90, close to half: the large military powers and the states allied with them voted against",
        },
        reveal="**3 states.** Belarus, North Korea and Russia voted against, 166 states voted in favor and 15 abstained. A resolution of the General Assembly binds no state, though, and in the forum in Geneva where states discuss a treaty on these weapons, one state can block a decision. Below, you see what the debate is about and why talks since 2014 have not led to a treaty.",
    )
    guess_against
    return (guess_against,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Autonomous weapons.** An **autonomous weapon system** is a weapon system that, once switched on, chooses and attacks targets without a person deciding each time. The ICRC, the International Committee of the Red Cross, puts it this way: "Autonomous weapon systems select and apply force to targets without human intervention." Directive 3000.09 of the Department of Defense of the United States speaks of a system "that, once activated, can select and engage targets without further intervention by a human operator". At the United Nations they are called lethal autonomous weapons systems, and campaigners call them killer robots. States have not agreed on one definition.

        **In, on and out of the loop.** In 2012, Human Rights Watch sorted such weapons into the three places you know. In the loop, systems "can select targets and deliver force only with a human command". On the loop, they act "under the oversight of a human operator who can override the robots' actions". Out of the loop, they act "without any human input or interaction." The difference that matters: in the loop, a person decides each time; on the loop, a person can only stop what the system has decided.

        **Meaningful human control.** A person in the loop is not enough by itself. **Meaningful human control** asks that people keep enough understanding of and influence over a weapon or other AI system to carry the moral and legal responsibility for what it does. Filippo Santoni de Sio and Jeroen van den Hoven argued in 2018 that a person who is merely present in the loop is not yet in control. The directive of the United States asks for "appropriate levels of human judgment over the use of force". The ICRC warns against "substituting human decisions about life and death with sensor, software and machine processes".

        **The proposal of the ICRC.** In May 2021, the ICRC asked states for new rules that bind them, in two tiers. First, "Unpredictable autonomous weapon systems should be expressly ruled out", and the "use of autonomous weapon systems to target human beings should be ruled out". Second, every other autonomous weapon system should be regulated: with limits on the kinds of target, on how long, where and at what scale a system may act, and on the situations in which it may be used, and with people who can watch it and step in, "to ensure effective human supervision, and timely intervention and deactivation."

        **What states do.** States have discussed these weapons in Geneva, under the Convention on Certain Conventional Weapons, the CCW, "since May 2014, but with no substantive outcome", as Human Rights Watch wrote in 2024. In the CCW, "its member countries rely on a consensus approach to decision-making": one state that objects can block a decision. In December 2023, the General Assembly of the United Nations adopted a resolution on these weapons by 152 votes to 4, with 11 abstentions. On 2 December 2024, it adopted another by 166 votes to 3, with 15 abstentions; Belarus, North Korea and Russia voted against. A resolution of the General Assembly is a recommendation: it binds no state. At talks in New York in May 2025, Secretary-General António Guterres said that machines that have "the power and discretion to take human lives without human control should be prohibited by international law." With the ICRC, Guterres asked for a treaty by 2026. In November 2026, the CCW held its seventh Review Conference in Geneva. A mandate to negotiate a binding treaty did not come; instead, the states gave their group of experts a mandate "to elaborate, by consensus, an instrument, without prejudging its nature". The group meets in 2027 and 2028 and then advises whether the instrument should bind states.

        **What it means.** When a state or a company says its weapon keeps a person in control, three questions help: does a person approve each use of force, or only watch; can that person understand the system and stop it in time; and who answers for what the system does? And when states make rules, the rule of decision matters as much as the count: a vote of 166 to 3 passes easily in the General Assembly, and under consensus, 3 states against would be enough to block.

        **From law to code.** `loop(decisions, approved, supervised)` gives where a person stands for a system: `"in"` when a person approved each of its `decisions`, `"on"` when a person watches it and can stop it, and `"out"` otherwise. `tier(predictable, people)` gives what the proposal of the ICRC does with a system: `"prohibit"` or `"regulate"`. `passes(yes, no, rule)` gives whether a proposal passes under a `rule`: `"majority"`, `"two-thirds"` or `"consensus"`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the three places of a person after Human Rights Watch. In the middle, the two resolutions of the General Assembly as bars over its 193 members: the votes in favor, against, the abstentions and, dashed, the members that did not vote. At the bottom, where the talks in the CCW stand.

        **The data in code.** `C.SYSTEMS` holds six made-up systems, A to F, each as a list of its name, the decisions to use force it made, how many of them a person approved beforehand, and whether a person watches it, such as `["C", 12, 5, True]`. `C.KINDS` holds the four kinds of system in the proposal of the ICRC, each as a pair of `predictable` and `people`, such as `[True, False]`. `C.VOTES` holds votes in the United Nations by name, each as the votes in favor, against, the abstentions and the members that did not vote, such as `"ga-2024": (166, 3, 15, 9)`, and three made-up votes. `C.loop`, `C.tier` and `C.passes` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **autonomous weapon system** | aw-TON-uh-mus WEP-un SIS-tum | a weapon system that, once switched on, chooses and attacks targets without a person deciding each time | `C.SYSTEMS` |
        | **meaningful human control** | MEE-ning-ful HYOO-mun kun-TROHL | enough understanding of and influence over a weapon or other AI system for people to carry the moral and legal responsibility for what it does | `C.loop` |
        """),
        L.watch_out("A person in the loop is not yet in control: the person also needs the time, the information and the power to stop the system."),
        L.watch_out("A resolution of the General Assembly is a recommendation: it binds no state."),
        L.watch_out("Under consensus, one state can block, however many states agree."),
        L.watch_out("States have not agreed on what counts as an autonomous weapon system, so the same system can get different names."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge whether a weapon system keeps meaningful human control:

        1. Find out who decides each use of force: a person, or the system.
        2. If the system decides, find out whether a person watches it and can stop it in time.
        3. Ask whether its effects can be understood, predicted and explained, and whether it is aimed at people.
        4. Check the limits: on the kinds of target, on time, place and scale, and on the situations of use.
        5. Ask who answers for what the system does.
        6. Look at the rules that apply: the policy of the state, and the talks and votes at the United Nations.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Where does a person stand for the made-up system C, what does the proposal of the ICRC do with a predictable system aimed at people, and does the vote of December 2024 pass with two thirds and under consensus? The cell shows `C.loop` with 12 decisions, 5 approved and a person who watches, `C.tier` of `True` and `True`, and `C.passes` of 166 to 3 under `"two-thirds"` and under `"consensus"`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.loop(12, 5, True))
    print(C.tier(True, True))
    print(C.passes(166, 3, "two-thirds"))
    print(C.passes(166, 3, "consensus"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `on`: a person approved 5 of the 12 decisions of system C, so the system made the other 7 by itself, and the person can only watch and stop it. `prohibit`: a system aimed at people is ruled out, even when it is predictable. `True`: 166 votes in favor are far more than twice the 3 against. `False`: under consensus, 3 states against are enough to block. In Exercise 1, you write `loop`; in Exercise 2, `tier`; and in Exercise 3, `passes`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_loop():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who decides?

        `loop(decisions, approved, supervised)` gives where a person stands for a system that uses force. `decisions` is how many decisions to use force the system made, `approved` how many of them a person approved beforehand, and `supervised` is `True` when a person watches the system and can stop it. The function asks two questions in turn. The test after the first `if` should hold when a person approved each decision, and then the function gives `"in"`. Otherwise `if supervised:` gives `"on"`, and the last line gives `"out"`. Replace the `...` with a test that compares `approved` with `decisions`.

        The check calls `loop(10, 10, False)`, which should give `"in"`. Then `loop(10, 0, True)`, which should give `"on"`. Then more cases, with some of the decisions approved and with nobody watching, such as `loop(10, 4, True)`, among them.
        """),
        L.task("Make the test after the first `if` hold only when `approved` is the same number as `decisions`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_loop():
    box_loop = L.code_box("loop", lines=7)
    box_loop
    return (box_loop,)


@app.cell(hide_code=True)
def check_loop(box_loop):
    result_loop = L.check("loop", box_loop.value)
    result_loop
    return (result_loop,)


@app.cell(hide_code=True)
def hints_loop():
    L.hints(
        "loop",
        [
            "The first `if` should hold when a person approved every decision, and not when a person approved only some of them. Compare `approved` with `decisions`: which comparison holds only when the two are the same number?",
            "Check by hand: in `loop(10, 10, False)`, a person approved all 10 decisions, so it should give `\"in\"`. A hidden case is `loop(10, 4, True)`: a person approved 4 of the 10 decisions, so the system made 6 by itself; a person watches, so it should give `\"on\"`.",
            "`    if ___ == decisions:`",
        ],
        why="`approved == decisions` holds only when a person approved each decision; a system that made even one decision by itself is not in the loop.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tier():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Prohibit or regulate

        `tier(predictable, people)` gives what the proposal of the ICRC does with an autonomous weapon system. `predictable` is `True` when the effects of the system can be understood, predicted and explained, and `people` is `True` when the system is aimed at people. A system is prohibited when it is not predictable, or when it is aimed at people; every other system is regulated. Replace the `...` with that test: `not` turns `True` into `False`, and `or` holds when one of its two sides holds.

        The check calls `tier(True, False)`, which should give `"regulate"`. Then `tier(False, True)`, which should give `"prohibit"`. Then the two other kinds, `tier(False, False)` and `tier(True, True)`.
        """),
        L.task("Make the test after `if` hold for a system that is not `predictable`, and for a system aimed at `people`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tier():
    box_tier = L.code_box("tier", lines=5)
    box_tier
    return (box_tier,)


@app.cell(hide_code=True)
def check_tier(box_tier):
    result_tier = L.check("tier", box_tier.value)
    result_tier
    return (result_tier,)


@app.cell(hide_code=True)
def hints_tier():
    L.hints(
        "tier",
        [
            "The test should hold for a system that is not `predictable`, and just as well for a system aimed at `people`. Write the first with `not`, and join the two with `or`, which holds when one of its sides holds. Is one of the two reasons enough?",
            "Check by hand: `tier(False, True)` is a system that is not predictable and is aimed at people, so it should give `\"prohibit\"`. A hidden case is `tier(False, False)`: not predictable, and not aimed at people; one reason is enough, so it should give `\"prohibit\"` too.",
            "`    if ___ or people:`",
        ],
        why="`not predictable or people` holds when the system is not predictable, when it is aimed at people, or both; each reason by itself rules a system out.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_passes():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Does it pass?

        `passes(yes, no, rule)` gives whether a proposal passes. `yes` is the number of votes in favor, `no` the number of votes against, and `rule` the rule of decision. Abstentions do not appear: in the General Assembly, a state that abstains counts as not voting. Under `"consensus"`, a proposal passes only when nobody objects, so the function gives `no == 0`. Under `"two-thirds"`, a proposal needs at least two thirds of the votes cast, which comes down to at least twice as many votes in favor as against. Under any other rule, a simple majority, the function gives `yes > no`. Replace the `...` with the test for two thirds.

        The check calls `passes(166, 3, "two-thirds")`, which should give `True`. Then `passes(60, 40, "two-thirds")`, which should give `False`. Then more cases, under all three rules and with a vote right at two thirds, such as `passes(100, 50, "two-thirds")`, among them.
        """),
        L.task("Make the line under `\"two-thirds\"` hold when `yes` is at least twice `no`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_passes():
    box_passes = L.code_box("passes", lines=7)
    box_passes
    return (box_passes,)


@app.cell(hide_code=True)
def check_passes(box_passes):
    result_passes = L.check("passes", box_passes.value)
    result_passes
    return (result_passes,)


@app.cell(hide_code=True)
def hints_passes():
    L.hints(
        "passes",
        [
            "Two thirds of the votes cast should be in favor, so at most one third against: `yes` should be at least twice `no`. Which comparison still holds when `yes` is exactly twice `no`?",
            "Check by hand: in `passes(60, 40, \"two-thirds\")`, 60 is less than twice 40, so it should give `False`. A hidden case is `passes(100, 50, \"two-thirds\")`: 100 of the 150 votes are in favor, exactly two thirds, which is enough, so it should give `True`.",
            "`        return yes >= ___`",
        ],
        why="`yes >= 2 * no` holds when the votes in favor are at least two thirds of the votes cast; exactly two thirds is enough.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_control():
    mo.md(r"""
    ### Exercise 4. A button for each use

    A company sells an autonomous weapon system and says that it keeps meaningful human control: a person must press a button before the system uses force.
    """)
    return


@app.cell(hide_code=True)
def choice_control_cell():
    choice_control = L.choice(
        "control",
        question="What should you ask before you believe that?",
        options={
            "tests": "Whether the system scored well in its tests",
            "button": "Nothing: a button for each use of force puts a person in the loop",
            "right": "Whether the person understands the system, has the time and the information to judge each case and can stop it, and who answers for what it does",
            "law": "Nothing, as the law already settles it: a treaty of the United Nations requires a person in the loop, and every state that sells weapons has signed it and checks each system before it is sold",
        },
        correct="right",
        why={
            "right": "Right: a button is only control when the person behind it can judge and stop the system, and someone answers for the result. How could the company show that?",
            "tests": "Good tests say how the system did where it was tested, and not who decides in a new situation. Who decides there?",
            "button": "A person who presses a button within seconds, without the time or the information to judge, approves without deciding. Is that control?",
            "law": "No treaty requires that yet: the CCW gave its group of experts 2027 and 2028 to work on an instrument, and whether it will bind states is left open. What does a resolution of the General Assembly bind?",
        },
    )
    choice_control
    return (choice_control,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Ghost work: the people behind the data](/course/open/soc-ghost-work?lang=en), you saw the people behind AI whom its users never see. In [In, on or out of the loop](/course/open/hai-in-the-loop?lang=en), you placed a person in, on or out of the loop by the time there is to judge. Here, you used the same three places for weapons that use force, and saw what states do about them. Your `loop` showed that of the six made-up systems, two are in the loop, two on the loop and two out of it, even though a person approved 3 decisions of system E. Your `tier` showed that the proposal of the ICRC would prohibit three of the four kinds of system and regulate one. And your `passes` showed that the votes of the United Nations pass with a majority and with two thirds, while under consensus, a single state against is enough to block. Next on the route of this domain comes *AI in targeting and the laws of war*: the rules of the laws of war, and what they ask of AI that helps to choose targets.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_control, result_loop, result_passes, result_tier):
    L.wrap_up(result_loop, result_tier, result_passes, choice_control)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
