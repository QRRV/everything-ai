# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-physical-symbol-systems. Route: course/route/lessen/mens.yaml. Checks, the thoughts and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-physical-symbol-systems", "en")
    C = L.checks   # the thoughts, the rules, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_intent():
    quick_intent = L.choice(
        "quick-intent",
        question="In philosophy, what does intentionality mean?",
        options={
            "plan": "Doing something on purpose, with a plan",
            "right": "The aboutness of thoughts: a thought is about something",
            "aware": "Being aware of yourself, of your feelings and of everything that goes on inside your head",
            "rule": "Following a rule",
        },
        correct="right",
        why={
            "right": "Right: intentionality means aboutness, not intending. In this lesson, you meet a bold idea of how a physical thing could have thoughts about anything at all: by building structures of symbols.",
            "plan": "That is intending, and the philosophers' word means something else. What does a thought about Paris have? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "aware": "That is closer to consciousness. What does a thought about rain have, whether or not anyone is aware of it? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "rule": "A thermostat follows a rule as well, and the philosophers' word is about something else. What does a thought about Paris have? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
        },
    )
    quick_intent
    return (quick_intent,)


@app.cell(hide_code=True)
def quick_check_wire():
    quick_wire = L.choice(
        "quick-wire",
        question="A thermostat with a loose wire keeps the heating off, however cold the room gets. Which stance explains that?",
        options={
            "intent": "The intentional stance: it wants a cold room",
            "design": "The design stance: it was built to do that",
            "right": "The physical stance: look for the loose wire",
            "none": "No stance at all: a broken system cannot be explained, however much you know about it",
        },
        correct="right",
        why={
            "right": "Right: no belief or desire explains a loose wire, and the thermostat was not designed to do this either. In this lesson, the question goes one level deeper: is a mind perhaps a machine that works with symbols?",
            "intent": "Ascribing a wish for a cold room predicts nothing else the thermostat does. Which stance looks at what it is made of? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "design": "The thermostat was built to switch the heating on when the room is cold, so the design stance predicts the opposite. Which stance looks at what it is made of? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
            "none": "One stance does explain it. Which stance looks at what the thermostat is made of? See [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en).",
        },
    )
    quick_wire
    return (quick_wire,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A calculator does not know what numbers are, and still adds them correctly. It changes patterns of symbols by fixed rules, and the right answer comes out. Could thinking work the same way? In 1976, Allen Newell and Herbert Simon gave a bold answer: a machine that builds and changes structures of symbols has the means for general intelligent action. In this lesson, you meet their physical symbol system hypothesis, computationalism, the view that thinking is computing, and Jerry Fodor's language of thought: a language in your head in which thoughts are sentences. You write two functions: one that rewrites a thought symbol by symbol, by rules, and one that builds every possible thought from a few symbols.

    **An everyday example.** A recipe card says: replace butter with oil, and sugar with honey. You can follow it without tasting anything, by swapping words. If the card is good, the cake works. Newell and Simon held that a machine made of steps like these, big enough and well organized, can act intelligently.
    """)
    return


@app.cell(hide_code=True)
def predict_productive():
    guess_productive = L.guess(
        "productive",
        question="A small language of thought has 1,000 names and the relation LOVES. How many different thoughts A LOVES B can it build, with A and B two different names?",
        options={
            "thousand": "1,000, one for each name",
            "two": "2,000, as each name can love or be loved",
            "right": "999,000, almost a million",
            "infinite": "Infinitely many, since a sentence can always be made longer",
        },
        reveal="**999,000.** Each of the 1,000 names can come first, and each of the other 999 second: 1,000 × 999 = 999,000. A small vocabulary with a grammar builds an enormous number of thoughts, including thoughts nobody had before. And whoever can think ADA LOVES BO can think BO LOVES ADA, from the same symbols in another order. Supporters of a language of thought see in this a sign that thoughts are built like sentences.",
    )
    guess_productive
    return (guess_productive,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Symbols.** Allen Newell and Herbert Simon gave the 1975 ACM Turing Award lecture, and its text appeared in 1976: "Computer Science as Empirical Inquiry: Symbols and Search". "A physical symbol system consists of a set of entities, called symbols, which are physical patterns", they wrote. Physical means real: ink on paper, holes in a card, voltages in a chip. Symbols combine into expressions, which Newell and Simon also call "symbol structures", such as the three symbols ADA LOVES BO in a row. And the system has "processes of creation, modification, reproduction and destruction": it makes new expressions, changes them, copies them and removes them. A computer running a program is such a system, and so, on paper, is a person following written rules.

        **The hypothesis.** The central claim: "A physical symbol system has the necessary and sufficient means for general intelligent action." Necessary means that "any system that exhibits general intelligence will prove upon analysis to be a physical symbol system." Sufficient means that "any physical symbol system of sufficient size can be organized further to exhibit general intelligence." So if the hypothesis is true, every intelligent being, a person included, is a symbol system at some level, and a big enough computer can in principle be made intelligent. Action here means acting in general, such as solving a problem or answering a question; reinforcement learning, a later part of the course, uses the same word for one choice of an agent. Newell and Simon stressed: "This is an empirical hypothesis." And: "The hypothesis is an empirical generalization and not a theorem." Evidence about the world decides it, not a proof.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Computationalism.** The hypothesis belongs to a wider view. "Advances in computing raise the prospect that the mind itself is a computational system", writes Michael Rescorla in the Stanford Encyclopedia of Philosophy. This view is called the computational theory of mind, CTM for short, and "Computationalists are researchers who endorse CTM, at least as applied to certain important mental processes." Rescorla calls the classic version CCTM. It compares the mind with a **Turing machine**: "an abstract model of an idealized computing device with unlimited time and storage space at its disposal", which reads and writes symbols on a tape by fixed rules. "CCTM holds that the mind literally is a computing system." Literally: not as a metaphor. Thinking would be computing in the same sense in which your Python code computes.

        **The language of thought.** If thinking is computing with symbols, what are the symbols of thought? "The language of thought hypothesis (LOTH) proposes that thinking occurs in a mental language", Rescorla writes in another entry. "Often called Mentalese, the mental language resembles spoken language in several key respects": it has words, and the words combine into sentences. "The watershed was publication of Jerry Fodor's The Language of Thought (1975)." As in English, "complex linguistic expressions are built from simpler linguistic expressions": from the words for whale and mammal, you build the thought that whales are mammals. A thought, on this view, is a sentence in Mentalese, and thinking is computing with such sentences.

        **Few symbols, many thoughts.** The course writes thoughts as lists of symbols in capitals, such as `["ADA", "LOVES", "BO"]`. A grammar that puts a name, a relation and another name in a row turns a few symbols into many thoughts: 1,000 names and one relation give 999,000. And whoever can build ADA LOVES BO can build BO LOVES ADA, from the same symbols in another order. Supporters of a language of thought see in such patterns a sign that thoughts are built like sentences: it would be strange for a mind to be able to think the one and not the other.

        **Doubts.** Not everyone agrees. In *Neural networks come back: Hopfield, PDP and the prizes decades later*, you met networks of simple units that learn from examples, with no rules written by hand; connectionists think that much of thinking works like that, in patterns of activity rather than in sentences. In *The Chinese Room: strong and weak AI*, Searle argued that running a program, however good, is not enough for understanding. And look at what your `rewrite` is about to do: it swaps names, translates into English and puts in a made-up symbol, all without knowing what any symbol means.

        **And AI?** Classic AI programs, such as the expert systems of the 1980s, were designed this way: as physical symbol systems, with symbols and rules that people wrote. A modern chatbot computes as well, but with long lists of numbers that it learned from data, not with symbols a programmer chose. Does such a system contain something like a language of thought, or does it show that intelligence needs none? That is still debated.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **physical symbol system** | FIZ-ih-kul SIM-bul SIS-tum | for Newell and Simon, a set of symbols, which are physical patterns, with processes that create, copy, modify and destroy expressions built from them | `rewrite` |
        | **physical symbol system hypothesis** | FIZ-ih-kul SIM-bul SIS-tum hy-POTH-uh-sis | the claim by Allen Newell and Herbert Simon (1976) that a system that manipulates symbols by rules has everything needed for general intelligent action, and that every intelligent system is such a system | — |
        | **computationalism** | KOM-pyoo-TAY-shuh-nuh-liz-um | the view that thinking is a kind of computation, so that a mind is like software running on the brain | — |
        | **language of thought** | LANG-gwij uv THAWT | the hypothesis that thinking happens in a mental language, Mentalese, whose sentences are built from words, as in Jerry Fodor's book of 1975 | `thoughts` |
        """),
        L.watch_out("The course writes its symbols in capitals so that you can read them, but the system does not read them as words. To your `rewrite`, `\"LOVES\"` and `\"BLORKS\"` are equally good: patterns to compare and copy."),
        L.watch_out("The physical symbol system hypothesis is a claim, not a result: Newell and Simon called it empirical, so evidence decides it. Classic AI programs worked with symbols; that does not show that minds do."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To look at a system as a physical symbol system:

    1. Find its symbols: the patterns it works with, such as words, numbers or voltages.
    2. Find its expressions: how symbols combine into a whole, such as ADA LOVES BO.
    3. Find its processes: how it creates, copies, modifies and destroys expressions, by rules.
    4. Check that the processes look only at the shape of the symbols, not at what they mean.
    5. Ask what the hypothesis claims: that such a system, big enough and well organized, can act intelligently, and that every intelligent system is such a system at some level.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.THOUGHT` is a thought in the course's small language of thought: a list of three symbols, `["ADA", "LOVES", "BO"]`. `C.THOUGHT[:]` makes a copy, a new list with the same symbols, and `thought[1] = "HELPS"` modifies the copy at index 1. The two `print` lines show the original and the copy, and `" ".join(thought)` writes the copy as one text. Run the cell.
    """)
    return


@app.cell
def example_copy():
    thought = C.THOUGHT[:]
    thought[1] = "HELPS"
    print(C.THOUGHT)
    print(thought)
    print(" ".join(thought))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The original still says `LOVES`: the copy changed, and the original did not. Copying and modifying are two of Newell and Simon's four processes. In Exercise 1, your `rewrite` makes a modified copy of a whole thought by rules; in Exercise 2, your `thoughts` creates every thought that a few symbols allow.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rewrite():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Rewrite a thought by rules

        `rewrite(expression, rules)` gives a new expression: a copy of `expression` in which each symbol that has a rule is replaced by what the rule says. `rules` is a dictionary: each key is a symbol, and its value the symbol it becomes. `new` starts as an empty list. The `for` goes through each `symbol` of the `expression`; `if symbol in rules` checks whether the symbol has a rule, and otherwise `new.append(symbol)` adds the `symbol` itself. `return new` gives the new expression. Replace the `...` with what goes in for a symbol that has a rule: what the rule says for this `symbol`.

        The check calls `rewrite(THOUGHT, SWAP)`, which should give `["BO", "LOVES", "ADA"]`, and `rewrite(THOUGHT, ENGLISH)`, which should give `["Ada", "loves", "Bo"]`. `THOUGHT`, `SWAP` and `ENGLISH` are `C.THOUGHT`, `C.SWAP` and `C.ENGLISH`. Then other expressions and other rules, among them an empty expression and an empty dictionary of rules. The picture shows the thought with three sets of rules, and what your `rewrite` gives for each.
        """),
        L.task("Add, for a symbol with a rule, what the rule says."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rewrite():
    box_rewrite = L.code_box("rewrite", lines=9)
    box_rewrite
    return (box_rewrite,)


@app.cell(hide_code=True)
def check_rewrite(box_rewrite):
    result_rewrite = L.check("rewrite", box_rewrite.value)
    result_rewrite
    return (result_rewrite,)


@app.cell(hide_code=True)
def hints_rewrite():
    L.hints(
        "rewrite",
        [
            "`rules` is a dictionary from each symbol to its new symbol, and `symbol` is the symbol the `for` is at. How do you get the value of a key from a dictionary? `new.append` adds that value to `new`.",
            "Work out the first case by hand: in `SWAP`, the rule for `\"ADA\"` is `\"BO\"`, and `\"LOVES\"` has no rule. What should `new` get for `\"ADA\"`, for `\"LOVES\"` and for `\"BO\"`?",
            "`            new.append(___)`",
        ],
        why="`rules[symbol]` is the value of the key `symbol`: the symbol this one becomes. Nothing in `rewrite` looks at what a symbol means: it swaps names, translates into English and puts in BLORKS just as easily. Newell and Simon called this a process of modification, one of the four processes of a physical symbol system.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thoughts():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Many thoughts from a few symbols

        `thoughts(names, relations)` builds every thought of the form A R B: a name, a relation and another name. `made` starts as an empty list. Three `for` loops go through each `a` in `names`, each `r` in `relations` and each `b` in `names`, and `if a != b` skips a thought such as ADA LOVES ADA, in which a name meets itself. `made.append` adds a thought to `made`, and `return made` gives the list. Replace the `...` with the thought as one text: the first name, the relation and the second name, with a space between them. An f-string from [Text: strings](/course/open/py-strings?lang=en) does that.

        The check calls `thoughts(NAMES, RELATIONS)`, which should give `["ADA LOVES BO", "ADA HELPS BO", "BO LOVES ADA", "BO HELPS ADA"]`, and `thoughts(["ADA", "BO", "CY"], ["SEES"])`, which should give six thoughts. `NAMES` and `RELATIONS` are `C.NAMES` and `C.RELATIONS`. Then other lists, empty ones too, and a list with a single name. The picture shows, as a grid, the thoughts your `thoughts` builds from four names.
        """),
        L.task("Add each thought as one text: name, relation, name."),
    ])
    return


@app.cell(hide_code=True)
def exercise_thoughts():
    box_thoughts = L.code_box("thoughts", lines=9)
    box_thoughts
    return (box_thoughts,)


@app.cell(hide_code=True)
def check_thoughts(box_thoughts):
    result_thoughts = L.check("thoughts", box_thoughts.value)
    result_thoughts
    return (result_thoughts,)


@app.cell(hide_code=True)
def hints_thoughts():
    L.hints(
        "thoughts",
        [
            "`made.append` adds one text to `made`. An f-string, such as `f\"Hello {name}\"`, fills in the value of each name between braces. Which three names go between braces, and what goes between them?",
            "Work out the first case by hand: with `NAMES` and `RELATIONS`, the first thought is `\"ADA LOVES BO\"`. Which thoughts follow, and why is `\"ADA LOVES ADA\"` not among them?",
            "`                    made.append(___)`",
        ],
        why="`f\"{a} {r} {b}\"` fills in the first name, the relation and the second name, with a space between them. Three `for` loops and one `if` build every combination: from 1,000 names, 999,000 thoughts for each relation. That is the sense in which a language of thought is productive: few words, many thoughts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_brain():
    mo.md(r"""
    ### Exercise 3. And your brain?

    What would the hypothesis say about people? Use its necessary half.
    """)
    return


@app.cell(hide_code=True)
def choice_brain_cell():
    choice_brain = L.choice(
        "brain",
        question="Suppose the physical symbol system hypothesis is true. What follows for a human brain?",
        options={
            "nothing": "Nothing: the hypothesis is only about computers",
            "right": "At some level of description, the brain is a physical symbol system too",
            "words": "People think in English or Dutch words, one word after another",
            "proof": "That brains are proven to be computers: Newell and Simon derived the hypothesis as a mathematical theorem",
        },
        correct="right",
        why={
            "right": "Right: by the necessary half, any system that exhibits general intelligence will prove upon analysis to be a physical symbol system, and people exhibit general intelligence. So a brain would be one at some level, as a computer is one above the level of its currents. Newell and Simon left it to evidence whether the hypothesis is true.",
            "nothing": "The hypothesis is about any system that exhibits general intelligence, not only about computers. Does a person exhibit general intelligence?",
            "words": "A language of thought, if there is one, is Mentalese, not English or Dutch, and nothing says that you can watch its sentences go by. What does the necessary half say about every intelligent system?",
            "proof": "Newell and Simon called it an empirical generalization and not a theorem: evidence decides it, not a proof. What would follow if it were true?",
        },
    )
    choice_brain
    return (choice_brain,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Ascribing a mind: intentionality and the intentional stance](/course/open/phil-intentional-stance?lang=en), you predicted systems from the beliefs and desires you ascribed to them, and left open whether anything inside really believes. Newell and Simon offered an answer to what could be inside: symbols, and processes that work on them. Your `rewrite` changed thoughts by rules without looking at meaning, and your `thoughts` built every thought from a few symbols, with an f-string from [Text: strings](/course/open/py-strings?lang=en). Whether minds work this way is an empirical question, and still open. In *Narrow, general, super: what AGI means and how you would test it*, you look at what general intelligence would mean for a machine.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_brain, result_rewrite, result_thoughts):
    L.wrap_up(result_rewrite, result_thoughts, choice_brain)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
