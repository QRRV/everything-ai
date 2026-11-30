# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-intentional-stance. Route: course/route/lessen/mens.yaml. Checks, the five systems and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-intentional-stance", "en")
    C = L.checks   # the five systems, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_easy():
    quick_easy = L.choice(
        "quick-easy",
        question="Which of these is one of Chalmers's easy problems of consciousness?",
        options={
            "why": "Explaining why seeing red feels like anything",
            "right": "Explaining how a brain reports what it sees",
            "bat": "Knowing what sonar is like for a bat",
            "zombie": "Showing that a being with your physical makeup and no experience at all could exist",
        },
        correct="right",
        why={
            "right": "Right: reporting is a function, and finding the mechanism that performs it is an easy problem. In this lesson, you meet another way to explain what a system does: by what it believes and wants.",
            "why": "That is the hard problem itself: why any function comes with experience. Which option is about a function? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
            "bat": "That is Nagel's question, about the subjective character of experience. Which option is about a function? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
            "zombie": "That is the first step of the zombie argument, and every step of it is argued about. Which option is about a function a brain performs? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
        },
    )
    quick_easy
    return (quick_easy,)


@app.cell(hide_code=True)
def quick_check_mary():
    quick_mary = L.choice(
        "quick-mary",
        question="Mary knows every physical fact about seeing colors, and then sees red for the first time. What did Lewis and Nemirow say Mary gains?",
        options={
            "fact": "A new fact, so not every fact is physical",
            "nothing": "Nothing at all",
            "right": "Abilities, such as imagining and recognizing red",
            "eyes": "Working color vision, since Mary's eyes only start to see colors once Mary leaves the room",
        },
        correct="right",
        why={
            "right": "Right: the ability hypothesis says that Mary gains know-how, not a new fact. In this lesson, the question moves from experience to thoughts: what makes a thought be about something?",
            "fact": "That was Jackson's own answer, and Lewis and Nemirow argued against it. What did they say Mary gains? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
            "nothing": "Lewis and Nemirow did think that Mary gains something, only not a new fact. What, then? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
            "eyes": "The thought experiment takes it that Mary's eyes work fine; the question is about knowledge. What did Lewis and Nemirow say Mary gains? See [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en).",
        },
    )
    quick_mary
    return (quick_mary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    When a chatbot answers, you might say that it "understood" your question and "wants" to help. People talk this way about thermostats, chess programs and pets. Is that a mistake, a figure of speech, or a good way to describe them? In this lesson, you meet intentionality, the way thoughts are about things, and Daniel Dennett's intentional stance: predicting a system by treating it as if it has beliefs and desires. Behind it lies an old question: how do you know that anyone, a machine or another person, has a mind at all? You write two functions: one that predicts with the intentional stance, and one that counts how often it is right.

    **An everyday example.** You say that your navigation app "thinks" you are still on the highway, or that it "wants" you to turn left. Nobody believes that a little person sits inside the phone. Still, the words work: they tell you what the app will do next.
    """)
    return


@app.cell(hide_code=True)
def predict_chess():
    guess_chess = L.guess(
        "chess",
        question="A chess program is about to make its move. You want to predict which move it makes, quickly and well. What works best?",
        options={
            "physical": "Follow the electric currents through its chip, one by one",
            "design": "Read its code line by line and work out by hand what it does",
            "right": "Assume it wants to win and knows the board, and look for its best move",
            "wait": "Nothing works: a chess program's moves are too complicated to predict, so the only way is to wait and see what it does",
        },
        reveal="**Assume it wants to win.** In 1971, Daniel Dennett called this the intentional stance. Following the currents is the physical stance, and reading the code the design stance. Both work in principle, and for a chess program both are far too much work. Treating it as a player that wants to win and knows the board predicts its move in a moment, and usually correctly.",
    )
    guess_chess
    return (guess_chess,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Intentionality.** "In philosophy, intentionality is the power of minds and mental states to be about, to represent, or to stand for, things", writes Pierre Jacob in the Stanford Encyclopedia of Philosophy. A thought about Paris is about Paris. A belief that it will rain is about rain, and a wish for coffee is about coffee. The word has nothing to do with intending to do something: it means aboutness. In 1874, Franz Brentano wrote of "the intentional (or mental) inexistence of an object": you can think of a unicorn, which does not exist, and your thought is still about something. Jacob writes that "Brentano held that intentionality is the hallmark of the mental": the thesis that "all and only mental states exhibit intentionality".

        **Borrowed aboutness.** Words, maps and photos are about things too. The word Paris on a page is about Paris, but only because people read and use it that way: without anyone to read it, it is ink. John Haugeland and John Searle call the aboutness of minds original, and that of words and maps derived, borrowed from the people who use them. Is the answer of a chatbot like a word on a page, with borrowed aboutness, or like a thought? Philosophers disagree, and Dennett doubted that the line between the two kinds is sharp at all.

        **Three stances.** In "Intentional Systems", from 1971, Daniel Dennett described three ways to predict what a system will do. From the physical stance, "our predictions are based on the actual physical state of the particular object": you use physics, such as the currents in a chip. From the design stance, "we make predictions solely from knowledge or assumptions about the system's functional design": you know that an alarm clock rings at the time you set, without knowing its physics. And "this third stance, with its assumption of rationality, is the Intentional stance": you treat the system as rational, give it the beliefs and desires it ought to have, and predict that it does what gets it what it wants, given what it believes. An intentional system, for Dennett, is "a system whose behavior can be (at least sometimes) explained and predicted by relying on ascriptions to the system of beliefs and desires."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **When it pays.** Dennett's answer to when you take the intentional stance: "Whenever we have reason to suppose the assumption of optimal design is warranted, and doubt the practicality of prediction from the design or physical stance." Dennett's example is a chess-playing computer. Predicting its moves from its currents, or even from its program, is hardly practical; assuming that it wants to win and knows the rules works. The stance stops working when a system breaks. A thermostat with a loose wire keeps the heating off however cold the room gets. No belief or desire explains that, and you need the physical stance to find the wire.

        **Really?** Do these systems really have beliefs? "Lingering doubts about whether the chess-playing computer really has beliefs and desires are misplaced", Dennett wrote, since "the definition of Intentional systems I have given does not say that Intentional systems really have beliefs and desires." And: "The decision to adopt the strategy is pragmatic, and is not intrinsically right or wrong." For Dennett, the stance is a tool, judged by how well it predicts. Many people still want to know whether anyone is home: whether a believer sits behind the predictions. That question leads to an old problem.

        **The problem of other minds.** In the Stanford Encyclopedia of Philosophy, Anita Avramides puts it as a question: "how do I know (or how can I justify the belief) that other beings exist who have thoughts, feelings and other mental attributes?" You know your own mind from the inside. Of everyone else, you see only bodies and behavior. In the nineteenth century, John Stuart Mill answered with an argument from analogy: other people have feelings, since "they have bodies like me, which I know in my own case, to be the antecedent condition of feelings", and they act as you do. One objection: "in the case of other minds the conclusion is logically uncheckable". And the analogy rests on a single case, your own.

        **And AI?** When you say that a chatbot "understood" your question or "wants" to help, you take the intentional stance. It often predicts well, since the system was trained to give helpful answers. Whether there are beliefs behind the answers is what the stance leaves open. The analogy helps less than with people: a chatbot talks somewhat like you, and has no body like yours. From the outside, you only ever see behavior, of a chatbot and of a person. And as with the hard problem, a prediction that works says nothing about experience: a zombie would be an intentional system too.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **intentionality** | in-TEN-shuh-NAL-ih-tee | the "aboutness" of mental states; a thought, belief or wish is always about something, such as rain or a friend; it has nothing to do with intending to do something | `"beliefs"` |
        | **physical stance** | FIZ-ih-kul STANSS | predicting a system from what it is made of and the laws of physics | — |
        | **design stance** | dih-ZYNE STANSS | predicting a system from what it was built to do, such as an alarm clock that rings at the set time | — |
        | **intentional stance** | in-TEN-shuh-nul STANSS | Daniel Dennett's strategy of predicting a system's behavior by treating it as a rational being with beliefs and desires, whatever it is made of | `predict` |
        | **problem of other minds** | PROB-lum uv UH-thur MYNDZ | the question how you can know that other beings have thoughts and feelings, when you only see their bodies and behavior | — |
        """),
        L.watch_out("The course writes each system's beliefs and desire into the data by hand. Your `predict` does not find out what a system believes: it works with what you ascribe to it. That is exactly what the intentional stance does."),
        L.watch_out("Taking the intentional stance toward a chatbot is not the same as saying that it understands you or feels anything. A prediction that works shows that the stance is useful, not what goes on inside."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To predict a system with the intentional stance:

    1. Ask what the system is for, or what it wants: its desire.
    2. Ask what it can know about its situation: its beliefs about which action leads where.
    3. Predict the action that, by those beliefs, gets it what it wants.
    4. Compare the prediction with what the system does.
    5. If the prediction fails, go down a level: to the design stance, how the system was built, or to the physical stance, what it is made of.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CHESS` is one of the course's five systems: a dictionary with a `"desire"`, what the system wants, and `"beliefs"`, a list of dictionaries. Each belief has an `"action"` and a `"leads_to"`: what the system believes that action leads to. The first line prints the desire, and the `for` prints each `belief`. Run the cell.
    """)
    return


@app.cell
def example_chess():
    print("wants", C.CHESS["desire"])
    for belief in C.CHESS["beliefs"]:
        print(belief["action"], "->", belief["leads_to"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The chess program wants to `win`, and believes that `take queen` leads there. So the intentional stance predicts `take queen`, without a look at its chip or its code. In Exercise 1, you write `predict`, which does this for any system; in Exercise 2, `hits`, which counts how often the predictions come true.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Predict with the intentional stance

        `predict(beliefs, desire)` gives the action that, by the system's `beliefs`, leads to its `desire`. The `for` goes through each `belief`, and `return belief["action"]` gives the action of a belief that fits. If no belief fits, `return "nothing"` says that the stance predicts nothing. Replace the `...` with the condition: this `belief` leads to the `desire`.

        The check calls `predict(THERMOSTAT["beliefs"], "warmer")`, which should give `"heat on"`, and `predict(CHESS["beliefs"], "win")`, which should give `"take queen"`. `THERMOSTAT` and `CHESS` are `C.THERMOSTAT` and `C.CHESS`. Then the beliefs of other systems with other desires, and a desire that no belief leads to. The picture shows four systems with their desire, their beliefs and what your `predict` gives.
        """),
        L.task("Give the action of the first belief that leads to the desire."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=6)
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
            "`belief[\"leads_to\"]` is what this `belief` says its action leads to, and `desire` is what the system wants. Which operator, after `if`, gives `True` when two values are the same?",
            "Work out the first case by hand: the thermostat wants `\"warmer\"`. Which of its two beliefs leads there, and which action does that belief have?",
            "`        if ___:`",
        ],
        why="`belief[\"leads_to\"] == desire` is `True` for a belief whose action leads to what the system wants, and `return` gives that action straight away. Nothing in it looks at what the system is made of: the same lines predict a thermostat, a chess program and a chatbot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hits():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How often the stance is right

        `hits(predicted, did)` counts how often a prediction came true. `predicted` and `did` are dictionaries with the same keys, the names of systems: `predicted` holds what the intentional stance predicts for each system, and `did` what each one did. `count` starts at `0`. The `for` goes through each `name` in `did`, and `count = count + 1` adds one hit. `return count` gives the number. Replace the `...` with the condition for a hit: for this `name`, the prediction and the action are the same.

        The check calls `hits(PREDICTED, DID)`, which should give `4`, and `hits(DID, DID)`, which should give `5`: every action predicts itself. `PREDICTED` is `C.PREDICTED`, made with the course's own `predict` for the five systems, and `DID` is `C.DID`. The fifth system is a broken thermostat with a loose wire. Then other dictionaries. The picture shows the five systems with what your `hits` gives for each one on its own, and for all five together.
        """),
        L.task("Add one hit for each name where the prediction came true."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hits():
    box_hits = L.code_box("hits", lines=7)
    box_hits
    return (box_hits,)


@app.cell(hide_code=True)
def check_hits(box_hits):
    result_hits = L.check("hits", box_hits.value)
    result_hits
    return (result_hits,)


@app.cell(hide_code=True)
def hints_hits():
    L.hints(
        "hits",
        [
            "`predicted[name]` is the prediction for this `name`, and `did[name]` what that system did. Which operator, after `if`, gives `True` when two values are the same?",
            "Work out the first case by hand: in `C.PREDICTED` and `C.DID`, the broken thermostat has `\"heat on\"` against `\"heat off\"`. How many of the five agree?",
            "`        if ___:`",
        ],
        why="`predicted[name] == did[name]` is `True` for each system that did what the stance predicted. Four of the five did; the broken thermostat did not, since a loose wire is not a belief or a desire. Dennett judged the stance by how well it predicts, and that is what `hits` counts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_minds():
    mo.md(r"""
    ### Exercise 3. Is anyone home?

    What do good predictions tell you about a mind? Use the problem of other minds.
    """)
    return


@app.cell(hide_code=True)
def choice_minds_cell():
    choice_minds = L.choice(
        "minds",
        question="The intentional stance predicts both your neighbor and a chatbot well. What does that show about whether they really have beliefs?",
        options={
            "proof": "Both really have beliefs, since the stance predicts both",
            "right": "It leaves that open: from outside, you only see behavior, which is the problem of other minds",
            "people": "Only the neighbor has beliefs, since the stance works for people and fails for programs",
            "ask": "Ask both whether they have beliefs, and believe the one that answers yes with the most detail and the most confidence",
        },
        correct="right",
        why={
            "right": "Right: Dennett's definition does not say that intentional systems really have beliefs, and from outside you see behavior, of a neighbor as of a chatbot. Mill's analogy gives you more reason in the neighbor's case, a body like yours, and still no check.",
            "proof": "Dennett's definition of an intentional system does not say that it really has beliefs. What does a good prediction show, and what not?",
            "people": "The stance worked for the chess program and the chatbot as well; your `hits` counted it. What can a good prediction not show?",
            "ask": "An answer is behavior as well, and a chatbot can say yes with detail and confidence. Can any answer settle what goes on inside?",
        },
    )
    choice_minds
    return (choice_minds,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Consciousness and the hard problem](/course/open/phil-hard-problem?lang=en), a zombie matched a person on every physical key and felt nothing. This lesson looked at another side of the mind: thoughts that are about something. Your `predict` treated four very different systems as if they had beliefs and a desire, and your `hits` counted how often that came true. Whether they really have beliefs, the stance leaves open, as it does for every mind except your own. In *Thinking as computing: physical symbol systems*, you meet the idea that thinking is a kind of computing with symbols.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_minds, result_hits, result_predict):
    L.wrap_up(result_predict, result_hits, choice_minds)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
