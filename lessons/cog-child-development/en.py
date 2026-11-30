# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-child-development. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-child-development", "en")
    C = L.checks   # the made-up looking times, the course's ways, count_longer and by_luck, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_exemplar():
    quick_exemplar = L.choice(
        "quick-exemplar",
        question="How does the exemplar model decide the kind of a new item?",
        options={
            "rule": "With a list of rules",
            "right": "By its similarity to every stored example of each kind",
            "proto": "By its distance to one typical example per kind",
            "first": "By the first example of each kind that comes to mind, since memory keeps only one example of a kind",
        },
        correct="right",
        why={
            "right": "Right: the exemplar model adds up the similarities to all stored examples. In this lesson, you see what babies seem to know before they have seen many examples at all.",
            "rule": "The exemplar model keeps no rules: it keeps examples. Which of them does a new item get compared with? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
            "proto": "One typical example per kind is the prototype model. What does the exemplar model compare a new item with? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
            "first": "The exemplar model assumes that every example stays in memory. Which examples count, then? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
        },
    )
    quick_exemplar
    return (quick_exemplar,)


@app.cell(hide_code=True)
def quick_check_basic():
    quick_basic = L.choice(
        "quick-basic",
        question="Furniture, chair and kitchen chair are three levels of one hierarchy. Which is the basic level?",
        options={
            "low": "Kitchen chair",
            "right": "Chair, the level in between",
            "general": "Furniture, the most general level",
            "none": "None: people name and picture all three levels equally easily",
        },
        correct="right",
        why={
            "right": "Right: chair is the most general level whose members still share many attributes. In this lesson, you see that children seem to bring some knowledge with them before they learn such words.",
            "low": "Kitchen chair has hardly more shared attributes than chair. Which level is the most general one that still has many? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
            "general": "The members of furniture share few attributes: 3, in the study of Rosch and colleagues. At which level does the count jump? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
            "none": "People named and pictured one level more easily than the others. Which one? See [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en).",
        },
    )
    quick_basic
    return (quick_basic,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A baby of five months cannot tell you what it knows, and yet psychologists have found ways to ask. What a baby knows before much learning, and how a child learns after that, are old questions about people, and also about machines: should a learning system start empty, or with some knowledge built in? Is it better to learn alone, or with help? In this lesson, you meet three answers from psychology: core knowledge, Piaget's stages and Vygotsky's help. With Python, you count how many babies in a group looked longer at an impossible event, and compute how often luck alone would give that many.

    **An everyday example.** When a coin vanishes in a magic trick, adults stare. Babies stare too, at events that should not be possible.
    """)
    return


@app.cell(hide_code=True)
def predict_drawbridge():
    guess_drawbridge = L.guess(
        "drawbridge",
        question="In 1985, Renée Baillargeon, Elizabeth Spelke and Stanley Wasserman showed babies of about five months a screen that turned up like a drawbridge, with a box hidden behind it. In one event, the screen stopped at the box; in the other, it turned on through the place of the box, as if the box were gone. Which event did the babies look at longer? Answer before you think it through.",
        options={
            "possible": "The event in which the screen stopped at the box",
            "same": "Both events equally long",
            "right": "The event in which the screen went through the box",
            "forgot": "Neither: at five months, a baby forgets a box as soon as it is hidden, so the two events look alike",
        },
        reveal="**The event in which the screen went through the box.** In the words of the paper: \"infants looked reliably longer at the impossible than at the possible event\". The babies seem to have expected the box to stop the screen.",
    )
    guess_drawbridge
    return (guess_drawbridge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Looking as an answer.** Babies cannot answer questions, but they do look, and they tend to look longer at what surprises them. That gives a method, **violation of expectation**: show a possible and an impossible event, and when babies look longer at the impossible one, they seem to have expected something else. In the study of the guess, by Renée Baillargeon, Elizabeth Spelke and Stanley Wasserman (1985), the screen first turned through 180 degrees again and again with no box behind it, until each baby looked at it less: a "50% or greater decrease in looking time on 3 consecutive trials, relative to the infant's looking time on the first 3 trials." Then a box stood behind the screen:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In the possible event, "the screen stopped when it reached the occluded box"; in the impossible event, it "kept on going as though the box were no longer there!" The 21 babies were between 4 months and 24 days and 5 months and 26 days old, and "infants looked reliably longer at the impossible than at the possible event". The full turn of 180 degrees was the movement they had grown used to, and still it got the longer look once the box stood behind the screen. A control group of 22 babies saw the same two movements without a box, and showed no clear difference between them. The authors concluded that "infants as young as 5 months of age understand that objects continue to exist when occluded".

        **Core knowledge.** For Elizabeth Spelke and Katherine Kinzler (2007), such results point to **core knowledge**: "Human cognition is founded, in part, on four systems for representing objects, actions, number, and space." The four are about "inanimate objects and their mechanical interactions", "agents and their goal-directed actions", "sets and their numerical relationships of ordering, addition and subtraction" and "places in the spatial layout and their geometric relationships", and they add "a fifth system for representing social partners". Objects follow three principles: "cohesion (objects move as connected and bounded wholes)", "continuity (objects move on connected, unobstructed paths)" and "contact (objects do not interact at a distance)". A screen that turns through a box breaks them. For number, Karen Wynn (1992) wrote: "Here I show that 5-month-old infants can calculate the results of simple arithmetical operations on small numbers of items".

        **Piaget's stages.** Jean Piaget saw children develop in four stages, in the words of the English Wikipedia: "the sensorimotor stage, the preoperational stage, the concrete operational stage, and the formal operational stage." The first runs from birth until language. The preoperational stage begins near the age of two and "lasts up until the age of seven."; the concrete operational stage "occurs between the ages of 7 and 11"; and the formal operational stage is "beginning at age 11 and finalizing around 14–15". In the concrete stage, a child grasps conservation: "Conservation is the awareness that altering a substance's appearance does not change its basic properties." Water poured from a wide glass into a tall, thin one stays the same amount, although it stands higher. In Piaget's account, "infants are not supposed to understand that a completely hidden object still exists until they are eight to twelve months old.": months later than the five months of the drawbridge study.

        **A telling error.** In Piaget's A-not-B task, "An experimenter hides an attractive toy under box "A" within the baby's reach." The baby finds it there a few times. Then "the experimenter moves the toy under box "B", also within easy reach of the baby." According to the English Wikipedia, babies of 10 months or younger typically search at A again, although they saw the toy go to B, and children of 12 months or older typically do not. "Piaget called this phenomenon A-not-B error." Other explanations exist: Linda Smith and Esther Thelen found that "the length of wait time was one of the crucial elements of the task that is influenced by age."

        **Vygotsky's help.** Lev Vygotsky looked at what a child can do with help. The **zone of proximal development** is the distance between what a child can do alone and what the child can do with help from an adult or a more capable peer; that is the lesson's own wording of the idea in Vygotsky's writings, published in English as *Mind in Society* (1978). A task the child can already do alone needs no help, and a task that is too hard even with help stays out of reach: the zone lies in between.

        **When is a difference big enough?** Babies differ, and one baby may look longer at either event for no reason at all. How many babies of a group must look longer at the impossible event before luck is a poor explanation? Take luck as a coin toss per baby: with no preference, each baby looks longer at either event with a chance of one half. Then every pattern of `n` babies is equally likely, such as LSL for 3 babies, with L for a longer look at the impossible event and S for a shorter one. There are `2 ** n` patterns: 8 for 3 babies, 65,536 for 16. `ways(n, j)` counts the patterns with exactly `j` babies who look longer: for 3 babies, 1, 3, 3 and 1, for `j` from 0 to 3. The chance that at least `k` of `n` babies look longer by luck is the number of patterns with `k` or more, divided by `2 ** n`. The lesson's two groups of 16 babies are made up: with the box, 13 looked longer at the impossible event, which luck gives in 697 of the 65,536 patterns, about 1%; without the box, 9 looked longer at the full turn, which luck gives about 40% of the time.

        **In AI.** Alan Turing (1950) proposed to start from a child, instead of from the adult mind: "why not rather try to produce one which simulates the child's? If this were then subjected to an appropriate course of education one would obtain the adult brain." Piloto and colleagues (2022) gave the method of this lesson to a model, in *Intuitive physics learning in a deep-learning model inspired by developmental psychology*: "a model that we nickname PLATO, for Physics Learning through Auto-encoding and Tracking Objects." In place of a looking time, they measured surprise as prediction error: "To calculate surprise for a given video, we compute for each frame the model’s prediction error". PLATO learned from "a total of 300,000 videos" and showed the effect for "continuity, directional inertia, object persistence, solidity and unchangeableness"; for models without objects, "VoE effects were severely diminished or absent". And in *Curriculum Learning* (2009), Yoshua Bengio and colleagues began: "Humans and animals learn much better when the examples are not randomly presented but organized in a meaningful order which illustrates gradually more concepts, and gradually more complex ones." Training examples from easy to hard resemble teaching in the zone of proximal development; that comparison is the lesson's own.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **violation of expectation** | vy-uh-LAY-shun uv ek-spek-TAY-shun | a method for finding out what babies expect: show a possible and an impossible event, and when babies look longer at the impossible one, they seem to have expected something else | `count_longer(possible, impossible)` |
        | **core knowledge** | KOR NOL-ij | a small set of basic systems for objects, numbers, places and other agents that babies seem to have from very early on, and on which later learning builds | — |
        | **zone of proximal development** | ZOHN uv PROK-sih-mul dih-VEL-up-ment | the distance between what a child can do alone and what the child can do with help from an adult or a more capable peer: the zone in which help makes a difference, after Lev Vygotsky | — |
        """),
        L.watch_out("A longer look shows that an event differs for the baby, not what the baby thinks about it. The control group answers one doubt: without the box, the full turn got no clear extra look, so the movement alone does not explain the longer look with the box."),
        L.watch_out("A chance of about 1% by luck does not make the result 99% sure. It says how rare 13 of 16 would be if babies had no preference at all; whether the babies understood the box is a further step."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To judge a looking-time result:

    1. For each baby, compare the looking times at the possible and the impossible event.
    2. Count the babies who looked longer at the impossible event: `k` of `n`.
    3. Take luck as a coin toss per baby: all `2 ** n` patterns of `n` babies are equally likely.
    4. Add up the patterns with `k` or more babies who look longer: `ways(n, j)` for each `j` from `k` to `n`.
    5. Divide by `2 ** n`: the chance of such a result by luck. The smaller it is, the worse luck explains the result.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The recipe for 3 babies, by hand: the times at the possible event in `before`, at the impossible event in `after`, and the 8 patterns written out with L and S. `>` is true when the left number is larger. Run the cell.
    """)
    return


@app.cell
def example_patterns():
    before = [12, 9, 15]
    after = [18, 14, 13]
    k = 0
    for i in range(3):
        if after[i] > before[i]:
            k = k + 1
    print(k)
    patterns = ["SSS", "SSL", "SLS", "SLL", "LSS", "LSL", "LLS", "LLL"]
    as_many = 0
    for p in patterns:
        hits = 0
        for c in p:
            if c == "L":
                hits = hits + 1
        if hits >= k:
            as_many = as_many + 1
    print(as_many, len(patterns), as_many / len(patterns))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `2` of the 3 babies looked longer at the impossible event. `4` of the `8` patterns have 2 or more L's, SLL, LSL, LLS and LLL, so luck gives a result like this half the time: `0.5`. With 3 babies, no result is rare: even LLL comes up once in 8. In Exercise 1, you count the babies in a function; in Exercise 2, you compute the chance for 16 babies, whose 65,536 patterns nobody writes out.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who looked longer?

        `count_longer(possible, impossible)` gets two lists of looking times in seconds: `possible[i]` and `impossible[i]` are the times of baby `i`. The loop `for i in range(len(possible))` goes through the babies, and `count` counts the babies who looked longer at the impossible event; a baby who looked equally long at both does not count. Replace the `...` with that condition.

        The check calls `count_longer([12, 9, 15], [18, 14, 13])`, which should give `2`, `count_longer([20, 11, 16, 9], [26, 10, 21, 17])`, which should give `3`, and `count_longer([8, 14], [7, 12])`, which should give `0`. Then other groups, among them the two made-up groups of 16 babies, an empty group and babies who looked equally long at both events. The picture runs your function on each baby of the two groups, and on each group as a whole.
        """),
        L.task("Write the condition under which a baby counts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=7)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "Baby `i` counts when the time in `impossible[i]` is larger than the time in `possible[i]`. `>` is true when the left number is larger.",
            "Check by hand with the first case: 18 against 12 and 14 against 9 are longer looks at the impossible event, and 13 against 15 is not, so 2 babies count. Should a baby with 10 and 10 count?",
            "`        if ___:`",
        ],
        why="`impossible[i] > possible[i]` is true only when baby `i` looked longer at the impossible event: equal times do not count, and neither does a longer look at the possible event.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_luck():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Could it be luck?

        `by_luck(k, n)` gives the chance that at least `k` of `n` babies look longer at the impossible event by luck. `ways(n, j)` is given: the number of patterns of `n` babies in which exactly `j` babies look longer. The loop `for j in range(k, n + 1)` goes through every `j` from `k` to `n`, and `total` adds up their patterns. Replace the `...` with the chance.

        The check calls `by_luck(13, 16)`, which should give `0.0106353759765625`, `by_luck(9, 16)`, which should give `0.4018096923828125`, and `by_luck(0, 16)`, which should give `1.0`. Then other values of `k` and `n`, among them the 3 babies of the worked example and a `k` larger than `n`. The picture runs your function for every `k` from 0 to 16, with 16 babies.
        """),
        L.task("Write the chance by luck."),
    ])
    return


@app.cell(hide_code=True)
def exercise_luck():
    box_luck = L.code_box("luck", lines=6)
    box_luck
    return (box_luck,)


@app.cell(hide_code=True)
def check_luck(box_luck):
    result_luck = L.check("luck", box_luck.value)
    result_luck
    return (result_luck,)


@app.cell(hide_code=True)
def hints_luck():
    L.hints(
        "luck",
        [
            "A chance is a share of all patterns: the patterns with `k` or more, which `total` holds after the loop, divided by the number of all patterns of `n` babies. Each baby doubles that number, and `**` raises a number to a power.",
            "Check by hand with 3 babies and `k` = 2: `total` is 3 + 1 = 4, 3 babies have 8 patterns, and 4 of 8 is 0.5. How many patterns do 16 babies have?",
            "`    return ___`",
        ],
        why="`total / 2 ** n` is the share of all `2 ** n` patterns in which `k` or more babies look longer: the chance of such a result if no baby had a preference.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zone():
    mo.md(r"""
    ### Exercise 3. Help that helps

    Use the idea of Vygotsky.
    """)
    return


@app.cell(hide_code=True)
def choice_zone_cell():
    choice_zone = L.choice(
        "zone",
        question="A child can do a puzzle of 12 pieces alone and a puzzle of 24 pieces with a parent's help, and cannot do a puzzle of 100 pieces, even with help. Which puzzle lies in the zone of proximal development?",
        options={
            "alone": "The puzzle of 12 pieces, which the child can do alone",
            "right": "The puzzle of 24 pieces, done with the parent's help",
            "hard": "The puzzle of 100 pieces, since the hardest task teaches the most",
            "all": "All three, since the zone covers every task a child gets, whether done alone, with help or not at all",
        },
        correct="right",
        why={
            "right": "Right: the zone lies between what the child can do alone and what the child can do with help. Which puzzle comes into the zone once the child can do 24 pieces alone?",
            "alone": "The child can do this puzzle without help. Where does help make a difference?",
            "hard": "Even with help, the child cannot do this puzzle. Which task can the child do with help, but not alone?",
            "all": "The zone is only part of all tasks: those a child cannot yet do alone, but can do with help. Which puzzle is that?",
        },
    )
    choice_zone
    return (choice_zone,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Concepts and categories: prototypes and exemplars](/course/open/cog-concepts-categories?lang=en), people sorted new things by the examples they had learned; babies of five months seem to expect things of objects before they have seen many examples, and children learn more with the right help. In *Reading is predicting: surprisal and garden paths*, you see how readers predict the next word, and how a word that is hard to predict takes longer to read.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_zone, result_count, result_luck):
    L.wrap_up(result_count, result_luck, choice_zone)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
