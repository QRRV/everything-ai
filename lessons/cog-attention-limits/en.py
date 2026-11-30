# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-attention-limits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-attention-limits", "en")
    C = L.checks   # the made-up scenes, blinked and changed, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="With the rule for proximity, a new group starts where two neighboring dots are more than a gap apart. How many groups do dots at 0, 1, 5, 6 and 7 form with a gap of 2?",
        options={
            "one": "One group of all five dots",
            "right": "Two: 0 and 1, then 5, 6 and 7",
            "five": "Five, one for each dot",
            "three": "Three, since each dot after a big gap starts a group, and 5, 6 and 7 all come after one",
        },
        correct="right",
        why={
            "right": "Right: 0 and 1 are 1 apart, 1 and 5 are 4 apart, more than 2, and 5, 6 and 7 are 1 apart each. In this lesson, the question turns around: what do people miss, even in plain view?",
            "one": "From 1 to 5, the distance is 4, more than the gap of 2. What happens there? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
            "five": "Neighbors 1 apart stay in one group with a gap of 2. Where is the only distance of more than 2? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
            "three": "Only the dot right after a big gap starts a group; 6 and 7 are close to 5 and join its group. How many big gaps are there? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_closure():
    quick_closure = L.choice(
        "quick-closure",
        question="Which Gestalt principle says that people see a complete shape even when its outline has gaps?",
        options={
            "proximity": "Proximity: what is close forms a group",
            "right": "Closure: an outline with gaps is seen as whole",
            "similarity": "Similarity: what is alike forms a group",
            "continuity": "Continuity: a line keeps its direction, so the eye follows it all around a shape until it closes",
        },
        correct="right",
        why={
            "right": "Right: with closure, the eye completes a shape that is not all there. In this lesson, you see the opposite: the eye can miss what is there in full.",
            "proximity": "Proximity groups dots that are close together; it says nothing about gaps in an outline. Which principle fills in the gaps? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
            "similarity": "Similarity groups things that are alike. Which principle makes a circle with gaps read as one circle? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
            "continuity": "Continuity is about lines that keep their direction, such as two lines that cross. Which principle completes a broken outline? See [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en).",
        },
    )
    quick_closure
    return (quick_closure,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    It feels as if you see everything in front of you. Yet what reaches your awareness is what your attention picks out, and the rest can pass unseen, even when it is large and in plain view. In this lesson, you meet three limits of attention: missing something unexpected while you focus on something else, missing a change between two views, and missing a second target that comes right after a first. With Python, you write a model of the third, and a check that finds every change between two scenes, which a computer does without any attention.

    **An everyday example.** You look for your glasses on a busy table, look right at them, and still do not see them, until someone points at them.
    """)
    return


@app.cell(hide_code=True)
def predict_gorilla():
    guess_gorilla = L.guess(
        "gorilla",
        question="In a study from 1999, viewers watched a video and counted the passes of one team. Meanwhile, a person in a gorilla suit walked through the scene, nine seconds on screen. What share of the viewers missed it? Answer before you read on.",
        options={
            "few": "Almost none of them",
            "tenth": "About one in ten",
            "right": "About half",
            "all": "Every one of them, since counting takes all of a viewer's attention",
        },
        reveal="**About half.** In the words of the APA Monitor, \"half of the observers failed to notice a person wearing a gorilla suit.\" The person in the suit \"stopped to face the camera, thumped its chest and walked off the screen\".",
    )
    guess_gorilla
    return (guess_gorilla,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Looking is not seeing.** In a chapter of an open textbook, the psychologist Daniel Simons describes **inattentional blindness** as "the surprising failure to notice an unexpected object or event when attention is focused on something else". In 1999, Simons and Christopher Chabris "instructed participants to count how many times a basketball passed between members of one team, ignoring the other team" (APA Monitor), and "Fully half the observers missed the gorilla when counting passes by the team in white." In the words of Simons: "Looking is not the same as seeing."

        **Missing a change.** With **change blindness**, people miss a change, even a large one. The APA Monitor puts it this way: "people often fail to detect change in their visual field, as long as the change occurs during an eye movement or when people's view is otherwise interrupted." In 1997, Ronald Rensink, Kevin O'Regan and James Clark showed that "when brief blank fields are placed between alternating displays of an original and a modified scene, a striking failure of perception is induced": "identification of changes becomes extremely difficult, even when changes are large and made repeatedly." Their abstract concludes that "attention is required to perceive change."

        **A blink of attention.** In a fast stream of items, shown "from 6 to about 20 items/s" in a study of 1992 by Raymond, Shapiro and Arnell, people look for two targets. In the words of the English Wikipedia, "people struggle to notice a second visual target in a rapid sequence" "if it appears 200 to 500 milliseconds after the first": the **attentional blink**. The study of 1992 found that "probes are poorly detected when they are presented during a 270-ms interval beginning 180 ms after the target", and that "Probes presented immediately after the target or later in the RSVP stream are accurately detected." Its authors wrote: "It is as if the perceptual and attentional mechanisms blink."

        **Why it matters.** According to Simons, "a minor delay in noticing something unexpected can mean the difference between a fender-bender and a lethal collision", and "Drivers simply do not notice how distracted they are when they are talking on a phone." The APA Monitor names "aviation and driving".

        **And a computer?** A program that compares two scenes place by place finds every change, large or small, without any attention: it checks every place, one after the other. In Exercise 2, you write one.

        The picture shows the three limits:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Inattentional blindness: three solid dots pass to each other between three hollow dots, while a star crosses the middle along a line. Change blindness: a scene of three shapes, then an empty frame, then the same scene with the square turned into a triangle. Attentional blink: a stream of items along a time line, with a first target T1 and a second target T2 that comes 300 ms later, inside the window from 200 to 500 ms.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **inattentional blindness** | in-uh-TEN-shuh-nul BLIND-nis | failing to notice an unexpected object or event while attention is on something else | |
        | **change blindness** | CHAYNJ BLIND-nis | failing to notice a change in a scene, even a large one, when the view is interrupted for a moment, such as by a blank screen or an eye movement | `changed(before, after)` |
        | **attentional blink** | uh-TEN-shuh-nul BLINK | missing a second target that comes shortly after a first one in a fast stream, roughly 200 to 500 milliseconds later | `blinked(gap)` |
        """),
        L.watch_out("Inattentional blindness is not a problem of the eyes: the viewers looked at the scene and still missed what their attention did not pick out."),
        L.watch_out("The window of 200 to 500 ms in this lesson is a model with round numbers. The study of 1992 found 180 to 450 ms."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To decide with the model whether a second target is missed:

    1. Find the times of the first and the second target in the stream.
    2. Subtract: the gap is the time of the second target minus the time of the first.
    3. If the gap is at least 200 and at most 500 ms, the model says the second target is missed.
    4. Otherwise, closer to the first target or later, the second target is seen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 and 2 for a stream of 10 items per second, so 100 ms per item, with the first target at place 3 and the second at place 6: the gap in milliseconds, and the first half of the test of step 3. Run the cell.
    """)
    return


@app.cell
def example_gap():
    ms_per_item = 100
    first = 3
    second = 6
    gap = (second - first) * ms_per_item
    print(gap)
    print(gap >= 200)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The second target comes `300` ms after the first: three places of 100 ms. `True` says that the gap is at least 200 ms; the other half of the test, at most 500 ms, is yours in Exercise 1. In Exercise 2, you leave time behind and compare two scenes place by place.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blinked():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The blink

        `blinked(gap)` gets `gap`, the time in milliseconds from the first target to the second, and gives back `True` when the model says the second target is missed: when `gap` is from 200 up to and including 500. Replace the `...` with that test. `>=` means at least, `<=` means at most, and `and` joins two comparisons into one that is true only when both are.

        The check calls `blinked(100)`, which should give `False`, since a target right after the first is seen. Then `blinked(300)`, which should give `True`, and `blinked(700)`, which should give `False`. Then other gaps, among them the edges 200 and 500.
        """),
        L.task("Write the test for a gap from 200 up to and including 500 milliseconds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blinked():
    box_blinked = L.code_box("blinked", lines=3)
    box_blinked
    return (box_blinked,)


@app.cell(hide_code=True)
def check_blinked(box_blinked):
    result_blinked = L.check("blinked", box_blinked.value)
    result_blinked
    return (result_blinked,)


@app.cell(hide_code=True)
def hints_blinked():
    L.hints(
        "blinked",
        [
            "`gap` is a number of milliseconds. The test has two parts: `gap` is at least 200, and `gap` is at most 500. Write each part as a comparison, and join the two with `and`.",
            "Check by hand with `blinked(700)`: 700 is at least 200, but not at most 500, so the whole test is false, and the model says the target is seen. The check expects `False`.",
            "`    return ___`",
        ],
        why="`gap >= 200 and gap <= 500` is true only when both comparisons are true: the gap is at least 200 and at most 500 ms, inside the window of the blink.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_changed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What changed?

        `changed(before, after)` gets two scenes of the same size. A scene is a list of rows, and each row is a string of shapes: `"o"` a circle, `"s"` a square, `"t"` a triangle and `"."` nothing. `before[r][c]` is the shape at row `r` and column `c`. `out` starts empty; the loops `for r in range(len(before))` and `for c in range(len(before[r]))` visit every place, and `out.append([r, c])` adds a place to the list. Replace the `...` with the test for a change: the shape at that place in `before` differs from the shape at the same place in `after`. `!=` means differs from.

        The check calls `changed(["os", "t."], ["os", "tt"])`, which should give `[[1, 1]]`. Then `changed(["ot"], ["ot"])`, which should give `[]`, since nothing changed, and `changed(["o.", ".s"], ["s.", ".o"])`, which should give `[[0, 0], [1, 1]]`. Then other scenes, among them `BEFORE` and `AFTER`.
        """),
        L.task("Write the test for a place where the shape in `before` differs from the shape in `after`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_changed():
    box_changed = L.code_box("changed", lines=8)
    box_changed
    return (box_changed,)


@app.cell(hide_code=True)
def check_changed(box_changed):
    result_changed = L.check("changed", box_changed.value)
    result_changed
    return (result_changed,)


@app.cell(hide_code=True)
def hints_changed():
    L.hints(
        "changed",
        [
            "In the loops, `before[r][c]` is the shape at row `r` and column `c` of the first scene, and `after[r][c]` is the shape at the same place in the second. `!=` is true when two values differ.",
            "Check by hand with `changed([\"os\", \"t.\"], [\"os\", \"tt\"])`: row 0 is the same in both scenes; in row 1, place 0 holds `\"t\"` in both, and place 1 holds `\".\"` before and `\"t\"` after. The check expects `[[1, 1]]`.",
            "`            if ___:`",
        ],
        why="`before[r][c] != after[r][c]` is true where the two scenes hold different shapes at the same place; the loops visit every place, so the function finds every change, however small, without any attention.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Which limit?

    Use what you know about the three limits.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="A driver talks on the phone, looks straight at a crossing, and does not notice a cyclist who rides onto it. Which limit of attention fits best?",
        options={
            "change": "Change blindness",
            "right": "Inattentional blindness",
            "blink": "The attentional blink",
            "eyes": "None: the eyes were simply too slow to take in the cyclist, since eyes need time to move",
        },
        correct="right",
        why={
            "right": "Right: attention was on the call, and the cyclist was unexpected. In the words of Daniel Simons, \"Drivers simply do not notice how distracted they are when they are talking on a phone.\" Which of the three limits would a blank screen between two views show?",
            "change": "Change blindness is about missing a change between two views, such as with a blank screen in between; here, nothing switched. What was attention busy with?",
            "blink": "The attentional blink is about a second target within about half a second of a first one, in a fast stream. What was attention busy with at the crossing?",
            "eyes": "The driver looked straight at the crossing, and \"Looking is not the same as seeing.\" What did attention pick out instead?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Seeing the whole: Gestalt principles](/course/open/cog-gestalt?lang=en), you saw how people group what they see into wholes; here, you saw that people can miss a whole object, a large change or a second target when attention is elsewhere. Your `changed` found every change by comparing every place. In *Attention in people and in neural networks*, you compare attention in people with the attention of a transformer, a different thing under the same name.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blinked, result_changed):
    L.wrap_up(result_blinked, result_changed, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
