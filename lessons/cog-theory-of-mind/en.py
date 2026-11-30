# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-theory-of-mind. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-theory-of-mind", "en")
    C = L.checks   # the made-up stories and record of looks, believes and joint, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en) and [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_zone():
    quick_zone = L.choice(
        "quick-zone",
        question="A child can finish a puzzle of 20 pieces with help from an adult, but not yet alone. In Vygotsky's terms, where does the puzzle lie?",
        options={
            "stage": "In the sensorimotor stage",
            "right": "In the zone of proximal development",
            "core": "In core knowledge",
            "anotb": "In the A-not-B error, since the child keeps looking for each piece where it was before",
        },
        correct="right",
        why={
            "right": "Right: between what a child can do alone and what the child can do with help. In this lesson, you see when children come to understand that others can believe something false.",
            "stage": "The sensorimotor stage is the first of Piaget's four stages; it says nothing about help. Which idea is about the space between alone and with help? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
            "core": "Core knowledge is a small set of basic systems that babies seem to have early on, not what help adds. Which idea is about the space between alone and with help? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
            "anotb": "The A-not-B error is a baby who searches at the old hiding place; here, the point is what help makes possible. Which idea is about the space between alone and with help? See [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en).",
        },
    )
    quick_zone
    return (quick_zone,)


