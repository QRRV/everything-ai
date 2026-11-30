# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-senses. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-senses", "en")
    C = L.checks   # the made-up heights and spreads, combine and combined_sd, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), and one about [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_scan():
    quick_scan = L.choice(
        "quick-scan",
        question="A researcher wants to know when the brain responds to a sound, to within milliseconds. Which method fits best?",
        options={
            "fmri": "fMRI, since it is sharp to about a millimeter",
            "right": "EEG, which follows changes within milliseconds",
            "line": "A line through reaction times, since it measures the brain directly",
            "late": "None of them: every brain scan is seconds late, whatever the method used",
        },
        correct="right",
        why={
            "right": "Right: EEG is sharp about when and vague about where; fMRI is sharp about where and seconds late. Each method is sharp about one thing and vague about another. In this lesson, you see how the brain itself combines senses that are each sharp in their own way.",
            "fmri": "fMRI is sharp about where, but it follows the oxygen in the blood and is seconds late. Which method follows changes within milliseconds? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "line": "A line through reaction times tells you about the steps of a mind, not about the brain itself. Which brain scan follows changes within milliseconds? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "late": "fMRI is seconds late, because it follows the oxygen in the blood; one of the methods is much faster. Which one? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
        },
    )
    quick_scan
    return (quick_scan,)


