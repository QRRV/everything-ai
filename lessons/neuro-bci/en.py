# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-bci. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-bci", "en")
    C = L.checks   # average and bits, the made-up pieces of EEG and speller, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en) and [Exponents and logarithms](/course/open/math-exp-log?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_eeg():
    quick_eeg = L.choice(
        "quick-eeg",
        question="EEG records the electrical activity of the brain with electrodes on the scalp. What is it good at?",
        options={
            "right": "Telling when the brain responds, to the millisecond",
            "where": "Telling where in the brain something happens, to the millimeter",
            "blood": "Following the blood flow, which comes later",
            "deep": "Recording single neurons deep inside the brain, one at a time, without opening the skull",
        },
        correct="right",
        why={
            "right": "Right: EEG is sharp about when and vague about where. A P300 speller needs just that: a response about 300 ms after a flash.",
            "where": "EEG sees the brain from the scalp, through the skull, so it is vague about where. What is it sharp about? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "blood": "Following the blood is what fMRI does, seconds after the activity. What does EEG pick up instead? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "deep": "Electrodes on the scalp pick up the activity of very many neurons at once, not one cell. What are they good at? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
        },
    )
    quick_eeg
    return (quick_eeg,)


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="What does `np.log2(8)` give?",
        options={
            "half": "`4.0`, half of 8",
            "natural": "About `2.08`, the natural logarithm of 8",
            "right": "`3.0`, since 2 to the power 3 is 8",
            "power": "`256.0`, since log2 raises 2 to the power of the number you give it",
        },
        correct="right",
        why={
            "right": "Right: `np.log2` asks which power of 2 gives the number. In this lesson, that power counts bits: a choice from 8 options carries 3 bits.",
            "half": "Halving is dividing by 2, not a logarithm. Which power of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "natural": "About 2.08 is `np.log(8)`, the logarithm with base e. Which base does `np.log2` use? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
            "power": "That is `2 ** 8`, the other way round. Which power of 2 gives 8? See [Exponents and logarithms](/course/open/math-exp-log?lang=en).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Some people think clearly but can no longer move or speak, for example late in the disease ALS. A brain-computer interface lets the brain send a message by itself: a letter on a screen, a cursor, a word. To do that, it has to find a tiny signal in a lot of noise, and it must say how fast it works, so that one interface can be compared with another. In this lesson, you average noisy pieces of EEG in Python until a response appears, and you count how many bits per minute a speller passes on.

    **An everyday example.** In a noisy café, a friend says your name once, and you may miss it. If the friend repeats it a few times, you catch it: your name stays the same each time, while the noise around it changes. What does repeating do to the noise?
    """)
    return


@app.cell(hide_code=True)
def predict_noise():
    guess_noise = L.guess(
        "noise",
        question="After one flash, the noise in a made-up piece of EEG swings about 10 microvolts. You average the pieces after 64 flashes. How large is the noise in the average? Answer before you read on.",
        options={
            "same": "Still about 10 microvolts: noise does not go away",
            "half": "About 5 microvolts, half",
            "right": "About 1.25 microvolts: 8 times smaller, the square root of 64",
            "all": "About 0.16 microvolts, 64 times smaller, since every extra flash divides the noise once more by the same amount",
        },
        reveal="**About 1.25 microvolts.** Averaging makes the noise smaller with the square root of the number of pieces, so 64 pieces give 8 times less noise, not 64 times. The response to the flash is the same each time, so it stays. In Exercise 1, you see it rise out of the noise.",
    )
    guess_noise
    return (guess_noise,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A message without muscles.** A review by Jonathan Wolpaw and others, in 2002, puts it like this: "A BCI is a communication system in which messages or commands that an individual sends to the external world do not pass through the brain's normal output pathways of peripheral nerves and muscles." That is a **brain-computer interface**, or BCI: a system that measures brain activity and turns it into commands for a computer or device, such as moving a cursor, typing letters or controlling a prosthetic arm. The idea is older than that review: in 1973, Jacques Vidal published *Toward Direct Brain-Computer Communication*.

        **The P300.** In 1965, Sutton and others found a wave in the EEG, a positive wave "which reaches peak amplitude at about 300 milliseconds". The review of 2002 describes when it comes: "Infrequent or particularly significant auditory, visual, or somatosensory stimuli, when interspersed with frequent or routine stimuli, typically evoke in the EEG over parietal cortex a positive peak at about 300 ms". P stands for positive, 300 for the milliseconds.

        **Too small to see.** After one flash, the P300 is lost: it is "embedded in the background EEG, which is at least an order of magnitude larger." The answer is to repeat the flash and average the pieces of EEG after it, since the P300 comes back the same way each time, while the noise does not. In the words of a study on averaging: "Ideally, if the ERP signal is constant, the signal-to-noise ratio of the average improves by the square root of the number of trials included in the average". An ERP, an event-related potential, is the response of the brain to one event, such as a flash. So 4 flashes halve the noise, and 64 flashes make it 8 times smaller. The pieces of EEG in Exercise 1 are made up, with a P300 of 8 microvolts and less noise than a real EEG.

        **The P300 speller.** In 1988, Lawrence Farwell and Emanuel Donchin turned this into a way to type: *Talking off the top of your head*. A grid of letters appears on a screen, and "This detection is achieved by repeatedly flashing rows and columns of the matrix." A later review describes the grid as "a matrix with six rows and columns". "When the elements containing the chosen character are flashed, a P300 is elicited," "and it is this P300 that is detected by the computer." That is a **P300 speller**: a brain-computer interface for typing that flashes the rows and columns of a grid of letters and finds the letter someone attends to from the P300 after the flashes of that letter. In the paper's words, "subjects can communicate 12.0 bits, or 2.3 characters, per min."

        **Two other signals.** A light that flickers at a fixed rate makes the EEG over the visual cortex swing at that same rate. Give each target on a screen its own rate, and the rate in the EEG shows which target someone looks at: that is SSVEP, for steady-state visually evoked potential. And moving a hand, or only imagining it, changes a rhythm of the motor cortex: such areas "often display 8–12 Hz EEG activity", and that rhythm, the mu rhythm, drops on the opposite side of the head. A study of motor imagery: "Such a mu ERD was found in all subjects during right and left hand motor imagery with a clear contralateral dominance." ERD, event-related desynchronization, is that drop; contralateral means on the opposite side. So a BCI can tell left from right.

        **How fast?** Wolpaw and others count the bits in one choice as B = log2 N + P log2 P + (1 − P) log2[(1 − P)/(N − 1)]. In the words of a later paper of the same group, "where N is the number of possible targets, and P is the probability that the target is hit." A perfect choice carries log2 N bits; mistakes take some away. "Bit rate or bits/min, can then be computed by dividing B by the trial duration in min." That is the **information transfer rate**: how fast a brain-computer interface passes on information, in bits per minute: the bits of one choice, from the number of options and the share of choices that come out right, times the number of choices per minute. The review of 2002 gives a limit of its time: "Current BCIs have maximum information transfer rates up to 10–25 bits/min."

        **Inside the skull.** Electrodes in or on the brain pick up far more than electrodes on the scalp, but need surgery. In 2023, Francis Willett and others reported a speech BCI with electrode arrays in the cortex of a participant who "can no longer speak intelligibly owing to amyotrophic lateral sclerosis". The attempted speech was "decoded at 62 words per minute, which is 3.4 times as fast as the previous record", which "begins to approach the speed of natural conversation (160 words per minute)".

        The picture shows a speller and two pieces of EEG on the same scale:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Left: the grid of a P300 speller, with the third row lit up; the circled letter P is the one someone attends to. Right: the EEG after one flash of a row with P swings wildly, and the average after 64 flashes is calm, with a small bump at 300 milliseconds, the P300.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **brain-computer interface** | BRAYN kum-PYOO-ter IN-ter-fayss | a system that measures brain activity and turns it into commands for a computer or device, such as moving a cursor, typing letters or controlling a prosthetic arm | `C.idea_picture(L.lang)` |
        | **P300 speller** | pee-three-HUN-dred SPEL-er | a brain-computer interface for typing that flashes the rows and columns of a grid of letters and finds the letter someone attends to from the P300 after the flashes of that letter | `average(trials)` |
        | **information transfer rate** | in-fer-MAY-shun TRANS-fur RAYT | how fast a brain-computer interface passes on information, in bits per minute: the bits of one choice, from the number of options and the share of choices that come out right, times the number of choices per minute | `bits(n, p)` |
        """),
        L.watch_out("A BCI reads a few signals, not thoughts. A P300 speller finds out which flash got a response, and nothing else."),
        L.watch_out("The pieces of EEG and the speller in Exercises 1 and 2 are made up, with less noise than a real EEG; a real speller needs more flashes and careful cleaning of the signal."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    A P300 speller, for one letter:

    1. Flash the rows and the columns of the grid one at a time, for several rounds, and cut out the piece of EEG after each flash.
    2. Average the pieces of each row and of each column: the noise shrinks, and the P300 stays.
    3. Pick the row and the column with the biggest bump about 300 ms after the flash: the letter where they cross is the choice.
    4. Count the bits of one choice from the number of options and the share that comes out right, and divide by the time for one choice.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 4 for perfect choices: `np.log2` gives the bits in a choice from 2, 4 and 36 options. Run the cell.
    """)
    return


@app.cell
def example_bits():
    import numpy as np

    for n in [2, 4, 36]:
        print(n, np.log2(n))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A choice from 2 options carries 1 bit, from 4 options 2 bits, and from the 36 letters of a speller about 5.17 bits. A speller that picks one letter every 10 seconds, without mistakes, passes on 6 times 5.17, about 31.0 bits per minute. In Exercise 1, you write step 2, the average. In Exercise 2, you add what mistakes cost, and the picture shows how many rounds of flashes give the most bits per minute.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_average():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Average the flashes

        `average(trials)` gets `trials`, the pieces of EEG after a number of flashes: one row per flash, and one column per moment after the flash. `import numpy as np` loads NumPy, and the line `trials = np.array(trials)` makes an array of `trials`. The return line should give the mean of each column: one number per moment, over all the flashes. Replace the `...`.

        The check calls `average([[1, 3], [5, 7]])`, two flashes of two moments each, which should give `[3.0, 5.0]`. Then `average([[4, -2, 0], [0, 2, 6]])`, which should give `[2.0, 0.0, 3.0]`, and `average([[5, 1], [-5, 1]])`, which should give `[0.0, 1.0]`. Then more flashes, and a single one.
        """),
        L.task("Average the pieces of EEG."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average():
    box_average = L.code_box("average", lines=7)
    box_average
    return (box_average,)


@app.cell(hide_code=True)
def check_average(box_average):
    result_average = L.check("average", box_average.value)
    result_average
    return (result_average,)


@app.cell(hide_code=True)
def hints_average():
    L.hints(
        "average",
        [
            "`trials` is an array with one row per flash and one column per moment. `.mean` takes an average, and `axis` says in which direction: one direction goes down the rows and gives one number per column, the other goes along each row and gives one number per row.",
            "Check by hand with `average([[1, 3], [5, 7]])`: the first moment has 1 and 5, their mean is 3; the second has 3 and 7, their mean is 5. So the check expects `[3.0, 5.0]`.",
            "`    return ___`",
        ],
        why="`trials.mean(axis=0)` goes down the rows: for each moment, the mean over all the flashes. The P300 is the same after every flash of the chosen row, so it stays, while the noise averages out.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bits():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Bits per choice

        `bits(n, p)` gives the bits in one choice from `n` options, when a share `p` of the choices comes out right. As in Exercise 1, the box starts with `import numpy as np`. If `p == 1`, every choice is right, and the function gives `np.log2(n)`. Otherwise, the return line adds three parts of the formula: `np.log2(n)`, `p * np.log2(p)` and `miss`, the part for the misses. The line `miss = ...` should give that part: the share that goes wrong, `1 - p`, times the log2 of what each of the `n - 1` wrong options gets of that share. Replace the `...`.

        The check calls `bits(2, 0.5)`, two options and right half the time, which does no better than guessing, so it should give `0.0`. Then `bits(2, 0.75)`, which should give about `0.1887`, and `bits(2, 0.9)`, about `0.531`. Then other numbers of options, such as the 36 letters of a speller.
        """),
        L.task("Count the bits of one choice."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bits():
    box_bits = L.code_box("bits", lines=9)
    box_bits
    return (box_bits,)


@app.cell(hide_code=True)
def check_bits(box_bits):
    result_bits = L.check("bits", box_bits.value)
    result_bits
    return (result_bits,)


@app.cell(hide_code=True)
def hints_bits():
    L.hints(
        "bits",
        [
            "`p` is the share of choices that come out right, so `1 - p` goes wrong, and those misses spread evenly over the `n - 1` wrong options: each gets a share `(1 - p) / (n - 1)`. `np.log2` gives the logarithm with base 2. `miss` is the share that goes wrong, times the log2 of the share each wrong option gets.",
            "Check by hand with `bits(2, 0.75)`: a quarter goes wrong, all of it to the one wrong option, and the log2 of 0.25 is -2, so the misses add 0.25 times -2, which is -0.5. With 1 bit for two options and 0.75 times the log2 of 0.75, about -0.31, the check expects about `0.1887`.",
            "`    miss = ___`",
        ],
        why="`(1 - p) * np.log2((1 - p) / (n - 1))` is the share of misses times the log2 of what each wrong option gets. It is never above 0, so mistakes always take bits away, and with right choices at chance, one in `n`, nothing is left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Many options or fast ones

    Use what you know about the information transfer rate.
    """)
    return


@app.cell(hide_code=True)
def choice_which_faster():
    choice_which = L.choice(
        "which",
        question="Speller A picks from 36 letters, is right 80% of the time and takes 10 seconds per letter. Switch B answers only yes or no, but is always right and takes 2 seconds per answer. Which passes on more bits per minute?",
        options={
            "many": "A, since 36 options carry more bits than 2",
            "right": "B: 30 bits per minute, against about 20.5 for A",
            "same": "Both the same, since the mistakes of A and the few options of B cancel out exactly once you work out the formula",
            "none": "Neither: a BCI passes on no bits",
        },
        correct="right",
        why={
            "right": "Right: A carries about 3.42 bits per letter, 6 times a minute, so about 20.5; B carries 1 bit, 30 times a minute. Fast and sure can beat many options. Which would you choose for someone who tires quickly?",
            "many": "Each letter of A does carry more bits, about 3.42, but A makes only 6 choices a minute, and B makes 30. What do you get when you multiply?",
            "same": "Work it out: A gives about 3.42 bits 6 times a minute, and B gives 1 bit 30 times. Are those the same?",
            "none": "A BCI that makes right choices passes on information, and the formula counts it in bits. How many for each?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Neurons, synapses and brain areas](/course/open/neuro-neurons?lang=en), neurons fired spikes; the EEG picks up the activity of very many of them at once, which is why it is so noisy. In [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), EEG was sharp about when: just what a P300 speller needs. In [Exponents and logarithms](/course/open/math-exp-log?lang=en), you met `np.log2`, which here counts bits. In [Random numbers and seeds](/course/open/np-random?lang=en), a generator with a fixed seed gave the same numbers every run, which is how the course made its pieces of EEG. In *Neuro-ethics and neurorights*, you ask who may record, keep and decode such brain data.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_average, result_bits):
    L.wrap_up(result_average, result_bits, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
