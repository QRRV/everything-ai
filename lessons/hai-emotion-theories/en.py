# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-emotion-theories. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-emotion-theories", "en")
    C = L.checks   # place and nearest, the made-up emotion words and mood diary, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en) and [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flattery():
    quick_flattery = L.choice(
        "quick-flattery",
        question="Fogg and Nass (1997) told one group of students that a computer's praise had nothing to do with their work. How did that group rate the computer's own performance, compared with a group that believed the praise?",
        options={
            "low": "Lower",
            "right": "Just as high",
            "high": "Higher",
            "none": "Much lower, since they knew that the praise meant nothing",
        },
        correct="right",
        why={
            "right": "Right: 4.4 in both groups, against 2.5 for a group without praise. People respond to the words of a machine as to those of a person, without meaning to. What do people then read in a face or a voice?",
            "low": "The flattered group rated the computer as high as the group that believed the praise. How high did each group rate it? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
            "high": "The two groups rated the computer the same, not higher. How high did each group rate it? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
            "none": "Knowing that the praise meant nothing did not lower the rating at all. How high did each group rate it? See [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en).",
        },
    )
    quick_flattery
    return (quick_flattery,)


@app.cell(hide_code=True)
def quick_check_distance():
    quick_distance = L.choice(
        "quick-distance",
        question="How do you compute the distance between two points, such as [1, 2] and [4, 6]?",
        options={
            "right": "The square root of the sum of the squared differences",
            "sum": "The sum of the differences",
            "squares": "The sum of the squared differences",
            "cosine": "The cosine similarity of the two points, since it shows whether they point the same way",
        },
        correct="right",
        why={
            "right": "Right: the differences are 3 and 4, and the square root of 9 + 16 = 25 is 5.0. What could a distance between two emotions mean?",
            "sum": "Differences of opposite signs cancel each other out, and the sum has no square root: 7 here, while the points lie 5.0 apart. What does the distance do with each difference? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "squares": "That is the distance squared: 25 for these points. What turns 25 into the distance? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "cosine": "Cosine similarity says whether two vectors point the same way, not how far apart two points lie. What does the distance do with each difference? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
        },
    )
    quick_distance
    return (quick_distance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Many apps and systems try to tell from a face, a voice or a text how someone feels. In [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en), you saw people read a mind into machines; here, machines try to read a mind from people. Whether that can work depends on what an emotion is, and on that, psychologists still disagree. This lesson goes through three answers, and you put emotion words on a plane and measure distances on it, as in [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).

    **An everyday example.** A friend frowns during a video call. Is your friend angry, worried, or squinting at a bright screen? You can ask, or look at what is going on around your friend. A photo of the frown alone does not tell you.
    """)
    return


@app.cell(hide_code=True)
def predict_scowl():
    guess_scowl = L.guess(
        "scowl",
        question="Barrett and four colleagues (2019) went through many studies of what faces do while people feel an emotion. When people are angry, how often do they scowl? Answer before you read on.",
        options={
            "half": "About half of the time",
            "right": "About one time in four",
            "most": "About three times in four",
            "always": "Nearly always, since a scowl is the face of anger everywhere",
        },
        reveal="**About one time in four.** Barrett said in the press release of the review: \"People scowl when angry, on average, approximately 25 percent of the time, but they move their faces in other meaningful ways when angry\". Over six emotions, the face expected for each one appeared in 22% of the emotional events, about one time in five. And the review adds that \"a given configuration of facial movements, such as a scowl, often communicates something other than an emotional state.\"",
    )
    guess_scowl
    return (guess_scowl,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Basic emotions.** Paul Ekman argued that a few emotions stand apart. **Basic emotions** are a small set of emotions, such as anger, fear, sadness, disgust, surprise and happiness, each thought to have evolved for a basic task of life and to show in its own facial expression in every culture. In 1992, Ekman described "the emotions of anger, fear, sadness, enjoyment, disgust, and surprise", and wrote: "There is robust, consistent evidence of a distinctive, universal facial expression for anger, fear, enjoyment, sadness, and disgust." For surprise and contempt, the evidence was "not as firm". Ekman and Friesen (1971) had tested the idea in New Guinea, in a culture "whose members could not have learned the meaning of expressions from exposure to media depictions of emotion." In 1972, Ekman wrote: "The same muscular movements are related to the same emotions for all mankind."
        """),
        mo.md(r"""
        **Dimensions.** A second view does not sort emotions into a few kinds, but gives every emotion a place on a map. Russell (1980) asked students to arrange 28 emotion words, and found that "all 28 terms fell meaningfully along the circle". The circle has two axes: "The horizontal (east-west) dimension in this spatial metaphor is the pleasure-displeasure dimension, and the vertical (north-south) dimension is arousal-sleep." Today, the two are called **valence and arousal**: two dimensions on which every emotion gets a place: valence, how pleasant or unpleasant it feels, and arousal, how calm or activated it feels. Warriner, Kuperman and Brysbaert (2013) had 1,827 people rate 13,915 English words for both, each on a scale from 1 to 9.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Construction.** Lisa Feldman Barrett gives a third answer: the theory of constructed emotion (2017). **Constructed emotion** is the view that the brain makes each emotion in the moment, from sensations of the body, the situation and learned concepts of emotion, so that no fixed pattern in the face, body or brain belongs to one emotion. Barrett writes that "emotion is constructed in the moment, by core systems that interact across the whole brain, aided by a lifetime of learning." In an interview, Barrett said: "Scowls in anger, pouts in sadness, widened eyes in fear, and so on, are stereotypes that were stipulated by scientists, not discovered by them." Gendron and others (2014) asked 54 Himba in Namibia and 67 people in the United States to sort 36 photographs of posed faces into piles: "Without cues to emotion concepts, Himba participants did not show the presumed "universal" pattern, whereas U.S. participants produced a pattern with presumed universal features."
        """),
        mo.md(r"""
        **What it means for AI.** A system that names an emotion from a photo of a face assumes the first view: one face, one emotion. The review of Barrett and others (2019) concludes that the faces that this view expects "are not made reliably or specifically enough to use them to infer a person's emotional state." In the press release, the authors put it plainly: "It is not possible to confidently infer happiness from a smile, anger from a scowl or sadness from a frown". The plane of valence and arousal is a useful tool, but it has a limit too: angry and afraid lie close together, both unpleasant and both activated. In Exercise 1, `place(rating)` puts a rating of valence and arousal on the plane, and in Exercise 2, `nearest(point, spots)` finds the emotion word nearest to a new point.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **basic emotions** | BAY-sik ih-MOH-shunz | a small set of emotions, such as anger, fear, sadness, disgust, surprise and happiness, each thought to have evolved for a basic task of life and to show in its own facial expression in every culture | — |
        | **valence and arousal** | VAY-lunss and uh-ROW-zul | two dimensions on which every emotion gets a place: valence, how pleasant or unpleasant it feels, and arousal, how calm or activated it feels | `place(rating)` |
        | **constructed emotion** | kun-STRUK-tid ih-MOH-shun | the view that the brain makes each emotion in the moment, from sensations of the body, the situation and learned concepts of emotion, so that no fixed pattern in the face, body or brain belongs to one emotion | — |
        """),
        L.watch_out("The ratings of the seven emotion words, the mood diary with its five entries, the three words of the worked example and the app of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 28 words of Russell, and the 54 Himba and 67 people in the United States of Gendron and others."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To put emotions on a plane and name a new point:

    1. Let people rate each word, or how they feel, on two scales from 1 to 9: how unpleasant or pleasant, and how calm or activated.
    2. Move each rating to the plane from -1 to 1, so that 5, the middle, lands on 0, and 1 and 9 land on the edges.
    3. For a new point, compute the distance to each word, and take the word with the smallest distance.
    4. Remember what the plane leaves out: the situation. Two numbers do not tell anger from fear.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Three made-up emotion words, each with a valence and an arousal from 1 to 9. The `for` loop goes through the list, and takes each row apart into `word`, `valence` and `arousal`. `valence - 5` says how far the rating lies above or below the middle of the scale. Run the cell.
    """)
    return


@app.cell
def example_middle():
    ratings = [["excited", 8, 8], ["calm", 7, 2], ["sad", 2, 3]]
    for word, valence, arousal in ratings:
        print(word, valence - 5, arousal - 5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Excited lies 3 above the middle on both scales: pleasant and activated. Calm lies 2 above the middle for valence and 3 below it for arousal, and sad lies below the middle on both. The numbers now run from -4 to 4, with 0 in the middle. In Exercise 1, you turn them into points on the plane from -1 to 1, and in Exercise 2, you find the nearest word for a new point.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. On the plane

        `place(rating)` gives the point on the plane for a rating. `rating` is a list of two numbers from 1 to 9: the valence first, then the arousal. The function takes them apart into `valence` and `arousal`. Replace the `...` with a list of two numbers: `valence` and `arousal`, each moved to the plane from -1 to 1, so that 1 becomes -1, 5 becomes 0 and 9 becomes 1.

        The check calls `place([9, 9])`, which should give `[1.0, 1.0]`. Then `place([5, 5])`, which should give `[0.0, 0.0]`, and `place([3, 3])`, which should give `[-0.5, -0.5]`. Then more cases, with the seven words of the picture among them.
        """),
        L.task("Move both ratings from the scale from 1 to 9 to the plane from -1 to 1, valence first."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=5)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "`valence` and `arousal` each run from 1 to 9: a range of 8, with 5 in the middle. The plane runs from -1 to 1: a range of 2, with 0 in the middle. `return` gives the list of both numbers back.",
            "Check by hand with `place([7, 1])`: 7 lies 2 above the middle, half of the way to 9, and 1 lies at the bottom of the scale. So the check expects `[0.5, -1.0]`.",
            "`    return ___`",
        ],
        why="`[(valence - 5) / 4, (arousal - 5) / 4]` subtracts the middle, so that 5 lands on 0, and divides by 4, so that 9 lands on 1 and 1 on -1. The order matters: the valence comes first. In the cases that the check shows first, both numbers are the same, so a list with the arousal first only shows up as wrong in the other cases.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_nearest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The nearest word

        `nearest(point, spots)` gives the emotion word whose point lies closest to a new point. `point` is a list `[x, y]` on the plane, and `spots` is a list of words, each a list of the word and its point: `[word, x, y]`. The function starts with `best` empty and `best_d` at 99, more than any distance on the plane. For each `word`, it computes the distance `d`, and keeps the word when `d` is smaller than `best_d`. Replace the `...` with the distance between `point` and the point `x`, `y` of the word.

        The check calls `nearest([0.5, 0.25], [["excited", 0.75, 0.75], ["happy", 0.75, 0.25]])`, which should give `"happy"`. Then `nearest([-0.5, 0.5], [["sad", -0.75, -0.5], ["angry", -0.75, 0.75], ["calm", 0.5, -0.75]])`, which should give `"angry"`, and `nearest([0.25, -0.5], [["sad", -0.75, -0.5], ["calm", 0.5, -0.75]])`, which should give `"calm"`. Then more cases, with the five entries of the mood diary of the picture among them.
        """),
        L.task("Compute the length of the straight line from point to the point x, y of the word."),
    ])
    return


@app.cell(hide_code=True)
def exercise_nearest():
    box_nearest = L.code_box("nearest", lines=10)
    box_nearest
    return (box_nearest,)


@app.cell(hide_code=True)
def check_nearest(box_nearest):
    result_nearest = L.check("nearest", box_nearest.value)
    result_nearest
    return (result_nearest,)


@app.cell(hide_code=True)
def hints_nearest():
    L.hints(
        "nearest",
        [
            "`point[0]` and `point[1]` are the two numbers of the new point, and `x` and `y` the two numbers of the word. `d` is the distance between the two points, as in the loop of the distance exercise, and `** 0.5` takes a square root.",
            "Check by hand with `nearest([0.0, 0.0], [[\"calm\", 0.3, -0.4], [\"tired\", 0.0, -0.6]])`: calm lies 0.5 away, since 0.09 + 0.16 = 0.25, whose square root is 0.5, and tired lies 0.6 away. So the check expects `\"calm\"`.",
            "`        d = ___`",
        ],
        why="`((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5` is the length of the straight line between the two points. Without `** 0.5`, the squares alone pick the same word, since a smaller distance always has a smaller square. Adding up the two differences without squares, as `abs(point[0] - x) + abs(point[1] - y)`, measures along the axes, and picks a different word for `nearest([0.0, 0.0], [[\"happy\", 0.5, 0.5], [\"calm\", 0.8, 0.0]])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A face in an app

    Use what you read about the three views.
    """)
    return


