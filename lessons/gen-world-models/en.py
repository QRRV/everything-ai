# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-world-models. Route: course/route/lessen/generatief.yaml. Checks, the room, the recorded play, the play block and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-world-models", "en")
    C = L.checks   # the room, the recorded play, the course's functions, the play block and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Learning from rewards](/course/open/rl-what-is-rl?lang=en) and [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_agent():
    quick_agent = L.choice(
        "quick-agent",
        question="In reinforcement learning an agent takes an action in an environment. What does the environment give back?",
        options={
            "right": "A new situation and a reward",
            "action": "The next action the agent should take",
            "return": "The return: the sum of all the rewards still to come",
            "rules": "A list of every action that is allowed now, each with a score for how good it is",
        },
        correct="right",
        why={
            "right": "The environment answers every action with a new situation and a reward. A world model learns the first half of that answer: what the world looks like after an action.",
            "action": "The agent chooses its actions itself. What does the environment answer an action with? See [Learning from rewards](/course/open/rl-what-is-rl?lang=en).",
            "return": "The return is what the agent adds up from the rewards it gets, step by step. What does a single step bring? See [Learning from rewards](/course/open/rl-what-is-rl?lang=en).",
            "rules": "Scoring every action is what the agent has to learn for itself. What does the environment give back after one action? See [Learning from rewards](/course/open/rl-what-is-rl?lang=en).",
        },
    )
    quick_agent
    return (quick_agent,)


@app.cell(hide_code=True)
def quick_check_denoise():
    quick_denoise = L.choice(
        "quick-denoise",
        question="How does the course's diffusion model make a new spiral of points?",
        options={
            "right": "It starts from noise and takes noise out, step by step",
            "one": "It takes all the noise out in one step",
            "copies": "It picks points of the spiral it trained on",
            "formula": "It draws points from a formula for the spiral, and adds a little noise to each",
        },
        correct="right",
        why={
            "right": "From pure noise it goes from level 49 down to 0, and at every level it undoes a little noise with the network's guess. Further on in this lesson, GameNGen makes every frame of a game the same way, from noise.",
            "one": "In 1 step from pure noise, only 10% of the points landed on the spiral. How many steps did the course's sampler take? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
            "copies": "The network learned to guess noise, not to keep points. Where did each new point start? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
            "formula": "The model never saw a formula, only noisy points. What did it start from? See [From noise to a picture, step by step](/course/open/gen-denoising?lang=en).",
        },
    )
    quick_denoise
    return (quick_denoise,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In August 2025 Google DeepMind showed Genie 3: describe a world in a few words, and you can walk through it, as in a game. No game draws that world. Genie 3 makes every next frame itself, from the frames so far and the way you move, at 24 frames per second and a resolution of 720p, and the world stays consistent for a few minutes. A model that predicts what a world looks like after an action is called a **world model**. Genie 3 is a research preview for a small group of researchers and creators, not a model you can download.

    In this lesson you build a world model of a tiny game, small enough to learn by counting. You learn from recorded play what comes next, you play inside your model, and you see where its memory falls short. That is the place where Genie 3 differs most.

    **An everyday example.** At night, in your own home, you can walk from the door to the table in the dark: you know what you would see after every step, because you carry a model of your home in your head. In a hotel room, on the first night, you have no such model yet. You build one by walking around while the lights are on.
    """)
    return


@app.cell(hide_code=True)
def predict_frames():
    guess_frames = L.guess(
        "frames",
        question="The game of this lesson is a room with 38 places where the player can stand. The player sees only the 3 by 3 tiles around itself. How many different views, do you think, does the player see in all 38 places?",
        options={
            "right": "23: fewer than the 38 places",
            "kinds": "3: floor, wall and crate",
            "places": "38: one for every place",
            "more": "76: two for every place, one for each way the player came in",
        },
        reveal="**23:** fewer than the 38 places. In the open middle of the room, 10 places look exactly the same: floor all around. A few other views show up at more than one place too. The view is all the player sees, so from the view alone nobody can tell those places apart. That will matter for your world model.",
    )
    guess_frames
    return (guess_frames,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## The idea

    **A world model predicts the next frame.** From what the world looked like and the action taken, it predicts what the world looks like next. Genie 3 does that for pictures of 720p. Here you do it for a game whose pictures are 3 by 3 tiles.

    **The game.** A room of 5 by 8 places, with a wall around it and two crates in it. The player stands on one place and sees only the 3 by 3 tiles around itself: one **frame**. In code, a frame is a tuple of three rows of three numbers: 0 for floor, 1 for wall, 2 for a crate. The middle is the player's own place, always floor. The actions are `"up"`, `"down"`, `"left"` and `"right"`, and a step into a wall or a crate keeps the player where it is.
    """)
    return