@app.cell(hide_code=True)
def quick_check_stance():
    quick_stance = L.choice(
        "quick-stance",
        question="With the intentional stance, you ascribe beliefs and a desire to a chess program: it wants to win, and it believes that one move wins at once. What do you predict?",
        options={
            "random": "A random move",
            "code": "Nothing until you have read its code",
            "right": "It plays the move that wins",
            "people": "Nothing, since only people have beliefs, so the stance does not apply to a program",
        },
        correct="right",
        why={
            "right": "Right: from beliefs and a desire to a prediction. In this lesson, you predict people the same way, even when what a person believes is false.",
            "random": "A rational player with that belief and that desire does not pick at random. What would a rational player do? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "code": "Reading the code is the design stance, or even the physical one. What does the intentional stance use instead? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "people": "Dennett's stance works for people, chess programs and chatbots alike: it is judged by how well it predicts. What does it predict here? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
        },
    )
    quick_stance
    return (quick_stance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    To work with other people, you keep track of what they know. A colleague who missed a message still acts on the old plan, and you can predict it, because you know what the colleague believes, even though it is false. Psychologists call this ability theory of mind, and they test it with a short story about two characters, Sally and Anne. In this lesson, you see what theory of mind is, how the false-belief task tests it, two views on how people do it, and joint attention, which comes much earlier. With Python, you write a model of what each person in a story believes, and count moments of joint attention in a made-up record of looks.

    **An everyday example.** While a housemate is out, you move the umbrella from the hall to a kitchen cupboard. When the housemate comes home, you know where the housemate will look first: in the hall.
    """)
    return


@app.cell(hide_code=True)
def predict_ages():
    guess_ages = L.guess(
        "ages",
        question="Children of 3 and children of 5 hear the story: Sally puts a marble in a basket and leaves, Anne moves the marble to a box, and Sally comes back. Asked where Sally will look for the marble, who answers the basket? Answer before you read on.",
        options={
            "right": "Mostly the 5-year-olds",
            "both": "Both ages",
            "three": "Mostly the 3-year-olds",
            "none": "Neither, since children understand what others believe only from about the age of 7",
        },
        reveal="**Mostly the 5-year-olds.** The cognitive scientist Rebecca Saxe wrote in 2008 that adults answer the basket, and: \"Children at age 5 see it the same way: they breeze through the false belief task.\" \"But 3-year-old children do not.\" In Saxe's words, \"These results suggest that children's theory of mind is still developing between the ages of 3 and 5 years.\"",
    )
    guess_ages
    return (guess_ages,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Theory of mind.** People explain and predict what others do from what others believe and want. Rebecca Saxe calls understanding others "by inferring and reasoning about another person's states of mind" the "theory of mind". The name says theory, but whether it really is one is part of the debate below.

        **The false-belief task.** "The most common measure of theory of mind, in cognitive science, is the 'false belief task'", in Saxe's words. One version is the Sally–Anne test, "used in developmental psychology to measure a person's social cognitive ability to attribute false beliefs to others" (English Wikipedia), and based on the earlier study by Wimmer and Perner (1983). Sally puts a marble in a basket and leaves; Anne moves the marble to a box; Sally comes back. Where will Sally look? To answer the basket, a child has to keep Sally's belief apart from where the marble really is. In 1985, Baron-Cohen, Leslie and Frith asked in the journal *Cognition*: "Does the autistic child have a 'theory of mind'?" Of 27 clinically unimpaired children, 23 answered right (85%), of 14 children with Down syndrome 12 (86%), and of 20 autistic children 4 (20%). Later work is more careful: on Wikipedia, "there is a growing uncertainty among scientists about the importance of the underlying theory-of-mind hypothesis of autism". And Saxe warns: "Failure on the false belief task is not indisputable evidence of a specific delay in the theory of mind, however." A failed test can have other causes.

        **Two views.** How do people do it? One answer, in the Stanford Encyclopedia of Philosophy: "We typically arrive at representing others' mental states by simulating these states in our own mind". This simulation theory was "established in 1986, with the publication of Gordon's 'Folk Psychology as Simulation' and Heal's 'Replication and Functionalism'". "The main rival of ST is the Theory-Theory", with Gopnik and Wellman (1992) among its sources: "the view that a tacit psychological theory underlies the ability to represent and reason about others' mental states". Asked where Sally will look, a simulator imagines being Sally; a theory-theorist applies a rule, such as: people look where they believe a thing is. In Exercise 1, you write such a rule as code.

        **Joint attention.** Long before children pass the false-belief task, they share attention. Tomasello and Carpenter write, in a paper from 2007, that "joint attention is not just two people experiencing the same thing at the same time", but "two people experiencing the same thing at the same time and knowing together that they are doing this". It belongs to what they call shared intentionality, "sometimes called 'we' intentionality", whose "basic skills and motivations" typically emerge "at around the first birthday"; "by 9 months of age, human infants have begun to direct others' attention to objects." In their comparisons with chimpanzees: "when it came to sharing attention, we saw virtually no relevant behavior in the chimpanzees." Their conclusion: "what makes human cognition different is not more individual brainpower, but rather the ability of humans to learn through other persons and their artifacts". In Exercise 2, you count joint attention in a made-up record of looks.

        **And language models?** The English Wikipedia article on the Sally–Anne test notes that "researchers have found that frontier models can now routinely pass classic false-belief tasks like the Sally–Anne test". Whether that shows a theory of mind is a different question. The story of Sally and Anne is on the web in many versions, so a pass can come from text about the story; and as with a child who fails, a score alone does not show what goes on inside. That is the problem of other minds from [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).

        The picture shows the story, and joint attention:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        1 and 2: the marble goes into the basket while Sally and Anne both watch, then into the box while only Anne watches. 3: Sally looks in the basket, where Sally last saw the marble. Joint attention: a baby and a parent look at the same toy, and at each other.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **theory of mind** | THEER-ee uv MYND | the ability to understand that others have their own beliefs, wishes and intentions, which can differ from yours and from the truth, and to use that to predict what they will do | `believes(events, person)` |
        | **false-belief task** | FAWLS bih-LEEF TASK | a test of theory of mind: Sally puts a marble in a basket and leaves, Anne moves it to a box, and the child is asked where Sally will look; answering "in the basket" shows the child understands that someone else can believe something untrue | `believes(events, "Sally")` |
        | **joint attention** | JOYNT uh-TEN-shun | two people attending to the same thing and knowing that the other does too, for example when a baby follows a parent's gaze to a toy and looks back | `joint(moments)` |
        """),
        L.watch_out("`believes` is a model of the story, not of a mind: it follows only who saw which move, and leaves out everything a person might guess, hear or forget."),
        L.watch_out("A count from `joint` depends on the coding rule: the rule in this lesson is made up, and a different rule counts different moments."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    How the model finds what one person believes about the marble:

    1. Start with `"?"`: the person has not seen the marble go anywhere yet.
    2. Take the moves in order.
    3. When the person saw a move, the person now thinks the marble is at its new place.
    4. When the person did not see a move, nothing changes in what the person thinks.
    5. After the last move, the place is where the person will look.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 and 4 for the story of Sally and Anne. Each move is a dictionary, as in [Dictionaries](/course/open/py-dicts?lang=en), with its place under `"to"` and everyone who saw it under `"seen_by"`; `in` asks whether a name is in a list. Run the cell.
    """)
    return


@app.cell
def example_story():
    story = [{"to": "basket", "seen_by": ["Sally", "Anne"]}, {"to": "box", "seen_by": ["Anne"]}]
    print("Sally" in story[0]["seen_by"], "Sally" in story[1]["seen_by"])
    print("Anne" in story[0]["seen_by"], "Anne" in story[1]["seen_by"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Sally saw the first move, into the basket, but not the second, `True False`: Sally still thinks the marble is in the basket, and looks there. Anne saw both moves, `True True`, and thinks the box, where the marble really is. Sally's belief is false, and a child who answers the basket keeps it apart from the truth. In Exercise 1, you write this for any story and any person; in Exercise 2, you count moments of joint attention.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_believes():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Where will they look?

        `believes(events, person)` gets a list of moves, `events`, and a name, `person`. Each move `event` is a dictionary with the place where the marble goes under `"to"`, and the list of everyone who saw the move under `"seen_by"`. `place` starts at `"?"`, the loop `for event in events` takes the moves in order, `place = event["to"]` takes the new place, and `return place` gives where `person` thinks the marble is. Replace the `...` with the test for a move that `person` saw.

        The check calls `believes([{"to": "basket", "seen_by": ["Sally", "Anne"]}, {"to": "box", "seen_by": ["Anne"]}], "Sally")`, the story of Sally and Anne, which should give `"basket"`. Then `believes([{"to": "box", "seen_by": ["Sally"]}, {"to": "bag", "seen_by": ["Sally", "Anne"]}], "Sally")`, which should give `"bag"`, and `believes([{"to": "basket", "seen_by": ["Anne"]}], "Sally")`, which should give `"?"`, since Sally saw no move. Then other stories and other people.
        """),
        L.task("Write the test for a move that `person` saw."),
    ])
    return


