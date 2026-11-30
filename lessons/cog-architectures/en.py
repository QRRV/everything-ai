# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-architectures. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-architectures", "en")
    C = L.checks   # the made-up rules for tea, fits, choose and fire, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Thinking with body and world: 4E cognition](/course/open/cog-4e-cognition?lang=en) and [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_walker():
    quick_walker = L.choice(
        "quick-walker",
        question="A walker without a motor goes down a slope on gravity and the swing of its legs alone. What is this an example of?",
        options={
            "tom": "Theory of mind",
            "extended": "The extended mind, since the slope outside the walker does part of the thinking",
            "right": "Morphological computation",
            "cost": "A high cost of transport",
        },
        correct="right",
        why={
            "right": "Right: the shape of the legs and gravity do what a controller would otherwise compute. In this lesson, the question is how the parts of a mind work together.",
            "tom": "Theory of mind is about knowing what others believe, and the walker believes nothing at all. What does the work of a controller here? See [Thinking with body and world: 4E cognition](/course/open/cog-4e-cognition?lang=en).",
            "extended": "The extended mind is about things such as a notebook that play the role of memory; the slope only carries the walker. What does the work of a controller here? See [Thinking with body and world: 4E cognition](/course/open/cog-4e-cognition?lang=en).",
            "cost": "Such walkers have a low cost of transport, about 0.20, like people. What does the work of a controller here? See [Thinking with body and world: 4E cognition](/course/open/cog-4e-cognition?lang=en).",
        },
    )
    quick_walker
    return (quick_walker,)