@app.cell(hide_code=True)
def room_picture():
    mo.Html(C.room_html("en"))
    return


@app.cell(hide_code=True)
def text_idea_count():
    mo.vstack([
        mo.md(r"""
        **Learn by counting.** The course recorded 3,000 steps of a player that picks one of the four actions at random. In the list `play`, every step is a tuple of three parts: the frame, the action and the frame after it. A world model can learn from such **recorded play** by counting, as your bigram table counted which character comes after which: for every pair of a frame and an action, how often each frame came after it. A tuple can be a key of a dict, because a tuple never changes (a list can change, and cannot be a key), so the pair `(frame, action)` is the key, and under it is a dict of counts.
        """),
        mo.Html(C.idea_html("en")),
        mo.md(r"""
        **Predict, then dream.** To predict, take the frame that came most often after the pair: greedy, as greedy decoding takes the most likely character. To play inside the model, start with one real frame and predict the next frame for each action, each time from the frame the model made itself. This is a **dream**: autoregressive generation, as in *Sampling: let the model write*, with frames and actions in place of characters. The dream needs no game, only the model. Where the model guesses wrong, the mistake carries on into every frame after it.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **world model** | a model that predicts what a world looks like after an action, from what it looked like before | Genie 3; your `learn` and `predict` |
        | **frame** | one picture of the world at one moment; here the 3 by 3 tiles around the player | `((0, 0, 1), (0, 0, 1), (2, 0, 1))` |
        | **recorded play** | the frames and actions of someone playing, step by step, to learn from | `play`, 3,000 steps |
        | **dream** | playing inside a world model: every next frame comes from the model, made from the frame it made before | your `dream` |
        | `(frame, action)` | a tuple of a frame and an action, used as a key of a dict | `model[(frame, "left")]` |
        | `np.array(a) != np.array(b)` | compares two arrays place by place: `True` where they differ | `.sum()` counts the `True`s |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To build a world model by counting, and play inside it:

    1. Count: for every step of the recorded play, add 1 to the count of the frame after it, under the key `(frame, action)`.
    2. Predict: for a frame and an action, take the frame with the highest count. For a pair the play never showed, guess that nothing changes.
    3. Dream: start with a real frame, and predict every next frame from the frame before it, one for each action.
    4. Compare: count for every frame the tiles where the dream differs from the real game.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 2 of the recipe, on the weather of six days. The key is a day's weather, and under it the dict counts what the next day brought. Run the cell.
    """)
    return


@app.cell
def example_weather():
    days = ["sun", "sun", "rain", "sun", "sun", "rain"]
    counts = {}
    for i in range(len(days) - 1):
        today = days[i]
        tomorrow = days[i + 1]
        if today not in counts:
            counts[today] = {}    # a new key gets an empty dict
        if tomorrow not in counts[today]:
            counts[today][tomorrow] = 0
        counts[today][tomorrow] += 1
    print(counts)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Six days give five pairs of a day and the next. After rain came sun once, so the dict under `"rain"` holds `{'sun': 1}`. After sun came sun twice and rain twice: a tie. A prediction that takes the most frequent next day needs a rule for a tie; in this lesson the first one seen stays, so after sun the guess is sun. Your `learn` counts the same way, with the pair of a frame and an action as the key.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_learn():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count what comes next

        `learn(play)` goes through the recorded play and counts, for every pair of a frame and an action, how often each frame came after it. The loop `for frame, action, after in play:` unpacks every step into its three parts, `key` is the pair `(frame, action)`, and a new key gets an empty dict in `model`. Replace the `...` with the count: if `after` is not in `model[key]` yet, give it the count 0; then add 1 to its count with `+=`.

        The check calls `learn(small_play)`, where `small_play` holds 8 steps from the frame in the picture of the room: three to the left, three back, one to the left and one back. A dict with 6 keys should come back, with the count 2 under the start frame and `"left"`. Then three more: all 3,000 steps of `play`, a walk that bumps into the wall, and the empty list `[]`, which gives an empty dict.
        """),
        L.task("Add 1 to the count of the frame that came after the pair, starting from 0 for a frame not seen before."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learn():
    box_learn = L.code_box("learn", lines=9)
    box_learn
    return (box_learn,)


@app.cell(hide_code=True)
def check_learn(box_learn):
    result_learn = L.check("learn", box_learn.value)
    result_learn
    return (result_learn,)


@app.cell(hide_code=True)
def hints_learn():
    L.hints(
        "learn",
        [
            "Step 1 of the recipe, as the weather counts in the worked example: there the key was `today` and the next day `tomorrow`; here they are `key` and `after`.",
            "A count starts at 0 the first time a frame comes after a key, so the `if` line asks whether `after` is in `model[key]` yet. After it, `+= 1` adds the step to the count.",
            "`        if ___ not in model[key]:`, `            model[key][after] = ___` and `        model[key][after] += 1`",
        ],
        why="`if after not in model[key]:` gives a frame not seen before the count 0, and `model[key][after] += 1` counts the step: 2 under the start frame and `\"left\"` in `small_play`, and 92 keys in all 3,000 steps of `play`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Predict the most frequent frame

        `predict(model, frame, action)` gives the frame that came most often after `frame` and `action`. When the play never showed the pair, `key not in model`, and the model guesses that nothing changes: replace the first `...` with what it gives back then. Otherwise `counts` is the dict of counts under the key; the loop goes through its frames, and `best` and `most` keep the frame with the highest count so far, starting from `None` and 0. Replace the second `...` with the body of the loop: when `counts[after]` is higher than `most`, `best` becomes `after` and `most` its count. With `>`, the frame seen first stays when two counts tie.

        The check gives `model`, the course's model of all 3,000 steps, and calls `predict(model, empty, "right")`, where `empty` is floor all around, `((0, 0, 0), (0, 0, 0), (0, 0, 0))`: `empty` itself should come back. Then six more: `empty` with `"up"`, the top left `corner` with `"up"`, the `start` frame of the room picture with `"right"`, a frame of `crates` the play never showed, a model `tied` in which two frames came 3 times each, and the model `small` of `small_play`.
        """),
        L.task("Give back the frame itself for a pair the play never showed, and otherwise the frame with the highest count."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=11)
    box_predict
    return (box_predict,)


@app.cell(hide_code=True)
def check_predict(box_predict):
    result_predict = L.check("predict", box_predict.value)
    result_predict
    return (result_predict,)


@app.cell(hide_code=True)
def hints_predict():
    L.hints(
        "predict",
        [
            "Step 2 of the recipe. When nothing changes, the next frame is the frame the function got: which name holds it?",
            "In the loop, `if counts[after] > most:` asks whether this frame came more often than the best one so far. If so, two names change: `best` and `most`.",
            "`        return ___`, then in the loop `        if counts[after] > ___:`, `            best = after` and `            most = counts[___]`",
        ],
        why="`return frame` keeps the world as it is for a pair the play never showed, and the loop keeps the frame with the highest count in `best`: floor all around after floor all around and `\"right\"`, 141 times of 195. With `>` a tie keeps the frame seen first.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_dream():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Play inside the model

        `dream(model, frame, actions)` plays inside the model: it starts with the real frame `frame`, and for every action in `actions` it predicts the next frame from the frame before it. Replace the `...` with two lines: `frame` becomes what `predict(model, frame, action)` gives, and `frames.append(frame)` adds it to the list. The list `frames` then holds the start frame and one frame for each action. Here `predict` is the course's version of your exercise 2.

        The check calls `dream(model, start, ["left", "left", "left", "right", "right", "right"])`: 7 frames should come back, three steps to the left of the start frame and three back. Then four more: no actions at all, a walk from the `corner`, the model `small` of `small_play`, and a walk around a square.
        """),
        L.task("Predict every next frame from the frame before it, and append it to the list."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dream():
    box_dream = L.code_box("dream", lines=6)
    box_dream
    return (box_dream,)


@app.cell(hide_code=True)
def check_dream(box_dream):
    result_dream = L.check("dream", box_dream.value)
    result_dream
    return (result_dream,)


@app.cell(hide_code=True)
def hints_dream():
    L.hints(
        "dream",
        [
            "Step 3 of the recipe. The dream never looks at the real game: every new frame comes from `predict`, with the frame the model made a step before.",
            "Give `frame` a new value in the loop, so the next step starts from the frame just predicted. Then append that frame to `frames`.",
            "`        frame = predict(model, ___, action)` and `        frames.append(___)`",
        ],
        why="`frame = predict(model, frame, action)` makes each frame from the one before, and `frames.append(frame)` keeps it: 7 frames for the walk, the start frame and one for each of the six actions.",
    )
    return


@app.cell(hide_code=True)
def text_lost():
    mo.md(r"""
    ### Exercise 4. Where the dream gets lost
    """)
    return


@app.cell(hide_code=True)
def choice_lost_cell():
    choice_lost = L.choice(
        "lost",
        question="On the way back of the walk, the dream shows floor all around three times, and the crate and the wall never come back. Why not?",
        options={
            "right": "Floor all around is the frame of 10 places, and the model cannot tell which one the player is on",
            "random": "The model guesses at random, and this time it guessed floor",
            "short": "The play was too short: in 3,000 steps the player never came near the crate",
            "fix": "Your dream has a mistake: each frame should be predicted from the real game, not from the frame the model made",
        },
        correct="right",
        why={
            "right": "After three steps to the left the dream is on floor all around, like the game. That frame shows at 10 places, and from most of them a step to the right gives floor all around again: 141 times of 195. The frame does not say that the player came from the crate, so the model guesses the most frequent place, and stays lost.",
            "random": "Your `predict` takes the frame with the highest count, without chance. Would it give the same guess for the same frame and action every time?",
            "short": "The play stood on every place at least 52 times, the places beside the crate too. Would more of the same play change what floor all around and a step to the right lead to most often?",
            "fix": "A dream plays without the game: it has only the model and the actions. Which frame does the model have in hand at the fourth step of the walk?",
        },
    )
    choice_lost
    return (choice_lost,)


@app.cell(hide_code=True)
def places_picture():
    mo.Html(C.places_html("en"))
    return


@app.cell(hide_code=True)
def text_exercise_mistakes():
    mo.vstack([
        mo.md(r"""
        ### Exercise 5. Count the mistakes of the dream

        `mistakes(dreamed, real)` counts, for every frame, how many of its 9 tiles differ between the dream and the real game. The loop `for i in range(len(real)):` goes through the places of the two lists, and `counts.append(int(wrong))` adds each count to `counts`, with `int` to make it a plain whole number. `np.array` makes an array of a frame, of shape (3, 3), and `!=` compares two arrays place by place: `True` where they differ. `.sum()` counts the `True`s. Replace the `...`: `wrong` is the number of tiles of frame `i` that differ.

        The check calls `mistakes(dreamed, real)`, with the course's dream of the walk and the frames of the real game: `[0, 0, 0, 0, 1, 1, 4]` should come back. Then three more: a walk around a square, the real frames against themselves, and a single frame.
        """),
        L.task("Count the tiles of frame i that differ between the dream and the game."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mistakes():
    box_mistakes = L.code_box("mistakes", lines=6)
    box_mistakes
    return (box_mistakes,)


@app.cell(hide_code=True)
def check_mistakes(box_mistakes):
    result_mistakes = L.check("mistakes", box_mistakes.value)
    result_mistakes
    return (result_mistakes,)


@app.cell(hide_code=True)
def hints_mistakes():
    L.hints(
        "mistakes",
        [
            "Step 4 of the recipe. A tuple compares only as a whole: `dreamed[i] != real[i]` gives a single `True` or `False`. Arrays compare tile by tile.",
            "`np.array(dreamed[i]) != np.array(real[i])` is an array of 9 `True`s and `False`s, and `.sum()` counts every `True` as 1.",
            "`        wrong = (np.array(dreamed[i]) != np.array(___)).sum()`",
        ],
        why="`(np.array(dreamed[i]) != np.array(real[i])).sum()` counts the tiles where frame `i` differs: 0, 0, 0, 0, 1, 1 and 4 for the walk. On the way back the crate is missing, and at the end the wall too.",
    )
    return


@app.cell(hide_code=True)
def text_play():
    mo.md(r"""
    ### Play inside your model

    Here you play the game twice at once. Every button takes a step in the real game, shown in the room, and gives the same action to the dream, which knows only the start frame and your actions. Walk to the left along the wall and back, or out onto the open floor and back, and see where the dream loses its way. Once your `learn` and your `dream` pass their checks, the dream is yours.
    """)
    return


@app.cell(hide_code=True)
def play_moves():
    get_moves, set_moves = mo.state([])
    return get_moves, set_moves


@app.cell(hide_code=True)
def play_buttons(set_moves):
    play_left = mo.ui.button(label="← left", on_click=lambda _: set_moves(lambda v: C.moved(v, "left")))
    play_up = mo.ui.button(label="↑ up", on_click=lambda _: set_moves(lambda v: C.moved(v, "up")))
    play_down = mo.ui.button(label="↓ down", on_click=lambda _: set_moves(lambda v: C.moved(v, "down")))
    play_right = mo.ui.button(label="→ right", on_click=lambda _: set_moves(lambda v: C.moved(v, "right")))
    play_again = mo.ui.button(label="Start over", on_click=lambda _: set_moves([]))
    mo.hstack([play_left, play_up, play_down, play_right, play_again], justify="start", wrap=True)
    return play_again, play_down, play_left, play_right, play_up


@app.cell(hide_code=True)
def play_picture(box_dream, box_learn, get_moves):
    mo.Html(C.play_html(get_moves(), L.lang, C.learner_fn("learn", box_learn.value), C.learner_fn("dream", box_dream.value)))
    return


@app.cell(hide_code=True)
def text_big_models():
    mo.md(r"""
    ### What the large world models do

    Your model gets lost because it remembers one frame. GameNGen, shown in 2024 by Valevski and others, plays the classic game DOOM inside a diffusion model: the model makes every next frame from noise, as your diffusion model made the points of a spiral, with the past frames and the player's actions as extra input. It runs at 20 frames per second on a single TPU, and it learned from the recorded play of an RL agent. In short clips, people could tell the model's frames from the real game only slightly better than chance.

    Genie 3 makes each frame autoregressively too, from the frames it made before, and it has a visual memory that reaches back about a minute. Walk away from a wall and come back within that minute, and the wall is still the one you saw. Its limits, by Google DeepMind's own account: a limited set of actions, and a few minutes of play.

    A world model is good for more than playing a game yourself. In 2018 David Ha and Jürgen Schmidhuber trained an agent inside the dream of its world model, and then let it act in the real environment: "We can even train our agent entirely inside of its own hallucinated dream generated by its world model."

    ### Exercise 6. What memory would change
    """)
    return


@app.cell(hide_code=True)
def choice_memory_cell():
    choice_memory = L.choice(
        "memory",
        question="Genie 3 remembers what it showed up to about a minute back. What would such a memory change in your dream of the walk?",
        options={
            "right": "On the way back, the crate and the wall would come back",
            "nothing": "Nothing: floor all around stays floor all around",
            "faster": "The dream would get faster, since it makes no frame twice",
            "everywhere": "The dream would be right everywhere, even in places the recorded play never showed",
        },
        correct="right",
        why={
            "right": "With the frames of the way out still in mind, the model knows that the player came from the crate by three steps to the left, so three steps to the right lead back to it. Your table of counts remembers one frame. A table that remembers more frames needs counts for every combination of them, and needs far more play; that is where networks such as the one of GameNGen come in.",
            "nothing": "The first frames of the walk show the crate and the wall. Could a model that still sees them know which floor all around the player is on?",
            "faster": "Remembering means more frames to look at for every step, not fewer. What does the fourth frame of the way back need from the frames before it?",
            "everywhere": "Memory brings back what the model showed before. Can it bring back a place the model never showed and never learned?",
        },
    )
    choice_memory
    return (choice_memory,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The game is an environment as in [Learning from rewards](/course/open/rl-what-is-rl?lang=en): actions go in, and the world model learns the new situation that comes out, from recorded play. Your model counts as the bigram table of [The bigram table as a matrix of probabilities](/course/open/lm-bigram-matrix?lang=en) counted characters, and its dream is the autoregressive generation of [Sampling: let the model write](/course/open/lm-sampling?lang=en), with frames and actions in place of characters. GameNGen makes each frame from noise, as the diffusion model of [From noise to a picture, step by step](/course/open/gen-denoising?lang=en) made its points. A memory of one frame gets lost on open floor; Genie 3 remembers about a minute. The next lesson, *From a picture to a 3D object*, goes from worlds you walk through to objects you turn around.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_lost, choice_memory, result_dream, result_learn, result_mistakes, result_predict):
    L.wrap_up(result_learn, result_predict, result_dream, choice_lost, result_mistakes, choice_memory)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
