# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-creative-tool. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-creative-tool", "en")
    C = L.checks   # tilt, walk and respond, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en), and one about [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_net():
    quick_net = L.choice(
        "quick-net",
        question="AI could save 1,400 million tons of CO2 a year elsewhere. A rebound eats three quarters of that saving, and the AI itself emits 350 million tons. What is the net effect?",
        options={
            "gross": "1,050: 1,400 minus 350",
            "right": "0: a quarter of 1,400 is left, 350, minus 350",
            "quarter": "350",
            "both": "-1,050: the rebound and the AI's own CO2 are both taken off the saving, so AI costs far more than it saves",
        },
        correct="right",
        why={
            "right": "Right: a rebound of three quarters leaves a quarter of the saving, 350 million tons, and the AI's own 350 take all of it away. Would the same AI bring a net gain with a smaller rebound?",
            "gross": "That leaves out the rebound: it eats three quarters of the saving first. What is left of 1,400 then, before you take off 350? See [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en).",
            "quarter": "350 is what the rebound leaves of the saving, but the AI itself emits 350 too. What is left after you take that off? See [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en).",
            "both": "The rebound eats a share of the saving, three quarters, not the whole of it plus more. How much of 1,400 is left, and what does taking off 350 give? See [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en).",
        },
    )
    quick_net
    return (quick_net,)