@app.cell(hide_code=True)
def quick_check_phone():
    quick_phone = L.choice(
        "quick-phone",
        question="You hold a phone number in your head while you type it, and a minute later it is gone. Which memory held it?",
        options={
            "episodic": "Episodic memory",
            "right": "Working memory",
            "semantic": "Semantic memory, since a phone number is a fact you know",
            "priming": "Priming",
        },
        correct="right",
        why={
            "right": "Right: working memory holds a few items while you use them. In this lesson, working memory is where the rules of a mind look.",
            "episodic": "Episodic memory keeps events you lived through, with when and where, for a long time. Which memory holds a few items only while you use them? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
            "semantic": "Semantic memory keeps facts for a long time, and this number was gone a minute later. Which memory holds a few items while you use them? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
            "priming": "Priming makes a word you saw a moment ago a little faster to recognize, without your noticing; it does not hold a number you type. Which memory does? See [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en).",
        },
    )
    quick_phone
    return (quick_phone,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Psychology often tests one small question at a time: how many items fit in working memory, or which of two answers people pick. Allen Newell warned that such answers do not add up to a mind, and asked for one theory of the whole mind, built as a program that does many tasks with the same parts. In this lesson, you see such cognitive architectures, Soar and ACT-R, which run production rules on a working memory; the Common Model of Cognition, which sums up what they share; and the society of mind of Marvin Minsky, which sees a mind as many small agents. With Python, you write the two halves of a production system: whether a rule fits what is in working memory, and which of the rules that fit may fire.

    **An everyday example.** You make tea without a plan on paper. You see an empty kettle, so you fill it; you see a full kettle, so you switch it on. Each step is a small if-then, set off by what is in front of you right now. When two steps could both come next, such as getting a cup or filling the kettle, what decides which one you do first?
    """)
    return


@app.cell(hide_code=True)
def predict_firing():
    guess_firing = L.guess(
        "firing",
        question="In ACT-R, several rules can fit what is in working memory at the same moment. How many of them fire at that moment? Answer before you read on.",
        options={
            "all": "All the rules that fit, at the same time",
            "none": "None, until only one rule fits",
            "right": "One",
            "span": "About four to seven, as many as working memory holds",
        },
        reveal="**One.** On English Wikipedia: \"At each moment, an internal pattern matcher searches for a production that matches the current state of the buffers.\" \"Only one such production can be executed at a given moment.\" A production is a production rule, and the buffers hold what the rules can see right now, like a working memory.",
    )
    guess_firing
    return (guess_firing,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Twenty questions.** In 1973, the computer scientist Allen Newell of Carnegie Mellon University commented on the papers of a symposium on visual information processing. Newell's diagnosis: "Science advances by playing twenty questions with nature." Each experiment asks nature one small either-or question, such as whether a process runs one step at a time or all at once. "Unfortunately, the questions never seem to be really answered, the strategy does not seem to work." Newell's advice was to build complete models of how a person does a task, and for that, one kind of model stood out: "At the moment I know of only one model of the human control processes, that of production systems". The title of the paper sums it up: *You can't play 20 questions with nature and win*.

        **One theory, built as a program.** In 1990, Newell's book *Unified Theories of Cognition* asked cognitive science for theories that cover the whole mind, and in a summary of the book (1992), Newell made the case with one example: Soar, a cognitive architecture that runs as software. A **cognitive architecture** is a fixed design for a whole mind in software, with parts such as memories, a way to choose what to do next and a way to learn, meant to model many different tasks with the same parts. In the words of John Laird (2022), one of the makers of Soar, such an architecture "attempts to embody a unified theory of cognition."

        **Production rules.** Soar and ACT-R, both from Carnegie Mellon University, are in Laird's words "the two oldest and most widely used cognitive architectures". Soar was "originally created by John Laird, Allen Newell, and Paul Rosenbloom" and began in 1983 as Laird's thesis; ACT-R was developed mainly by John Anderson and Christian Lebiere. Both keep a working memory: the facts the rules can see right now, as in [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en). And both keep their skills in procedural memory: "The knowledge in procedural memory is represented as if-then rules (sets of conditions and actions)," says English Wikipedia about Soar. Such a rule is a **production rule**. A rule fits when all its conditions are in working memory; when it fires, it takes facts out of working memory or puts new facts in, and the next cycle looks again. In Exercise 1, you write the test whether a rule fits.

        **One rule at a time.** Often, more than one rule fits. On English Wikipedia, "in ACT-R, cognition unfolds as a succession of production firings": one rule at each moment, chosen with numbers that each rule carries. In Soar, "all rules that match, fire in parallel", but those rules only propose and weigh steps, and "only a single operator can be selected at each step". When Soar cannot decide, it is stuck at an impasse; it then works out the choice, and learns a new rule from how it did. One step at a time is how a person works as well: the order in which the rules fire is the model of the order of a person's steps, and a model built in such an architecture can be held up against what people do, step by step. In Exercise 2, you write the choice: the rule with the highest score.

        **What they share.** The Common Model of Cognition "began as an initial consensus at the 2013 AAAI Fall Symposium on Integrated Cognition". In 2017, John Laird, Christian Lebiere and Paul Rosenbloom wrote it up in *AI Magazine* as *A Standard Model of the Mind*: a "synthesis across three existing cognitive architectures: ACT-R, Sigma, and Soar" that "spans key aspects of structure and processing, memory and content, learning, and perception and motor". Its parts are the ones Soar and ACT-R share: a working memory, a memory of rules, a memory of facts, and perception and motor, which connect the mind to the world. The name changed later, to the Common Model of Cognition, "a change of name that was itself driven by a community consensus".

        **A society of mind.** Marvin Minsky took another road. Minsky's book *The Society of Mind* (1986), 270 short essays in 30 chapters, describes a mind "as a vast society of individually simple processes known as agents". Each agent does one small thing, and no agent is intelligent on its own: intelligence comes from many different agents working together. In Minsky's words: "The power of intelligence stems from our vast diversity, not from any single, perfect principle." Where Newell looks for one design with the same parts for every task, Minsky expects many different parts. In Exercise 3, you place a system between the two.

        **And AI?** The word agent is back in AI, for a program around a language model that takes steps on its own, and such an agent can do far more than one of Minsky's agents. In [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en), you met *Cognitive Architectures for Language Agents*: its title borrows the words of this lesson, and it gives such agents a working memory and long-term memories, as Soar and ACT-R have. The questions are the old ones: what goes in working memory, which memories last, and what decides the next step.

        The picture shows the three ideas side by side:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Left: a production system, in which rules that fit working memory are found, one of them is chosen, and its firing changes working memory. Middle: the parts of the Common Model, with working memory in the middle. Right: a society of small agents, each joined to a few others.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **cognitive architecture** | kog-NIH-tiv AR-kih-tek-chur | a fixed design for a whole mind in software, with parts such as memories, a way to choose what to do next and a way to learn, meant to model many different tasks with the same parts | — |
        | **production rule** | pruh-DUK-shun ROOL | an if-then rule in a rule-based system or a cognitive architecture: when all its conditions are in working memory, the rule can fire, and its then part changes what working memory holds | `fits(conditions, memory)` |
        | **Society of Mind** | suh-SY-ih-tee uv MYND | the theory of Marvin Minsky (1986) that a mind is made of many simple processes, called agents: no agent is intelligent on its own, but together the agents produce intelligence | — |
        """),
        L.watch_out("The rules for tea in this lesson are made up, and far simpler than the rules of Soar or ACT-R: a real model has many more rules, conditions with variables, and ways to learn."),
        L.watch_out("Working memory here is the working memory of a cognitive architecture: the facts the rules can see. It is not the memory of a computer, and only a simple model of the working memory of psychology."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    One cycle of a production system:

    1. Look at each rule: it fits when every one of its conditions is in working memory.
    2. Of the rules that fit, choose one: the rule with the highest score, and on a tie, the first in the list.
    3. Fire the chosen rule: take the facts of its remove part out of working memory, and put the facts of its add part in.
    4. Start the next cycle, and stop when no rule fits.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 1 for the rule `fill kettle`, whose conditions are `"want tea"` and `"kettle empty"`. Working memory is a list of facts, each a string, and `in` asks whether a value is in a list. Run the cell.
    """)
    return


@app.cell
def example_kettle():
    memory = ["want tea", "kettle empty", "cup in cupboard"]
    for condition in ["want tea", "kettle empty"]:
        print(condition, condition in memory)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Both conditions are in working memory, `True` twice, so `fill kettle` fits. For `boil water`, whose one condition is `"kettle full"`, the answer is `False`: the kettle is still empty. In Exercise 1, you write this test for any rule; in Exercise 2, you choose among the rules that fit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fits():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Does the rule fit?

        `fits(conditions, memory)` gets the conditions of a rule, `conditions`, a list of facts, and working memory, `memory`, also a list of facts. The loop `for condition in conditions` goes through the conditions one by one; `return False` says the rule does not fit, and `return True` at the end says that it does. Replace the `...` with the test for a condition that is missing from working memory.

        The check calls `fits(["want tea", "kettle empty"], ["want tea", "kettle empty", "cup in cupboard"])`, which should give `True`. Then `fits(["kettle full"], ["want tea", "kettle empty", "cup in cupboard"])`, which should give `False`, and `fits(["water hot", "cup on table"], ["cup on table", "water hot", "want tea"])`, which should give `True`, since the order of the facts does not matter. Then other rules and other working memories.
        """),
        L.task("Write the test for a condition that is missing from working memory."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fits():
    box_fits = L.code_box("fits", lines=6)
    box_fits
    return (box_fits,)


@app.cell(hide_code=True)
def check_fits(box_fits):
    result_fits = L.check("fits", box_fits.value)
    result_fits
    return (result_fits,)


@app.cell(hide_code=True)
def hints_fits():
    L.hints(
        "fits",
        [
            "`condition` is the condition the loop is at, and `memory` is the list of facts in working memory. `not in` asks whether a value is missing from a list: the test is whether `condition` is missing from `memory`.",
            "Check by hand with `fits([\"kettle full\"], [\"want tea\", \"kettle empty\", \"cup in cupboard\"])`: the one condition, `\"kettle full\"`, is none of the three facts, so the function should stop at once with `False`. The check expects `False`.",
            "`        if ___:`",
        ],
        why="`condition not in memory` is true for a condition that working memory lacks: one missing condition is enough for `return False`, and only a rule whose conditions are all there reaches `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which rule may fire?

        `choose(fitting, scores)` gets the names of the rules that fit, `fitting`, a list of strings, and a dictionary `scores` with the score of each rule, a whole number from 1 up. `best = "none"` and `top = 0` hold the best rule so far and its score; the loop `for name in fitting` goes through the rules in order, and when the test is true, `best = name` and `top = scores[name]` keep this rule. `return best` gives the name of the chosen rule, or `"none"` when no rule fits. Replace the `...` with the test for a rule whose score beats the best so far. On a tie, the first rule in the list should win.

        The check calls `choose(["fill kettle", "get cup"], {"fill kettle": 2, "get cup": 1})`, which should give `"fill kettle"`. Then `choose(["get cup", "pour tea"], {"get cup": 1, "pour tea": 3})`, which should give `"pour tea"`, and `choose([], {"pour tea": 3})`, which should give `"none"`, since no rule fits. Then other rules and other scores.
        """),
        L.task("Write the test for a rule whose score beats the best so far."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=9)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "`name` is the rule the loop is at, `scores[name]` its score, and `top` the highest score so far. `>` asks whether one number is larger than another: the test is whether the score of `name` is larger than `top`. A rule with the same score as the best so far is then not larger, so the first one stays.",
            "Check by hand with `choose([\"fill kettle\", \"get cup\"], {\"fill kettle\": 2, \"get cup\": 1})`: 2 is larger than 0, so `fill kettle` becomes the best, and `top` becomes 2; 1 is not larger than 2, so `get cup` does not. The check expects `\"fill kettle\"`.",
            "`        if ___:`",
        ],
        why="`scores[name] > top` is true only for a rule that beats every rule before it: the loop keeps the rule with the highest score, and on a tie the first one, which is how this production system chooses which rule may fire.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. One design or many agents?

    Use what you know about Newell and Minsky.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="A team builds an assistant from many small programs: one finds dates in a text, one checks spelling, one picks a polite reply. None of them could hold a conversation on its own, but together they can. Which idea from this lesson is this closest to?",
        options={
            "unified": "A unified theory of cognition, since one assistant now covers many tasks",
            "right": "Minsky's society of mind",
            "rule": "One production rule",
            "common": "The Common Model of Cognition",
        },
        correct="right",
        why={
            "right": "Right: many small parts, none of them intelligent alone, and together they do what none of them can. What would Newell look for instead?",
            "unified": "Newell's unified theory uses one design with the same parts for every task, not a crowd of different programs. Which idea sees a mind as many simple parts?",
            "rule": "A production rule is one if-then step inside an architecture; here, whole programs work together. Which idea sees a mind as many simple parts?",
            "common": "The Common Model sums up the shared parts of architectures such as Soar and ACT-R: memories, perception and motor. Which idea sees a mind as many small agents?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Thinking with body and world: 4E cognition](/course/open/cog-4e-cognition?lang=en), the mind reached out into the body and the world; a cognitive architecture has perception and motor as well, but puts the deciding in rules on a working memory. In [Memory systems: from a moment to a lifetime](/course/open/cog-memory-systems?lang=en), you met working memory and procedural memory; here, they are the two halves of a production system: the facts the rules can see, and skills written as rules. In *Neurons, synapses and brain areas*, you go one level down, to the cells a brain is made of.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_choose, result_fits):
    L.wrap_up(result_fits, result_choose, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