@app.cell(hide_code=True)
def choice_which_view():
    choice_which = L.choice(
        "which",
        question="A made-up app looks at a photo of a person who scowls, and says: \"angry, 92%\". The person was in fact squinting against the sun. Which view in this lesson warns most clearly that an app can be wrong like this?",
        options={
            "basic": "Basic emotions, since anger has its own face",
            "right": "Constructed emotion",
            "plane": "Valence and arousal, since a scowl gives a point on the plane",
            "none": "None of them, since an app that says 92% is nearly always right about a face",
        },
        correct="right",
        why={
            "right": "Right: by Barrett's view, the brain makes an emotion from the body, the situation and learned concepts, so a scowl alone does not say what someone feels. In the review, people scowled in anger only about a quarter of the time. What would the app need besides the photo?",
            "basic": "That view is the one the app assumes: one face, one emotion. Which view says that a scowl alone does not tell you what someone feels?",
            "plane": "The plane places feelings by valence and arousal, but it says nothing about reading them from a photo. Which view says that a scowl alone does not tell you what someone feels?",
            "none": "A percentage says how sure the app is, not how often it is right, and people scowled in anger only about a quarter of the time. Which view says that a scowl alone does not tell you what someone feels?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Why we treat machines as people](/course/open/hai-anthropomorphism?lang=en), people read a mind into a machine. Here, you saw three answers to what an emotion is: a few basic emotions, each with its own face (Ekman), a place on the plane of valence and arousal (Russell), and something the brain constructs from the body and the situation (Barrett). By your `place`, the seven made-up words lie on the plane from -1 to 1, and by your `nearest`, the made-up diary gets afraid on Thursday and angry on Friday, two words only a quarter apart. In [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en), you measured distances between vectors; here, a distance names a feeling. In *Recognizing emotion in text and the body*, you look at systems that try to read emotion from a text, a voice or a heartbeat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_nearest, result_place):
    L.wrap_up(result_place, result_nearest, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