@app.cell(hide_code=True)
def quick_check_kind():
    quick_kind = L.choice(
        "quick-kind",
        question="A made-up program joins two familiar ideas, a chess board and a garden, into a garden laid out in squares. Which of Margaret Boden's kinds of creativity is that?",
        options={
            "exploratory": "Exploratory",
            "right": "Combinational: familiar ideas joined in a new way",
            "transformational": "Transformational: the rules of what a garden can be change, so that gardens no one could make before become possible",
            "none": "None: a program only copies",
        },
        correct="right",
        why={
            "right": "Right: two familiar ideas meet in an unfamiliar way. What would the program have to do to explore the rules of gardens instead?",
            "exploratory": "Exploratory creativity finds a new place within the rules of one style, and here two ideas from different places are joined. Which kind joins familiar ideas? See [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en).",
            "transformational": "Transformational creativity changes the rules of a style, and here two familiar ideas are only joined. Which kind is that? See [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en).",
            "none": "Boden asks whether an idea is novel, surprising and valuable, not who or what made it, and joining two familiar ideas is one of the kinds of Boden. Which one? See [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en).",
        },
    )
    quick_kind
    return (quick_kind,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en), you weighed who pays for the electricity, the water and the CO2 of AI. In [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en), you met Margaret Boden's three kinds of creativity, and gave a tune a novelty score. This lesson asks what artists do with AI: as a brush, as a partner that plays along, and as the subject of a work. Making art with rules, chance and machines is decades older than the AI of today, and new media have become art forms of their own before, as photography and film did. Then you make a generative work in code, with a rule and chance, a walk from one small work to another, and music that follows the sky, and you say which choices the maker made and which chance made.

    **An everyday example.** A wind chime hangs in a garden. Its maker chose the tubes, their lengths and so their notes. The wind chooses when a tube sounds, and which one. No two afternoons sound the same, and yet every note is one the maker chose. Whose music is it: the maker's, or the wind's?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_sale = L.guess(
        "sale",
        question="In 2025, the auction house Christie's held a sale of 34 works of art made with AI, while an open letter with thousands of signatures asked to cancel it. How many of the 34 found a buyer? Answer before you read on.",
        options={
            "few": "About 5: after the protest, few collectors dared to bid",
            "half": "About 17, half",
            "right": "28, more than four in five",
            "all": "All 34",
        },
        reveal="**28 of 34.** By The Art Newspaper, 28 of the 34 lots of the sale *Augmented Intelligence* found buyers, together 728,784 US dollars with fees. The top lot, by Refik Anadol, made 277,200 US dollars, 38% of the total. An open letter with almost 6,500 signatures had asked Christie's to cancel the sale. Below, you read what artists make with AI, and why the next lesson asks whose art it is.",
    )
    guess_sale
    return (guess_sale,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three roles.** What follows is the state in December 2026. Artists use AI in three roles, often mixed in one work. As a brush, a model sketches, varies and fills in what the artist asks, and the artist chooses, throws away and finishes. As a partner, a model plays along in real time: around 2021, the composer Holly Herndon made Holly+, a model of the voice of Herndon that anyone can sing with. In the words of Herndon: "We worked with Voctro Labs to train a voice model that works in real time so people can sing using my voice." And as a subject, AI is what a work is about: the data a model learned from, what it sees, and how it fails.

        **Generative art.** Making art with a system is older than the AI of today. **Generative art** is art made with a system, such as rules, a program, a machine or a model, to which the maker hands over part of the control, often with chance in it. As Philip Galanter wrote in 2003: "Generative art refers to any art practice where the artist uses a system", set in motion "with some degree of autonomy". And: "The key element in generative art is then the system to which the artist cedes partial or total subsequent control." It names a way of working, not a look: "Generative art refers to a way to create art rather than an art style." In February 1965, Georg Nees showed computer graphics in Stuttgart, drawn by a plotter, a machine that moves a pen over paper, the Zuse Graphomat Z64. From the late 1960s on, the artist Harold Cohen built AARON, "software that drives plotting and painting machines", and worked on it until Cohen's death in 2016; in 2024, the Whitney Museum in New York showed AARON drawing live. In 1996, Brian Eno published *Generative Music 1*, music made with software, and in 2001 Eno compared such music to a garden: "Generative music is more like gardening; you plant a seed, and it grows different every time you plant."

        **New art forms.** New media have become art forms of their own before: the Museum of Modern Art in New York, MoMA, set up its Film Library in 1935 and its Department of Photography in 1940. With AI, works appear that respond to the world around them. In 2019, the composer Julianna Barwick made music for the lobby of the Sister City hotel in New York that follows the sky: a camera watches it, image recognition labels what it sees, such as clouds or sun, and the music changes with it. "Barwick composed five movements within an overall soundscape", with sounds for what passes, "for example, 60 different musical options a day for every time an airplane passes above." So the music does not repeat. For *Unsupervised* (2021 to 2023), shown at MoMA, Refik Anadol let a model make images from the art of the museum: "The artist trained a sophisticated machine learning model to interpret the publicly available data of MoMA's collection." The work also takes in "changes in light, movement, acoustics, and the weather" of the lobby, and MoMA added it to its collection. The market followed. In 2025, Christie's held *Augmented Intelligence*, an online sale of art made with computers and AI, from the 1960s to now: "In all, 28 of the Augmented Intelligence sale's 34 lots found buyers", together 728,784 US dollars with fees. By ArtDaily, "37% of registrants were completely new to Christie’s, and 48% of bidders were Millennials and Gen Z." An open letter with almost 6,500 signatures had asked to cancel the sale, as many of the models had learned from the work of artists "without permission or payment". Whose art such a work is, the next lesson asks.

        **What it means.** In every generative work, some choices are the maker's and some are not. The maker chooses the parts, the rule and where chance comes in; chance, the world outside or a model trained by others decides the rest. Three small sums show it. A grid of squares whose tilt grows row by row by a rule, with a seed that picks how much of it each square gets. A walk from one small work to another, which passes works that are neither, as a model's images glide from one to the next. And music that follows the events of the sky, playing the next of the sounds a composer wrote for each.

        **From research to code.** `tilt(rows, cols, step, seed)` gives the angle of each square of a grid of `rows` by `cols`: row `r` may turn up to `r` times `step` degrees, and the seed picks the share of each square. `walk(a, b, steps)` gives the frames of a walk from the work `a` to the work `b`, from all of `a` to all of `b`. `respond(events, options)` gives, for each event, the next of the sounds in `options` for that kind of event, starting over once all are used.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the course's generative work: 6 rows of 12 squares, where each row may turn 4 degrees more than the row above it, and the seed 1965 picks how much of that each square gets. Under it, a timeline: film and photography, which became departments of MoMA in 1935 and 1940, and moments of art made with programs and AI, from Georg Nees in 1965 to the sale at Christie's in 2025.

        **The data in code.** `C.ROWS` is `8`, `C.COLS` is `12`, `C.STEP` is `4` and `C.SEED` is `1965`: the grid of the course's work. `C.PLUS` and `C.RING` are two small works of 3 by 3 squares, each a list of nine values from 0 (blank) to 8 (darkest), such as `[0, 8, 0, 8, 8, 8, 0, 8, 0]` for the plus. `C.SKY` is a made-up day of ten events, such as `"sun"` and `"plane"`, and `C.SOUNDS` holds the sounds for each kind, such as `["sun 1", "sun 2"]` for the sun. `C.LOTS` is `34`, `C.SOLD` is `28`, `C.TOTAL` is `728784` and `C.TOP_LOT` is `277200`, in US dollars: the sale at Christie's. `C.tilt`, `C.walk` and `C.respond` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **generative art** | JEN-er-uh-tiv art | art made with a system, such as rules, a program, a machine or a model, to which the maker hands over part of the control, often with chance in it, such as the plotter drawings of Georg Nees, AARON of Harold Cohen, and works made with AI | `C.tilt(C.ROWS, C.COLS, C.STEP, C.SEED)` |
        """),
        L.watch_out("The numbers are of a moment: this lesson gives the state in December 2026, and the market for art made with AI is young, so its prices and sales can change fast."),
        L.watch_out("A seed makes chance repeatable: the same seed gives the same work, so a generative work can be made again, exactly."),
        L.watch_out("Generative art is older than the AI of today: rules, chance and plotters made art decades before models that learn from data."),
        L.watch_out("A price says what buyers paid, not what a work is worth as art, and a sale says nothing about where the data of a model came from."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To make a generative work, and to say whose choices are in it:

        1. Choose what stays fixed: the parts, such as a grid of squares, two small works or a set of sounds.
        2. Write the rule that turns the parts into a work, such as a tilt that grows row by row.
        3. Choose where chance comes in, and with which seed, so that the work can be made again.
        4. Let the work respond, if you like, to something outside it, such as the sky, the light or the visitors.
        5. Say for each part who chose it: the maker, chance, the world outside, or a model trained by others.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What does a small generative work look like, what lies halfway between the plus and the ring, and what does the sky play? The cell shows, for a work of 4 rows of 3 squares with a step of 10 degrees and the seed 1965, the largest tilt in each row; `.tolist()` writes an array as a list. Then the middle frame of a walk of five frames from the plus to the ring. Then the sounds for the made-up day of the sky. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(abs(C.tilt(4, 3, 10, C.SEED)).max(axis=1).round(1).tolist())
    print(C.walk(C.PLUS, C.RING, 5)[2].tolist())
    print(C.respond(C.SKY, C.SOUNDS))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `[0.0, 4.4, 14.5, 17.8]`: the top row is straight, and the largest tilt grows row by row, up to 17.8 of the 30 degrees the last row may turn; the seed decides how much of it each square gets. `[4.0, 8.0, 4.0, 8.0, 4.0, 8.0, 4.0, 8.0, 4.0]`: halfway, the plus and the ring mix into a checkered work that is neither of the two. `['sun 1', 'plane 1', 'clouds 1', 'plane 2', 'plane 3', 'sun 2', 'plane 1', 'clouds 2', 'sun 1', 'plane 2']`: the seventh event, the fourth plane of the day, plays plane 1 again, as the composer wrote three sounds for a plane. In Exercise 1, you write `tilt`; in Exercise 2, `walk`; and in Exercise 3, `respond`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_tilt():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A rule and chance

        `tilt(rows, cols, step, seed)` makes a generative work: a grid of `rows` by `cols` squares, with for each square the angle in degrees by which it turns. `import numpy as np` loads NumPy as `np`. `rng = np.random.default_rng(seed)` makes a random number generator with the `seed`, so the same seed always gives the same work. `chance = rng.uniform(-1, 1, (rows, cols))` picks, for every square, a number between -1 and 1 by chance. `angles = np.zeros((rows, cols))` starts with a grid of zeros, `for r in range(rows):` goes through the rows, with `r` the number of the row from 0, and `return angles` gives the grid back. The rule: row `r` may turn up to `r` times `step` degrees, so the top row stays straight and the disorder grows row by row. The chance numbers of the row, `chance[r]`, say how much of that each square gets, and in which direction. Replace the `...` with the angles of row `r`.

        The check calls `tilt(3, 2, 5, 1965)`, which should give `[[0, 0], [3.334, 2.1835], [4.1754, -0.474]]`. Then `tilt(2, 3, 5, 7)`, which should give `[[0, 0, 0], [-2.7479, -1.9983, 3.7355]]`. Then more cases, with one row, a step of 0 and a step of 2.5, such as `tilt(4, 4, 0, 9)`, among them.
        """),
        L.task("Make `tilt` turn each square by its share of the tilt of its row."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tilt():
    box_tilt = L.code_box("tilt", lines=11)
    box_tilt
    return (box_tilt,)


@app.cell(hide_code=True)
def check_tilt(box_tilt):
    result_tilt = L.check("tilt", box_tilt.value)
    result_tilt
    return (result_tilt,)


@app.cell(hide_code=True)
def hints_tilt():
    L.hints(
        "tilt",
        [
            "`angles[r]` is the row `r` of the grid, and `chance[r]` holds a number between -1 and 1 for each square of that row. The row may turn up to `r` times `step` degrees. What do you multiply the chance numbers of the row by?",
            "Check by hand: in `tilt(3, 2, 5, 1965)`, row 0 may turn 0 degrees, so it stays `[0, 0]`; row 2 may turn 2 times 5 is 10 degrees, and its chance numbers, about 0.42 and -0.05, give about 4.18 and -0.47. A hidden case is `tilt(4, 4, 0, 9)`: with a step of 0, no row may turn, so it should give a grid of zeros.",
            "`        angles[r] = chance[r] * r * ___`",
        ],
        why="`chance[r] * r * step` gives each square of row `r` its share of the `r` times `step` degrees that the row may turn, so the top row stays straight and the disorder grows row by row.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_walk():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A walk between two works

        `walk(a, b, steps)` gives the frames of a walk from the work `a` to the work `b`, each a list of values such as `C.PLUS`. With `import numpy as np` at the top, `a = np.array(a, dtype=float)` makes an array of decimal numbers of `a`, and `b = np.array(b, dtype=float)` does the same for `b`, so that both can be multiplied. `frames = []` starts an empty list, `for i in range(steps):` makes one frame for each step, and `t = i / (steps - 1)` runs from 0 in the first frame to 1 in the last. `frames.append(...)` adds a frame, and `return np.array(frames)` gives all frames back as one array. At `t`, a frame holds the share `1 - t` of `a` and the share `t` of `b`: all of `a` at the start, half of each in the middle, all of `b` at the end. Replace the `...` with that frame.

        The check calls `walk([0, 8], [8, 0], 5)`, which should give `[[0, 8], [2, 6], [4, 4], [6, 2], [8, 0]]`. Then `walk([0, 0, 9], [9, 3, 0], 4)`, which should give `[[0, 0, 9], [3, 1, 6], [6, 2, 3], [9, 3, 0]]`. Then more cases, with values that are not whole and two works that are the same, such as `walk([0], [1], 5)`, among them.
        """),
        L.task("Make `walk` mix the two works in the right shares."),
    ])
    return


@app.cell(hide_code=True)
def exercise_walk():
    box_walk = L.code_box("walk", lines=12)
    box_walk
    return (box_walk,)


@app.cell(hide_code=True)
def check_walk(box_walk):
    result_walk = L.check("walk", box_walk.value)
    result_walk
    return (result_walk,)


@app.cell(hide_code=True)
def hints_walk():
    L.hints(
        "walk",
        [
            "`frames.append` adds one frame. `a` and `b` are arrays, so a number times an array multiplies every value, and two arrays add value by value. At `t`, how much of `a` is left, and how much of `b` has come?",
            "Check by hand: in `walk([0, 8], [8, 0], 5)`, the middle frame has `t` 0.5, so half of `[0, 8]` plus half of `[8, 0]`, which is `[4, 4]`. A hidden case is `walk([0], [1], 5)`: its frames are 0, 0.25, 0.5, 0.75 and 1, so it should give `[[0], [0.25], [0.5], [0.75], [1]]`.",
            "`        frames.append((1 - t) * a + t * ___)`",
        ],
        why="`(1 - t) * a + t * b` keeps the share `1 - t` of the first work and adds the share `t` of the second, so the walk starts at `a`, ends at `b`, and mixes the two in between.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Music that follows the sky

        `respond(events, options)` plays music that follows the sky, like the music of Julianna Barwick. `events` is a list of what a camera saw, such as `C.SKY`, and `options` is a dict with the sounds a composer wrote for each kind of event, such as `C.SOUNDS`, where `C.SOUNDS["plane"]` is `["plane 1", "plane 2", "plane 3"]`. `used = {}` counts how often each event came before, and `score = []` collects the sounds. `for event in events:` goes through the events; `n = used.get(event, 0)` is how often this `event` came before, 0 the first time, and `choices = options[event]` holds its sounds. `score.append(...)` adds a sound, `used[event] = n + 1` counts the event, and `return score` gives the sounds back. Each event plays the next of its own sounds, and starts over once all are used. `%` gives the rest of a division: `4 % 3` is `1`. Replace the `...` with the sound.

        The check calls `respond(["sun", "plane", "plane", "clouds"], C.SOUNDS)`, which should give `["sun 1", "plane 1", "plane 2", "clouds 1"]`. Then `respond(["plane", "sun", "plane", "sun"], C.SOUNDS)`, which should give `["plane 1", "sun 1", "plane 2", "sun 2"]`. Then more cases, with no events, an event with one sound and four planes in a row, such as `respond(["plane", "plane", "plane", "plane"], C.SOUNDS)`, among them.
        """),
        L.task("Make `respond` play the next sound of each event, and start over once all are used."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=10)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`score.append` adds one sound. `choices` is the list of sounds of this event, `n` how often the event came before, and `len` gives the length of a list. Which place in `choices` does the event play now, and how does `%` bring it back to 0 once all sounds are used?",
            "Check by hand: a plane has three sounds, so the first plane plays `\"plane 1\"`, the second `\"plane 2\"`, the third `\"plane 3\"`, and the fourth starts over. A hidden case is `respond([\"plane\", \"plane\", \"plane\", \"plane\"], C.SOUNDS)`: it should give `[\"plane 1\", \"plane 2\", \"plane 3\", \"plane 1\"]`.",
            "`        score.append(choices[___ % len(choices)])`",
        ],
        why="`choices[n % len(choices)]` takes the sound at the place the event has reached, and `%` brings that place back to 0 once all sounds of the event are used, so the music starts over instead of stopping.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. Whose choices?

    An artist shows a work like your `tilt` in a gallery: a grid of 8 by 12 squares, where each row may turn 4 degrees more, and a new seed every day. Two visitors come on two different days.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="What did the artist choose, of what the two visitors see?",
        options={
            "all": "Every angle of every square",
            "right": "The grid, the rule and the step; the seed picks each square's share",
            "none": "Nothing: chance made it",
            "seed": "Only the seed, since the program, the grid and the rule come with NumPy and work the same for anyone who runs them",
        },
        correct="right",
        why={
            "right": "Right: the two visitors see two different works, with the same grid, the same rule and the same step, and with other shares for the squares. Which of the two works is the real one, or are both?",
            "all": "The artist wrote the rule, but each day a new seed picks how much of its tilt each square gets. Did the artist choose each angle, or the way the angles are made?",
            "none": "Chance picks only each square's share of the tilt; the grid, the rule that the tilt grows row by row, and the step were the artist's choice. Would the work look the same with another rule?",
            "seed": "NumPy gives the chance numbers, but the grid of 8 by 12, the rule that the tilt grows row by row and the step of 4 degrees come from the artist. Which of them would you change to make another work?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who bears the cost? Local impact, reporting and AI for sustainability](/course/open/soc-who-bears-the-cost?lang=en), you weighed what AI costs, and who pays. In [Can a machine be creative? Kinds of creativity and how to judge them](/course/open/hai-machine-creativity?lang=en), you asked whether a machine can be creative. Here, you saw what artists make with it, and that art made with rules, chance and machines goes back to the 1960s. Your `tilt` made a generative work in which the rule and the step are the maker's and the seed picks the rest: in the grid of 8 by 12, the largest tilt is 24.3 of the 28 degrees the last row may turn. Your `walk` passed works that are neither the plus nor the ring, such as a checkered middle frame. And your `respond` made music that follows the sky, in which the composer wrote the sounds and the sky picks their order, as in the music of Julianna Barwick. The market noticed: at Christie's, 28 of 34 lots sold in 2025. Next on the route of this domain comes *Whose art is it? Authorship, consent and makers' livelihoods*: who is the author of a work made with AI, and what artists ask of the models that learn from their work.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_respond, result_tilt, result_walk):
    L.wrap_up(result_tilt, result_walk, result_respond, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