@app.cell(hide_code=True)
def exercise_believes():
    box_believes = L.code_box("believes", lines=7)
    box_believes
    return (box_believes,)


@app.cell(hide_code=True)
def check_believes(box_believes):
    result_believes = L.check("believes", box_believes.value)
    result_believes
    return (result_believes,)


@app.cell(hide_code=True)
def hints_believes():
    L.hints(
        "believes",
        [
            "`event[\"seen_by\"]` is the list of everyone who saw the move `event`, and `person` is the name the call asks about. `in` asks whether a value is in a list: the test is whether `person` is in that list.",
            "Check by hand with `believes([{\"to\": \"basket\", \"seen_by\": [\"Sally\", \"Anne\"]}, {\"to\": \"box\", \"seen_by\": [\"Anne\"]}], \"Sally\")`: Sally saw the move into the basket, so `place` becomes `\"basket\"`; Sally did not see the move into the box, so `place` stays. The check expects `\"basket\"`.",
            "`        if ___:`",
        ],
        why="`person in event[\"seen_by\"]` is true only for a move that `person` saw: each person follows only the moves seen, so a belief stays behind when the marble moves unseen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_joint():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Looking together

        To count joint attention in a video, you need a rule for what counts. This exercise uses a coding rule made up for the lesson: a moment counts when the baby and the parent look at the same thing, and the baby looks back at the parent right after. In the rule, the look back stands for the "knowing together".

        `joint(moments)` gets a list of moments, `moments`, in order. Each moment is a dictionary with what the baby looks at under `"baby"`, and what the parent looks at under `"parent"`, such as `"toy"`, or `"parent"` and `"baby"` for a look at the other. `count` starts at 0, the loop `for k in range(len(moments) - 1)` goes over every moment that has a next one, `now` is moment `k`, and `count = count + 1` counts it. The first test, `now["baby"] == now["parent"]`, is there already; replace the `...` with the second: in the next moment, the baby looks at the parent.

        The check calls `joint([{"baby": "toy", "parent": "toy"}, {"baby": "parent", "parent": "toy"}])`, which should give `1`: both look at the toy, then the baby looks at the parent. Then `joint([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"}, {"baby": "cup", "parent": "cup"}])`, which should give `1`, and `joint([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"}, {"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "baby"}])`, which should give `2`. Then other records.
        """),
        L.task("Write the second test: in the next moment, the baby looks at the parent."),
    ])
    return


@app.cell(hide_code=True)
def exercise_joint():
    box_joint = L.code_box("joint", lines=8)
    box_joint
    return (box_joint,)


@app.cell(hide_code=True)
def check_joint(box_joint):
    result_joint = L.check("joint", box_joint.value)
    result_joint
    return (result_joint,)


@app.cell(hide_code=True)
def hints_joint():
    L.hints(
        "joint",
        [
            "`now` is the moment `moments[k]`, and the next moment is one place further in `moments`, at `k + 1`. A moment is a dictionary: its `\"baby\"` says what the baby looks at. The test asks whether that look, in the next moment, is `\"parent\"`.",
            "Check by hand with `joint([{\"baby\": \"toy\", \"parent\": \"toy\"}, {\"baby\": \"parent\", \"parent\": \"toy\"}])`: in moment 0, both look at the toy, and in moment 1, the baby looks at the parent, so moment 0 counts. The check expects `1`.",
            "`        if now[\"baby\"] == now[\"parent\"] and ___:`",
        ],
        why="`moments[k + 1][\"baby\"] == \"parent\"` asks whether the baby looks at the parent right after the shared look; with the first test, a moment counts only when both look at the same thing and the baby then checks with the parent.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Two views

    Use what you know about the two views on theory of mind.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="You read the story of Sally and Anne, imagine that you are Sally, and ask yourself where you would look. Which idea fits what you do?",
        options={
            "theory": "Theory-theory",
            "right": "Simulation theory",
            "design": "The design stance",
            "joint": "Joint attention, since you and Sally look at the same basket and both know it",
        },
        correct="right",
        why={
            "right": "Right: you run Sally's mind in your own, with Sally's beliefs in place of yours. What would a theory-theorist use instead?",
            "theory": "Theory-theory works with a tacit theory of minds, a rule such as: people look where they believe a thing is. Here, you put yourself in Sally's place: which view is that?",
            "design": "The design stance predicts a system from what it was built to do, such as an alarm clock. Sally has beliefs and desires: which view puts you in Sally's place?",
            "joint": "Joint attention is two people attending to the same thing at the same time and knowing it; you are not in the story at all. Which view lets you imagine being Sally?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Learning like a child: core knowledge, Piaget and Vygotsky](/course/open/cog-child-development?lang=en), you saw what babies seem to know early on; here, you saw what comes later: between the ages of 3 and 5, children come to understand that others can believe something false. In [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en), you predicted a system from the beliefs and the desire you gave it; your `believes` keeps a belief for each person, and a false belief leads to the wrong place. Each move in your stories was a dictionary, as in [Dictionaries](/course/open/py-dicts?lang=en). In *Thinking with body and world: 4E cognition*, you look at thinking that uses the body and the world around it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_believes, result_joint):
    L.wrap_up(result_believes, result_joint, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
