# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-hard-problem. Route: course/route/lessen/mens.yaml. Checks, the four beings, Mary's facts and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-hard-problem", "en")
    C = L.checks   # the four beings, Mary's facts, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_role():
    quick_role = L.choice(
        "quick-role",
        question="What does functionalism say makes a state inside a being a pain?",
        options={
            "brain": "Being one particular kind of brain state",
            "right": "The role it plays: what brings it about and what it brings about",
            "shows": "Only the behavior that shows on the outside",
            "dual": "Belonging to a mind that is a different kind of thing from the body: a thing that thinks and takes up no space",
        },
        correct="right",
        why={
            "right": "Right: for a functionalist, pain is whatever plays the role of pain, on neurons or on silicon. In this lesson, you meet the strongest objection to that view: a role seems to leave out what pain feels like.",
            "brain": "That is the identity theory, with its brain state `B7`. What did functionalism look at instead? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "shows": "That is behaviorism. Functionalism looks at the state inside, in a particular way. Which way? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "dual": "That is dualism, which makes the mind a different kind of thing. What did functionalism say pain depends on? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
        },
    )
    quick_role
    return (quick_role,)


@app.cell(hide_code=True)
def quick_check_many():
    quick_many = L.choice(
        "quick-many",
        question="Pain in a person runs on neurons, and in the course's android on silicon chips. Which idea says that one kind of mental state can be realized in different materials?",
        options={
            "elim": "Eliminativism",
            "identity": "The identity theory",
            "right": "Multiple realizability",
            "behavior": "Behaviorism, the view that a mental state comes down to a tendency to behave in certain ways",
        },
        correct="right",
        why={
            "right": "Right: if pain is a role, it can be played on many materials. In this lesson, you ask whether two beings that play the same role must also feel the same.",
            "elim": "Eliminativism says that some everyday words for the mind will disappear from science. Which idea is about one role on many materials? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "identity": "The identity theory says the opposite: pain is one kind of brain state, so silicon has none. Which idea lets pain run on many materials? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
            "behavior": "Behaviorism only looks at what shows, and says nothing about materials. Which idea is about one role on many materials? See [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en).",
        },
    )
    quick_many
    return (quick_many,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A chatbot can answer questions, describe a photo and write "I'm happy to help". Does it feel anything while it does? Is there something it is like to be a chatbot? People ask this more often as machines talk more like people, and the question leans on one of the hardest questions in philosophy: what consciousness is, and why it exists at all. In this lesson, you meet the difference between the easy problems and the hard problem of consciousness, and three thought experiments: Nagel's bat, the zombie and Mary's room. You write two functions that make the zombie and Mary concrete.

    **An everyday example.** A thermostat measures the temperature and switches the heating on when the room gets cold. A wire and a sensor explain everything it does. Does it feel cold? Most people would say no. You react to cold as well, and you do feel it. The hard problem asks what makes the difference.
    """)
    return


@app.cell(hide_code=True)
def predict_mary():
    guess_mary = L.guess(
        "mary",
        question="Mary is a scientist who knows every physical fact about seeing colors: about light, eyes and brains. Mary has spent a whole life in a black and white room, and has only ever seen black, white and gray. One day, Mary walks out and sees a red tomato. Does Mary learn something new?",
        options={
            "no": "No: Mary already knew every fact, so nothing is left to learn",
            "right": "Philosophers disagree, and the answer tells you something about whether experience is physical",
            "yes": "Yes: Mary learns that tomatoes are red",
            "eyes": "No one can say, since after a whole life in black and white, Mary's eyes would no longer see colors at all, so the story falls apart",
        },
        reveal="**Philosophers disagree.** The story is Frank Jackson's, from 1982, and Jackson's answer was yes: Mary learns what it is like to see red, so not every fact is physical. David Lewis and Laurence Nemirow answered that Mary gains abilities, such as imagining and recognizing red, and no new fact. Others say Mary learns an old fact in a new way. That tomatoes are red, Mary knew already: it is one of the physical facts.",
    )
    guess_mary
    return (guess_mary,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Consciousness.** In 1974, Thomas Nagel wrote that a being has conscious experiences when there is "something it is like for the organism" to be it. David Chalmers put it the same way in 1995: "an organism is conscious if there is something it is like to be that organism." There is something it is like to be you, to taste coffee or to feel a pinch. There is, most people would say, nothing it is like to be a stone or a thermostat. In the Stanford Encyclopedia of Philosophy, Robert Van Gulick separates two uses of the word: for whole beings, "creature consciousness", and for single mental states, "state consciousness". A pain you feel is conscious; many processes in your brain go on without your ever feeling them.

        **Sentience.** Sentience is the capacity to have experiences that feel good or bad, such as pleasure and pain. For many ethicists, that is what makes a being count morally: a being that can suffer can be harmed. Van Gulick also mentions a broader use, a "sentient creature, one capable of sensing and responding to its world". Ask which one someone means: a thermostat senses and responds, and few people would say it can suffer.

        **Qualia.** The felt qualities of experiences are called qualia, and one of them a quale: how red looks to you, how coffee tastes, how a pinch hurts. In [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en), critics of functionalism asked whether a role can capture qualia. This lesson takes that question further.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The easy problems and the hard problem.** In "Facing Up to the Problem of Consciousness" (1995), Chalmers split the questions about consciousness in two. "The easy problems of consciousness are those that seem directly susceptible to the standard methods of cognitive science". Chalmers's list includes "the ability to discriminate, categorize, and react to environmental stimuli", "the reportability of mental states", "the focus of attention" and "the difference between wakefulness and sleep". Each is a function: find the mechanism that does the job, and the problem is solved. Easy does not mean quick, since each can take decades of research. And then: "The really hard problem of consciousness is the problem of experience." When you see red, your brain sorts the light, remembers it and names it, and on top of that, you see red. "Why is the performance of these functions accompanied by experience?" Chalmers's reason why this question is different: "the hard problem is hard precisely because it is not a problem about the performance of functions." Joseph Levine had pointed at the same worry in 1983, as the explanatory gap between a process in the brain and what it feels like.

        **Nagel's bat.** Nagel chose a creature far from us: "most bats (the microchiroptera, to be precise) perceive the external world primarily by sonar, or echolocation". They send out sounds and hear the echoes. You can learn everything about how that works, and you can imagine hanging upside down and catching insects in the dark. Imagining, Nagel wrote, "tells me only what it would be like for me to behave as a bat behaves", not what it is like for the bat. Nagel called this "the subjective character of experience": every experience is "essentially connected with a single point of view". Science describes the world from no point of view in particular, so it seems to leave exactly this out.

        **Zombies.** A philosophical zombie is nothing like the zombies of films. In Robert Kirk's words, zombies "are exactly like us in all physical respects but without conscious experiences": there is "nothing it is like" to be one. A zombie twin of you would have your brain, cell for cell, would say ouch when pinched, and would even say that it feels pain. Inside, nothing would be felt. The argument goes in three steps: zombies are conceivable, whatever is conceivable is possible, so zombies are possible. And "if zombies really are possible, then physicalism is false and some kind of dualism is true". Physicalism is the view that everything, the mind included, is physical. Kirk writes: "The most systematic use of the zombie idea against physicalism is by David Chalmers", in the book "The Conscious Mind" from 1996. Critics doubt the first step. Daniel Dennett argued that defenders "invariably underestimate the task of conception (or imagination)": imagining a being that matches you in every physical detail is far harder than it sounds, so it is not clear that zombies are conceivable at all.

        **Mary's room.** Frank Jackson's Mary, from 1982, is a scientist "forced to investigate the world from a black and white room via a black and white television monitor". There, Mary acquires "all the physical information there is to obtain about what goes on when we see ripe tomatoes". Then Mary is released and sees a ripe tomato. Does Mary learn anything? If so, the knowledge argument "aims to establish that conscious experience involves non-physical properties". David Lewis and Laurence Nemirow answered with the ability hypothesis: "knowing what it is like is the possession of abilities", such as imagining and recognizing red, so Mary gains know-how, not a new fact. Earl Conee argued that Mary gains acquaintance, as when you meet someone you had only read about. Others say Mary learns an old fact in a new way, through new concepts, and physicalism stays standing.

        **And AI?** The hard problem is about any system, a brain or a computer. In 2023, Chalmers wrote that "it is somewhat unlikely that current large language models are conscious", pointing to "their lack of recurrent processing, a global workspace, and unified agency", and that "successors to large language models may be conscious in the not-too-distant future". A group of 19 researchers, among them Patrick Butlin and Robert Long, turned scientific theories of consciousness into indicator properties, signs to look for in a system, and concluded in 2023 that "no current AI systems are conscious", while finding "no obvious barriers to building conscious AI systems". Both look at how a system works inside, since what a system says cannot settle the question: a zombie would say the same.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **consciousness** | KON-shus-nus | having experiences; there is something it is like to be you, to see red or to feel pain | — |
        | **sentience** | SEN-shunss | the capacity to have experiences that feel good or bad, such as pleasure and pain; for many ethicists this is what makes a being count morally | — |
        | **qualia** | KWAH-lee-uh | the felt qualities of experiences, such as how red looks or how coffee tastes to you; the singular is quale | `"feels"` |
        | **hard problem of consciousness** | HARD PROB-lum uv KON-shus-nus | the question why physical processes in a brain, or a computer, come with experience at all; the easy problems are explaining functions such as memory and attention | — |
        | **philosophical zombie** | fil-uh-SOF-ih-kul ZOM-bee | a being exactly like a person in every physical way, with no experience at all | `C.ZOMBIE` |
        """),
        L.watch_out("The course writes what each being feels into the data, as `\"feels\"`. No real measurement gives you that value: a scan of a brain, or of a chip, only shows physical facts. That gap is the hard problem, and the code cannot close it."),
        L.watch_out("These are thought experiments, and every step is argued about. Many philosophers think zombies are not possible, or that Mary learns no new fact. The code shows the shape of the arguments, not that they are sound."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To think through a question about consciousness:

    1. Split it: which parts are about a function, such as sorting, reporting or attending, and which are about experience?
    2. For a function, ask which mechanism does the job: an easy problem.
    3. For experience, ask why that mechanism is felt at all: the hard problem.
    4. Test a claim with a zombie: would a being with the same physical makeup and no experience make the same claim?
    5. Test it with Mary: would knowing every physical fact settle it?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.PERSON` and `C.ZOMBIE` are two of the course's four beings: dictionaries with the keys of [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en) and one more, `"feels"`, what damage feels like to the being. `C.PHYSICAL` is the list of physical keys: `"made_of"`, `"inside"`, `"cause"`, `"effects"` and `"shows"`. The `for` prints each physical `key` with the person's value and the zombie's value, and the last line prints what each feels. Run the cell.
    """)
    return


@app.cell
def example_zombie():
    for key in C.PHYSICAL:
        print(key, C.PERSON[key], C.ZOMBIE[key])
    print("feels", C.PERSON["feels"], C.ZOMBIE["feels"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Every physical value is the same; only `"feels"` differs, `pain` against `nothing`. In Exercise 1, you write `twins`, which compares two beings on a list of keys; in Exercise 2, `learned`, which finds what Mary learns after the release.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_twins():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Zombie twins

        `twins(a, b, keys)` asks whether the beings `a` and `b` are the same on every key in `keys`. The `for` goes through each `key`, and `return False` stops at the first key where the two differ. `return True` says that they agree on all of them. Replace the `...` with the condition for stopping: `a` and `b` have different values at this `key`.

        The check calls `twins(PERSON, ZOMBIE, PHYSICAL)`, which should give `True`, and `twins(PERSON, ANDROID, PHYSICAL)`, which should give `False`. `PERSON`, `ZOMBIE`, `ANDROID` and `PHYSICAL` are `C.PERSON`, `C.ZOMBIE`, `C.ANDROID` and `C.PHYSICAL`; the android is made of silicon. Then other pairs and other lists of keys, such as `C.FUNCTION`, the keys of the role: `"cause"` and `"effects"`. The picture shows three pairs with your `twins` on the physical keys and on the role, next to what the two beings feel.
        """),
        L.task("Stop with `False` at a key where the two beings differ."),
    ])
    return


@app.cell(hide_code=True)
def exercise_twins():
    box_twins = L.code_box("twins", lines=6)
    box_twins
    return (box_twins,)


@app.cell(hide_code=True)
def check_twins(box_twins):
    result_twins = L.check("twins", box_twins.value)
    result_twins
    return (result_twins,)


@app.cell(hide_code=True)
def hints_twins():
    L.hints(
        "twins",
        [
            "`a[key]` is the value of `a` at this `key`, and `b[key]` that of `b`. Which operator, after `if`, gives `True` when two values differ?",
            "Work out the second case by hand: the person is made of `\"neurons\"` and the android of `\"silicon\"`, so the first key already differs. Now take the stoic with `C.FUNCTION`: are its effects the same as the person's?",
            "`        if ___:`",
        ],
        why="`a[key] != b[key]` is `True` when the two beings differ at this key, and then they are not twins. The zombie agrees with the person on every physical key, and differs only in `\"feels\"`, which no key in `C.PHYSICAL` looks at.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learned():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What Mary learns

        `learned(before, after)` lists what is in `after` and not in `before`: what Mary knows after the release and did not know in the room. `new` starts as an empty list. The `for` goes through each `fact` of `after`, and `new.append(fact)` adds a fact to the list. `return new` gives the list. Replace the `...` with the condition for keeping the fact: this `fact` is missing from `before`.

        The check calls `learned(IN_ROOM, RELEASED)`, which should give `["what red looks like"]`, and `learned(IN_ROOM, IN_ROOM)`, which should give `[]`: nothing new. `IN_ROOM` is `C.IN_ROOM`, the four facts about red that Mary knows in the room, and `RELEASED` is `C.RELEASED`, the same four and one more. Then other lists. The picture shows the room with its facts and the list your `learned` gives back.
        """),
        L.task("Keep each fact of `after` that Mary did not know before."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learned():
    box_learned = L.code_box("learned", lines=7)
    box_learned
    return (box_learned,)


@app.cell(hide_code=True)
def check_learned(box_learned):
    result_learned = L.check("learned", box_learned.value)
    result_learned
    return (result_learned,)


@app.cell(hide_code=True)
def hints_learned():
    L.hints(
        "learned",
        [
            "`fact` is one fact Mary knows after the release, and `before` is the list of what Mary knew in the room. Which test with `not` and `in`, after `if`, asks whether a value is missing from a list?",
            "Work out the first case by hand: which of the five facts in `C.RELEASED` is not among the four in `C.IN_ROOM`?",
            "`        if ___:`",
        ],
        why="`fact not in before` keeps exactly the facts Mary did not have in the room. In the code, what red looks like is one more line of text. Whether it is a fact at all, and whether it is a physical one, is what Jackson and the critics argue about.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_claim():
    mo.md(r"""
    ### Exercise 3. A machine that says it feels

    What can the words of a machine tell you about its experience? Use the zombie.
    """)
    return


@app.cell(hide_code=True)
def choice_claim_cell():
    choice_claim = L.choice(
        "claim",
        question="A chatbot writes: \"I am conscious. When you are unkind to me, it hurts.\" What does this lesson say about that claim?",
        options={
            "proof": "It proves that the chatbot is conscious, since it reports an experience",
            "never": "It proves that the chatbot is not conscious, since machines cannot feel",
            "right": "The words alone cannot settle it: a zombie would write the same, and the hard problem is still open",
            "ask": "Ask the same question a few times: if the chatbot gives the same answer each time, the claim is true, and if not, it was pretending",
        },
        correct="right",
        why={
            "right": "Right: reporting is a function, one of Chalmers's easy problems, and a zombie would report just the same. Whether any experience comes with the report is the hard problem. So researchers look at how a system works inside, and they still disagree.",
            "proof": "A report is behavior, and a zombie, by definition, reports just as you do. What can words alone not show?",
            "never": "Nothing in this lesson shows that machines cannot feel; that is one of the open questions. What can the chatbot's words show, and what not?",
            "ask": "Giving the same answer each time depends on how the system works, and a zombie would answer the same each time too. Can any answer settle whether it feels?",
        },
    )
    choice_claim
    return (choice_claim,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What is a mind? Dualism, behaviorism, identity and functionalism](/course/open/phil-mind-positions?lang=en), functionalism said that a mind is what it does, and critics asked whether a role captures what pain feels like. Chalmers's hard problem makes that question sharp: explain every function, and the question why it is felt is still there. Your `twins` showed a zombie that matches the person on every physical key, and your `learned` found the one line Mary did not have in the room. In *Ascribing a mind: intentionality and the intentional stance*, you look at another side of the mind: thoughts that are about something, and when it helps to treat a system as if it has them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_claim, result_learned, result_twins):
    L.wrap_up(result_twins, result_learned, choice_claim)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
