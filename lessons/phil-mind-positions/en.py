# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-mind-positions. Route: course/route/lessen/mens.yaml. Checks, the six beings and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-mind-positions", "en")
    C = L.checks   # the six beings, the roles, the course's tests and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_strong():
    quick_strong = L.choice(
        "quick-strong",
        question="Searle aimed the Chinese room at a claim called strong AI. What does strong AI say?",
        options={
            "tool": "That computers are useful tools for studying the mind",
            "right": "That a suitably programmed computer really is a mind and understands",
            "faster": "That AI will one day think faster than people",
            "test": "That a program that passes a Turing test in Chinese was written by someone who reads Chinese, and so understands through its programmer",
        },
        correct="right",
        why={
            "right": "Right: strong AI says that \"the appropriately programmed computer really is a mind\". In this lesson, you meet the view of the mind behind that claim: functionalism, which says a mind is what it does, whatever it runs on.",
            "tool": "That is weak AI, which Searle had no quarrel with. What did the stronger claim say about a programmed computer? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "faster": "Strong AI is not about speed. What did it claim a suitably programmed computer is? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "test": "Who wrote the program does not come into it. What did strong AI claim about the computer that runs it? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
        },
    )
    quick_strong
    return (quick_strong,)


@app.cell(hide_code=True)
def quick_check_syntax():
    quick_syntax = L.choice(
        "quick-syntax",
        question="Searle wrote: \"Syntax by itself is neither constitutive of nor sufficient for semantics.\" What does that mean?",
        options={
            "right": "Rules for the shapes of symbols do not give them meaning",
            "slow": "Programs are too slow to understand language",
            "grammar": "A program needs grammar rules before it can understand",
            "more": "With enough rules for symbols, meaning appears by itself, as long as the rule book is large enough",
        },
        correct="right",
        why={
            "right": "Right: in the room, only the shapes of the symbols count, and their meanings never come in. Whether a mind is more than the right rules is one of the questions behind the positions in this lesson.",
            "slow": "Searle's argument does not depend on speed: the room may answer as fast as you like. What do rules for symbols leave out? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "grammar": "Syntax is the shape and the order of symbols, grammar included, and the room has all of it. What does the room lack? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "more": "Searle argued the opposite: however many rules, the shapes alone give no meaning. What did the sentence say? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
        },
    )
    quick_syntax
    return (quick_syntax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Can a machine think, understand or be in pain? Every answer leans on an older question: what is a mind at all? Philosophers of mind have given several answers, and each answer says something different about machines. In this lesson, you meet four of them, dualism, behaviorism, the identity theory and functionalism, and one more radical view. You write the functionalist's test as code, apply it to six beings, from a person to an android and a doll, and see which beings each position counts as being in pain.

    **An everyday example.** A heart is whatever pumps the blood around a body. A heart from a donor and an artificial heart of metal and plastic are both hearts in that sense: what makes something a heart is the job it does, not what it is made of. Functionalism says the same of pain and of thought.
    """)
    return


@app.cell(hide_code=True)
def predict_android():
    guess_android = L.guess(
        "android",
        question="An android is built from silicon chips. Damage to its body brings about a state inside it, `S7`, which makes it want the damage to stop, makes it think something is wrong, and makes it say ouch. In your body, damage does the same through a state of your brain. Is the android in pain?",
        options={
            "no": "No: only a living brain can be in pain",
            "right": "It depends on what pain is: some views say yes, others say no",
            "yes": "Yes: it says ouch, and that is all pain is",
            "maybe": "No one can tell, since the android might be pretending, and the only way to know a pain is to feel it yourself",
        },
        reveal="**It depends on what pain is.** Behaviorism looks at what shows, so it says yes. The identity theory says pain is one kind of brain state, so a silicon android has none. Functionalism asks whether `S7` plays the role of pain, and it does: yes. Dualism puts pain in a mind apart from the body, and no description of chips settles whether the android has one.",
    )
    guess_android
    return (guess_android,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Mental states.** Pain, a belief, a wish: philosophers call these mental states. The question of this lesson is what makes a state a pain, or a belief. Here are five answers, each with its main objection.

        **Dualism.** In Ralph Weir's words in the Stanford Encyclopedia of Philosophy, dualism is "the theory that mind and body – or the mental and the physical – are, in some fundamental sense, different kinds of things." René Descartes (1596–1650) held that the mind is a thing that thinks, and the body a thing that takes up space. The hardest question for dualism is how the two act on each other: how can something without a place in space move an arm? Weir calls the problem of mind-body interaction "the leading objection to dualism". For AI, dualism leaves the question open in a strange way: no list of a machine's parts can show whether a mind comes with them.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Behaviorism.** Behaviorism looks only at behavior. In philosophy, logical behaviorism holds that "all statements about mental states and processes are equivalent in meaning to statements about behavioral dispositions": to be in pain is to tend to wince, moan and say ouch. Gilbert Ryle (1900–1976), who in 1949 called Descartes's picture the "official doctrine" and argued against it, is counted among its defenders. In psychology, John Watson (1878–1958) and B. F. Skinner (1904–1990) made behavior the whole object of study. The objection, in George Graham's words: "To be in pain, for example, is not merely to produce appropriate pain behavior under the right environmental circumstances." An actor can show pain without having it, and someone can have pain without showing it. Turing's test, from *Can machines think? Turing's imitation game*, also judges a machine only by what it does.

        **The identity theory.** In 1956 and 1959, U. T. Place and J. J. C. Smart proposed that "states and processes of the mind are identical to states and processes of the brain". Place compared it with "lightning is an electric discharge": not two things that go together, but one thing described in two ways. Pain, then, is one particular kind of brain state; the course calls it `B7`. The objection, in Janet Levin's words: "This thesis seems to entail that no creatures with brains unlike ours can share our sensations, beliefs, and desires". An android, or a being from another planet, could never be in pain. Functionalists call this chauvinism: our kind of brain becomes the measure of every mind.

        **Functionalism.** Functionalism says that what makes something "a thought, desire, pain" or another mental state depends "solely on its function, or the role it plays" (Levin). A role is a place among causes and effects: what brings the state about, and what the state brings about, in other states and in behavior. Levin gives a simple example: pain as "the state that tends to be caused by bodily injury" and that tends "to cause wincing or moaning". Just as "physically disparate entities can all be hearts as long as they function to circulate blood in a living organism", anything that plays the role of pain is pain. The machine-state theories of Hilary Putnam, from 1960 and 1967, compared a mind with "an idealized finite state digital computer".

        **Multiple realizability.** If pain is a role, then pain "can be realized by different types of physical states in different kinds of creatures": it is "multiply realized". Neurons in you, chips in an android, and, in Levin's example, "silicon-based states of hypothetical Martians". That is what makes functionalism matter for AI: if it is right, a computer with the right organization could have a mind. The strong AI that Searle attacked with the Chinese room leans on this idea. Critics of functionalism ask whether a role can capture what pain feels like. They argue that "no such characterizations can capture the phenomenal character" of a mental state, its qualia: what it is like to have it. Two beings could play the same role and feel different things, or one of them could feel nothing at all. These objections come back in *Consciousness and the hard problem*.

        **Eliminativism.** Eliminative materialism, associated with Paul and Patricia Churchland, makes "the radical claim that our ordinary, common-sense understanding of the mind is deeply wrong". Some mental states, such as beliefs and desires, "do not actually exist and have no role to play in a mature science of the mind", just as "We dropped demons from our current ontology". Critics answer that such arguments "cannot outweigh the evidence provided by everyday, ordinary experience of our own minds".

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **dualism** | DOO-uh-liz-um | the view that mind and body are, at bottom, two different kinds of thing | — |
        | **behaviorism** | bih-HAYV-yuh-riz-um | the view that a mental state comes down to behavior, or to a tendency to behave in certain ways; in psychology, the study of behavior alone | `C.behaviorist(being)` |
        | **identity theory** | eye-DEN-tih-tee THEE-uh-ree | the view that each kind of mental state is one kind of brain state | `C.identity(being)` |
        | **functionalism** | FUNK-shuh-nuh-liz-um | the view that a mental state is defined by what it does, by its causes and effects, and not by what it is made of; so in principle a mind could run on silicon as well as on brain cells | `functionalist` |
        | **multiple realizability** | MUL-tih-pul ree-uh-lye-zuh-BIL-ih-tee | the idea that one kind of mental state, such as pain, can be realized in many materials | `materials(beings, role)` |
        """),
        L.watch_out("The course's beings and roles are far simpler than any real theory. Real pain has many more causes and effects, and a functionalist defines each mental state by its place among all the others, which critics call holism. The code shows the shape of each position, not the whole of it."),
        L.watch_out("None of these positions has won. Each has strong objections, and whether a machine could have a mind is still argued about. The code tells you what each position says, not which one is true."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To ask whether a being is in pain, position by position:

    1. Behaviorism: look at what shows. Does the being wince or say ouch?
    2. Identity theory: look inside. Is the state there the brain state `B7`?
    3. Functionalism: look at the role. Is the state brought about by damage, and does it bring about every effect of the role of pain?
    4. Dualism: no description of the parts can answer, since the mind is a different kind of thing.
    5. Compare: which beings does each position count, and why?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.BEINGS` holds six beings. Each is a dictionary: the `"name"`, what it is `"made_of"`, the state `"inside"` it, the `"cause"` that brings that state about, the `"effects"` the state brings about, and what `"shows"` on the outside. The person feels pain; the android does the same with chips; the actor plays pain on a stage; the stoic feels pain and shows nothing; the doll says ouch when you press its button; and the martian, from the course's own story, is made of a gel unlike anything on Earth and flashes blue. `C.behaviorist(being)` is the course's behaviorist test: does the being show a sign of pain? `C.identity(being)` is the identity test: is the state inside `B7`? The cell prints each being with its material and both verdicts. Run the cell.
    """)
    return


@app.cell
def example_beings():
    for being in C.BEINGS:
        print(being["name"], being["made_of"], C.behaviorist(being), C.identity(being))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Behaviorism counts the actor and the doll, and misses the stoic and the martian. The identity theory counts the person and the stoic, and misses the android and the martian, which have no `B7`. In Exercise 1, you write the functionalist's test; in Exercise 2, you list the materials that play the role of pain.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_functionalist():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The functionalist's test

        `functionalist` asks whether the state inside `being` plays `role`. A role is a dictionary with `"cause"`, what brings the state about, and `"effects"`, a list of what the state must bring about. `C.PAIN` is the course's role of pain: caused by `"damage"`, with the effects `"want it to stop"` and `"think something is wrong"`. The first `if` stops with `return False` when the cause differs. The `for` goes through each `effect` of the role, and the second `return False` stops at an effect the being lacks. `return True` says the being has them all. Replace the `...` with the condition for stopping: this `effect` is missing from the effects of the being.

        The check calls `functionalist(ANDROID, PAIN)`, which should give `True`, and `functionalist(ACTOR, PAIN)`, which should give `False`. `ANDROID`, `ACTOR` and `PAIN` are `C.ANDROID`, `C.ACTOR` and `C.PAIN` in the worked example. Then the other beings and other roles. The picture shows the verdicts of the three positions for all six beings, with your `functionalist` in the last column.
        """),
        L.task("Stop with `False` at an effect of the role that the being lacks."),
    ])
    return


@app.cell(hide_code=True)
def exercise_functionalist():
    box_functionalist = L.code_box("functionalist", lines=8)
    box_functionalist
    return (box_functionalist,)


@app.cell(hide_code=True)
def check_functionalist(box_functionalist):
    result_functionalist = L.check("functionalist", box_functionalist.value)
    result_functionalist
    return (result_functionalist,)


@app.cell(hide_code=True)
def hints_functionalist():
    L.hints(
        "functionalist",
        [
            "`effect` is one effect of the role, and `being[\"effects\"]` is the list of what the being's inner state brings about. Which test with `not` and `in`, after `if`, asks whether a value is missing from a list?",
            "Work out the second case by hand: the actor's state is brought about by `\"script\"`, not by `\"damage\"`, so the first `if` already gives `False`. Now take the stoic: are `\"want it to stop\"` and `\"think something is wrong\"` among its effects, though it shows nothing?",
            "`        if ___:`",
        ],
        why="`effect not in being[\"effects\"]` is `True` when the being lacks this effect, and then the state does not play the role. The stoic shows nothing and still plays the role of pain; the doll says ouch and does not.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_materials():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One role, many materials

        `materials(beings, role)` lists the materials of the beings whose inner state plays `role`. `found` starts as an empty list. The `for` goes through each `being` of `beings`, and `stuff` is what it is `"made_of"`. The inner `if stuff not in found:` makes sure each material comes once, and `found.append(stuff)` adds it. `return found` gives the list. The course's `functionalist` is ready in the box. Replace the `...` with the condition for taking the material: the state inside this being plays the role.

        The check calls `materials(BEINGS, PAIN)`, which should give `["neurons", "silicon", "gel"]`, and `materials(BEINGS, OUCH)`, which should give `["neurons", "silicon"]`. `BEINGS` is `C.BEINGS`, and `OUCH` is `C.OUCH`, a role caused by damage with the one effect `"say ouch"`. Then other lists and other roles. The picture shows the role of pain, the six beings and the list your `materials` gives back.
        """),
        L.task("Take the material of each being whose inner state plays the role."),
    ])
    return


@app.cell(hide_code=True)
def exercise_materials():
    box_materials = L.code_box("materials", lines=9)
    box_materials
    return (box_materials,)


@app.cell(hide_code=True)
def check_materials(box_materials):
    result_materials = L.check("materials", box_materials.value)
    result_materials
    return (result_materials,)


@app.cell(hide_code=True)
def hints_materials():
    L.hints(
        "materials",
        [
            "`being` is one of the beings, and `role` is the role to play. Which call of the course's `functionalist`, after `if`, gives `True` when the state inside this being plays the role?",
            "Work out the first case by hand: the person, the android, the stoic and the martian play the role of pain. What are their materials, in order, and each once?",
            "`        if ___:`",
        ],
        why="`functionalist(being, role)` lets in exactly the beings whose inner state plays the role. For pain, that gives neurons, silicon and gel: one role on three materials, multiple realizability in a list.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_position():
    mo.md(r"""
    ### Exercise 3. Which position?

    The positions give different answers about machines. Recognize one when you hear it.
    """)
    return


@app.cell(hide_code=True)
def choice_position_cell():
    choice_position = L.choice(
        "position",
        question="Someone says: \"An AI system can never be in pain. Pain just is one particular process in brains made of neurons, and chips do not have it.\" Which position is that?",
        options={
            "behavior": "Behaviorism",
            "function": "Functionalism",
            "right": "The identity theory",
            "dual": "Dualism, the view that mind and body are two different kinds of thing",
        },
        correct="right",
        why={
            "right": "Right: the identity theory makes pain one kind of brain state, so a being without that state has no pain, however it behaves. Functionalists answer that this makes our kind of brain the measure of every mind.",
            "behavior": "Behaviorism looks only at what shows, and an AI system can say ouch. Which position ties pain to the brain itself?",
            "function": "Functionalism says that pain is whatever plays the role of pain, in chips as well. Which position ties pain to one kind of brain state?",
            "dual": "Dualism puts the mind apart from the body, and so apart from the brain too. Which position says pain is a process in the brain?",
        },
    )
    choice_position
    return (choice_position,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en), Searle argued that running the right program is not enough for understanding. Strong AI, the claim Searle attacked, leans on functionalism: if a mind is what it does, the right program on any hardware would be one. Your `functionalist` and `materials` made that idea concrete: one role, played on neurons, on silicon and on gel. In *Consciousness and the hard problem*, you ask whether a role can ever capture what pain feels like.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_position, result_functionalist, result_materials):
    L.wrap_up(result_functionalist, result_materials, choice_position)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