@app.cell(hide_code=True)
def quick_check_spread():
    quick_spread = L.choice(
        "quick-spread",
        question="Two people each judge the height of the same ridge five times, in millimeters: A says 54, 55, 55, 55 and 56, and B says 51, 53, 55, 57 and 59. Whose judgments have the larger standard deviation?",
        options={
            "a": "A, since most of its values are the same",
            "right": "B: its values lie further from the mean of 55",
            "same": "Neither: both have a mean of 55, so the same spread",
            "median": "You cannot tell without sorting the values and taking the median first",
        },
        correct="right",
        why={
            "right": "Right: the values of B lie 0 to 4 millimeters from the mean, those of A at most 1. In this lesson, each sense is such a person: the smaller the spread of its judgments, the more the brain trusts it.",
            "a": "Values that are mostly the same lie close to the mean, and that makes the spread small, not large. Which list lies further from its mean? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "same": "The mean says where the values lie, not how far apart they are. How far do the values of B lie from 55? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
            "median": "The standard deviation comes from the distances to the mean, not from the median. Which list lies further from its mean? See [Describing data: mean, median and spread](/course/open/stats-describe?lang=en).",
        },
    )
    quick_spread
    return (quick_spread,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    You know the world only through your senses, and every sense is a measurement with noise: in dim light you see less sharply, and with gloves on you feel less. Other animals measure other things: bees see ultraviolet light, and some animals find their way by echoes. When two senses report on the same thing, the brain has to combine them. In this lesson, you meet multisensory integration and cue combination: the brain weighs each sense by how reliable it is, close to the best that is possible. A robot that combines a camera with a touch sensor faces the same question. With Python, you combine two noisy measurements of one height, and see that the combination has a smaller spread than each sense alone.

    **An everyday example.** You hold a cup of tea and want to know how full it is. You look at it, and you feel how heavy it is in your hand. In good light, you go by what you see; in the dark, what your hand feels counts for more.
    """)
    return


@app.cell(hide_code=True)
def predict_combine():
    guess_combine = L.guess(
        "combine",
        question="You look at a ridge and feel it with your hand. Your eyes say 54 mm, your hand says 58 mm, and your eyes are twice as sharp: a spread of 1 mm against 2 mm (made-up numbers). Which height does your brain settle on, according to the rule of Ernst and Banks? Answer before you read on.",
        options={
            "eyes": "54 mm: the eyes win, since they are sharper",
            "middle": "56 mm: exactly in the middle of the two",
            "right": "About 54.8 mm: near the eyes, a bit toward the hand",
            "hand": "58 mm: touch wins, since the hand touches the ridge itself and the eyes only see it",
        },
        reveal="**About 54.8 mm.** Twice as sharp is four times as reliable: the reliability of a sense is 1 divided by the square of its spread, so 1 for the eyes and 0.25 for the hand. The eyes get 1 / 1.25 = 0.8 of the weight and the hand 0.2: 0.8 × 54 + 0.2 × 58 = 54.8. Ernst and Banks (2002) found height judgments \"remarkably similar to those predicted by the MLE integrator\", the model that combines by this rule.",
    )
    guess_combine
    return (guess_combine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The senses.** In the words of the English Wikipedia, "A sense is a biological system used by an organism for sensation": it gathers information by detecting stimuli, such as light, sound or pressure. "Although, in some cultures, five human senses were traditionally identified as such (namely sight, smell, touch, taste, and hearing), many more are now recognized", such as the sense of balance. And "Senses used by non-human organisms are even greater in variety and number." Some animals "are able to detect electrical fields and magnetic fields, air moisture, or polarized light"; others use "echolocation", as bats do; and some have senses that people lack, such as "the heat sensors of snakes" and "the ultraviolet light sensors of bees". Each species senses a different world: a bee sees ultraviolet light that your eyes do not catch.

        **Every sense is a noisy measurement.** If you judge the height of the same ridge ten times, your answers differ a little each time: they have a spread, the standard deviation of [Describing data: mean, median and spread](/course/open/stats-describe?lang=en). A sharp sense has a small spread; in dim light, or with noise in the picture, seeing gets a larger one.

        **Multisensory integration.** Often several senses report on the same thing: you see a ball and hear it bounce, you see a cup and feel it. **Multisensory integration** is, in the words of a psychology glossary of Lancaster University, "The process by which separate sensory cues to (typically) the same event in the external environment are combined (integrated) into a single multisensory percept." A cue is one such piece of information, such as what your eyes say about a height.

        **Cue combination.** How should the brain combine two cues that disagree? Take the average? Trust the sharpest sense? In 2002, Marc Ernst and Martin Banks tested a third answer. In their experiment, "Observers looked at and/or felt a raised ridge" and "judged its height". Four observers took part. To make seeing less reliable, the researchers added noise to the picture of the ridge, in four steps from 0 to 200 percent: "As the noise increased from 0 to 200%, the visual discrimination thresholds increased from 0.04 to 0.2 times the average height." The rule they tested is **cue combination** by reliability:

        - The reliability of a sense is 1 divided by the square of its spread: half the spread is four times as reliable.
        - Each sense gets as its weight its share of the reliability of both: for seeing, its reliability divided by the two reliabilities added up. The weights add up to 1.
        - The combined height is each height times its weight, added up.
        - The reliabilities add up as well, so the combination is more reliable than each sense alone: its spread is smaller than the smaller of the two spreads.

        With a sharp picture, seeing gets most of the weight; with much noise, touch takes over. The people in the experiment did just that: their height judgments were "remarkably similar to those predicted by the MLE integrator", the model that combines by this rule. The picture shows the rule for a ridge that looks 54 mm high and feels 58 mm high (the lesson's own numbers):
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The narrower and taller a curve, the smaller its spread. Seeing, with a spread of 1 mm, is sharper than touch, with 2 mm. Both together lie at 54.8 mm, close to seeing, with a spread of 0.89 mm: narrower than either sense alone.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **multisensory integration** | MUL-tee-SEN-suh-ree in-tuh-GRAY-shun | how the brain combines information from different senses, such as sight and sound, into one picture, relying more on the sense that is more reliable at that moment | — |
        | **cue combination** | KYOO kom-bih-NAY-shun | combining several cues to the same quantity, each weighted by its reliability, 1 divided by the square of its spread; the combination has a smaller spread than each cue alone | `w_seen * seen + w_felt * felt` |
        """),
        L.watch_out("Weighing by reliability is neither taking the average nor trusting the sharpest sense: with spreads of 1 and 2 mm, seeing gets 0.8 of the weight and touch 0.2, and when seeing gets noisier, touch counts for more."),
        L.watch_out("The reliability is 1 divided by the square of the spread, not 1 divided by the spread: a sense with half the spread counts four times as much, not twice as much."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To combine two senses that report on the same height:

    1. Give each sense its reliability: 1 divided by the square of its spread.
    2. Give each sense its weight: its reliability divided by the two reliabilities added up. The weights add up to 1.
    3. Multiply each height by its weight, and add the two up: the combined height.
    4. Add the two reliabilities up: the reliability of the combination. Its spread is 1 divided by the square root of that.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 3 for seeing with a spread of 1 mm and touch with a spread of 2 mm, with the weights of 0.8 and 0.2 already given. `**` raises a number to a power: `2 ** 2` is 4. Run the cell.
    """)
    return


@app.cell
def example_weights():
    sd_eyes = 1
    sd_hand = 2
    print(1 / sd_eyes ** 2)
    print(1 / sd_hand ** 2)
    print(round(0.8 * 54 + 0.2 * 58, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Seeing is four times as reliable as touch: `1.0` against `0.25`, for half the spread. With 0.8 of the weight for seeing and 0.2 for touch, the combined height is `54.8`, close to what you see. In Exercise 1, you work out the weights from the spreads yourself; in Exercise 2, you work out the spread of the combination.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_combine():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Weigh the senses

        `combine(seen, felt, sd_seen, sd_felt)` gets the height you see and the height you feel, in millimeters, and the spread of each sense. `r_seen` and `r_felt` are the reliabilities of the two senses. Replace the `...` with the weight of seeing, `w_seen`: its share of the reliability of both. `w_felt` gets the rest, and the function gives back the combined height, rounded with `round` to 2 decimals.

        The check calls `combine(54, 58, 1, 2)`, which should give `54.8`. Then `combine(55, 55, 1, 2)`, which should give `55.0`, and `combine(50, 60, 1, 2)`, which should give `52.0`. Then other heights and spreads, among them the four steps of noise, with a spread of 1 to 4 mm for seeing.
        """),
        L.task("Write the weight of seeing, from the two reliabilities."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combine():
    box_combine = L.code_box("combine", lines=7)
    box_combine
    return (box_combine,)


@app.cell(hide_code=True)
def check_combine(box_combine):
    result_combine = L.check("combine", box_combine.value)
    result_combine
    return (result_combine,)


@app.cell(hide_code=True)
def hints_combine():
    L.hints(
        "combine",
        [
            "`r_seen` and `r_felt` are the reliabilities of seeing and touch, and `w_seen` should be the share of seeing in the two together: a number from 0 to 1, larger for the more reliable sense.",
            "Check by hand with `combine(54, 58, 1, 2)`: `r_seen` is 1.0 and `r_felt` is 0.25, which makes 1.25 together. Which share of 1.25 is 1.0? The check expects `54.8`.",
            "`    w_seen = ___`",
        ],
        why="`w_seen` is `r_seen` divided by the reliabilities of both senses added up: the share of seeing. `w_felt` gets the rest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_combined_sd():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Sharper together

        `combined_sd(sd_seen, sd_felt)` gets the spread of seeing and the spread of touch, and gives back the spread of the combination. `r_seen` and `r_felt` are the reliabilities again. Replace the `...` with `r_both`, the reliability of the two senses together. The last line turns it back into a spread: `** 0.5` takes the square root, and `round` keeps 3 decimals.

        The check calls `combined_sd(1, 2)`, which should give `0.894`, less than the 1 mm of seeing alone. Then `combined_sd(2, 2)`, which should give `1.414`, and `combined_sd(4, 2)`, which should give `1.789`. Then other spreads.
        """),
        L.task("Write the reliability of the two senses together."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combined_sd():
    box_combined_sd = L.code_box("combined_sd", lines=6)
    box_combined_sd
    return (box_combined_sd,)


@app.cell(hide_code=True)
def check_combined_sd(box_combined_sd):
    result_combined_sd = L.check("combined_sd", box_combined_sd.value)
    result_combined_sd
    return (result_combined_sd,)


@app.cell(hide_code=True)
def hints_combined_sd():
    L.hints(
        "combined_sd",
        [
            "`r_seen` and `r_felt` are the reliabilities of the two senses, and `r_both` should be the reliability of the two together. In cue combination, a second sense adds its own reliability.",
            "Check by hand with `combined_sd(2, 2)`: `r_seen` and `r_felt` are both 0.25, and together they should make 0.5; 1 divided by the root of 0.5 rounds to `1.414`. Which way of putting 0.25 and 0.25 together gives 0.5?",
            "`    r_both = ___`",
        ],
        why="`r_seen + r_felt` is the reliability of the combination: the reliabilities add up, so the spread of the combination is smaller than the spread of each sense alone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_noise():
    mo.md(r"""
    ### Exercise 3. More noise

    Use what Ernst and Banks found.
    """)
    return


@app.cell(hide_code=True)
def choice_noise_cell():
    choice_noise = L.choice(
        "noise",
        question="Ernst and Banks added noise to the picture of the ridge in four steps, while touch stayed the same. What happened to the height people judged, as cue combination predicts?",
        options={
            "eyes": "It stayed close to what they saw, since people trust their eyes most",
            "half": "It stayed halfway between the two, since the brain cannot tell which sense is better",
            "right": "It moved toward what they felt, as seeing got less reliable",
            "switch": "It stayed with seeing until the picture was useless, and then jumped to touch at once, without the steps between",
        },
        correct="right",
        why={
            "right": "Right: with more noise, seeing gets a smaller share of the reliability, so touch gets more weight; Ernst and Banks found judgments close to that rule. A robot that combines a camera with a touch sensor could weigh them the same way. Where else would you combine two noisy measurements?",
            "eyes": "With a noisy picture, the spread of seeing grows, and its reliability drops with the square of that spread. What does that do to the weight of seeing?",
            "half": "The weights follow the spreads, and the spread of seeing grew with the noise. Would the weights stay at half each?",
            "switch": "The weights change step by step with the spreads, without a jump. Where does the height lie when both senses have a spread of 2 mm?",
        },
    )
    choice_noise
    return (choice_noise,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), you saw that each way of measuring a mind is sharp about one thing and vague about another; the senses of the brain are measurements of the same kind. With [Describing data: mean, median and spread](/course/open/stats-describe?lang=en), the spread became a number to weigh with: 1 divided by its square. In *From eye to object: how vision works*, you follow one sense, seeing, from the eye to recognizing an object.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_noise, result_combine, result_combined_sd):
    L.wrap_up(result_combine, result_combined_sd, choice_noise)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
