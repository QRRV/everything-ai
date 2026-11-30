# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-do-llms-understand. Route: course/route/lessen/mens.yaml. Checks, the octopus and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-do-llms-understand", "en")
    C = L.checks   # the course's octopus, the exchanges it overheard and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    One question about [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en), and one about [A language model predicts the next token](/course/open/lm-what-is-a-language-model?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grounding():
    quick_grounding = L.choice(
        "quick-grounding",
        question="In the course's dictionary of 15 words, every word was defined by other words. What made it possible to learn all 15 from the definitions?",
        options={
            "nothing": "Nothing more: following the definitions was enough",
            "right": "Five seen words, one in each loop of definitions",
            "all": "Seeing all 15 words",
            "longer": "Longer definitions, with more words in each, so that every trip through the dictionary would end at a word that explains itself",
        },
        correct="right",
        why={
            "right": "Right: five seen words, one in each of the five loops, were enough for all 15. A language model that learns from text alone has no seen words at all: every token is tied only to other tokens.",
            "nothing": "Every trip through the definitions went round in a loop, from one word to the next. What had to come from outside the dictionary? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
            "all": "Far fewer seen words were enough, once the definitions did the rest. How many, and where in the dictionary? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
            "longer": "Longer definitions are still words defined by words, and the trips still go round. What broke the loops? See [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en).",
        },
    )
    quick_grounding
    return (quick_grounding,)


@app.cell(hide_code=True)
def quick_check_lm():
    quick_lm = L.choice(
        "quick-lm",
        question="What does a language model give back for the text so far?",
        options={
            "one": "Only the one token that comes next",
            "meaning": "What the text means, as a list of facts about the world",
            "right": "A probability for every possible next token, which together add up to 1",
            "copy": "The rest of the text, copied word for word from its training data, since a language model stores every text it was trained on and looks it up",
        },
        correct="right",
        why={
            "right": "Right: P(next token | text so far), learned from text alone. In Bender and Koller's words, that is form: nothing in the training data ties the tokens to what they are about.",
            "one": "A language model gives more than one token: a number for each possible next token. What do those numbers add up to? See [A language model predicts the next token](/course/open/lm-what-is-a-language-model?lang=en).",
            "meaning": "The course's model counted which character came after the last three; no facts came into it. What did it give back? See [A language model predicts the next token](/course/open/lm-what-is-a-language-model?lang=en).",
            "copy": "The course's model gave a probability for every next character, also after texts it never saw. What does a language model give back? See [A language model predicts the next token](/course/open/lm-what-is-a-language-model?lang=en).",
        },
    )
    quick_lm
    return (quick_lm,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Language models write fluent text: they answer questions, summarize and chat. Does that mean they understand what they write? In 2020 and 2021, Emily Bender, a linguist at the University of Washington, and colleagues argued that they do not, with two pictures that stuck: an octopus and a stochastic parrot. Others point to what models can do. In this lesson, you build a small octopus that answers messages it has never seen with replies it once overheard, and find where that works and where it breaks.

    **An everyday example.** You can learn last year's exam answers by heart. When this year's questions use the same words, you score. When a question uses the same words to ask something new, your answer still sounds right, and it is wrong.
    """)
    return


@app.cell(hide_code=True)
def predict_bear():
    guess_bear = L.guess(
        "bear",
        question="O has overheard six exchanges between A and B. In one, A wrote `i built a new hut` and B replied `Cool idea, great job!`. O answers a new message with B's reply to the overheard message that shares the most words with it. A writes `help a bear is coming what do i do`. What does O answer?",
        options={
            "silent": "Nothing, since O never overheard the word `bear`",
            "help": "Advice about the bear, since O predicts what B would say",
            "right": "`Cool idea, great job!`: the hut message shares two words, `a` and `i`",
            "fish": "`Here too, a good day to fish.`, B's reply about the calm sea, since that message shares `is` and comes before the hut message in what O overheard",
        },
        reveal="**`Cool idea, great job!`** The bear message shares two words with `i built a new hut`: `a` and `i`. Every other overheard message shares one word or none. O cheers at a bear, since the small words match; what the words are about never comes into it.",
    )
    guess_bear
    return (guess_bear,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Form and meaning.** In 2020, Emily Bender and Alexander Koller drew a line between two things. "We take form to be any observable realization of language": marks on a page, sounds, the bytes of a text. "We take meaning to be the relation between the form and something external to language." A language model learns from form alone, and their claim was that "a system trained only on form has a priori no way to learn meaning".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The octopus test.** Bender and Koller made the point with a story. A and B, both fluent speakers of English, are stranded on two uninhabited islands, and they talk through an underwater cable. O is "a hyper-intelligent deep-sea octopus who is unable to visit or observe the two islands". O taps the cable, listens for a long time, and "learns to predict with great accuracy how B will respond". Then O cuts the cable and answers A as if it were B. For small talk, that works: "It is sufficient to produce text that is internally coherent." Then A builds a catapult from rope and coconuts and asks for advice. O "does not know what words such as rope and coconut refer to", and answers "Cool idea, great job!" A is pleased, "but only because A does all the work in attributing meaning to O's response." Finally, an angry bear comes after A, who asks for help: "It is at this point that O would fail the Turing test". Their conclusion: "Having only form available as training data, O did not learn meaning."

        **Stochastic parrots.** In March 2021, Bender, Timnit Gebru and two co-authors published "On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?". They described a language model as "a system for haphazardly stitching together sequences of linguistic forms it has observed in its vast training data, according to probabilistic information about how they combine, but without any reference to meaning: a stochastic parrot." And: "Text generated by an LM is not grounded in communicative intent, any model of the world, or any model of the reader's state of mind." The paper warned, too, about the costs and risks of ever bigger models: energy and money, training data too large to document, and the biases in that data.

        **What models can do.** Others point to what models can do. In 2023, Melanie Mitchell and David Krakauer described the split: "One faction argues that these networks truly understand language and can perform reasoning in a general way"; the other side holds that models "cannot possess understanding because they have no experience or mental models of the world". A 2022 survey asked researchers in **natural language processing**, the field that builds programs for human language, whether a model trained only on text could understand natural language in some non-trivial sense: "Of 480 people responding, essentially half (51%) agreed, and the other half (49%) disagreed". Mitchell and Krakauer suggest that models may understand in ways that differ from ours, and that "The challenge for the future is to develop new scientific methods that can reveal the detailed mechanisms of understanding".

        **What the words mean.** Much of the debate turns on what the word "understand" means: knowing what words are about, or doing the right thing with them. The same holds for other words we use about minds, such as explaining and choosing freely. Does a model that gives a reason explain? Does a program that picks one of several replies choose? Your octopus picks a reply; whether that is a choice is a question of the same kind.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **stochastic parrot** | stoh-KAS-tik PAIR-uht | a critical name for a language model, from a 2021 paper by Bender, Gebru and others; a system that strings words together by probability without any understanding of what they mean | — |
        | **octopus test** | OK-tuh-pus test | Bender and Koller's 2020 thought experiment: an octopus that only overhears the messages between two people learns to answer as one of them, and fails once the messages are about something in the world it must deal with | `reply(message, log)` |
        """),
        L.watch_out("The course's octopus is far simpler than Bender and Koller's: it only counts shared words, so its mistakes are easy to see. Their test is about the best octopus imaginable, one that predicts B almost perfectly. Even that one, they argue, learns no meaning from form alone."),
        L.watch_out("A stochastic parrot is a position in a debate, not a neutral description. Others argue that models learn structure inside them that amounts to some understanding. Questions you can test, such as what a model does with a problem it never saw, come back later in the course."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Answer like the octopus:

    1. Keep every overheard message with the reply that followed it.
    2. For a new message, count for each overheard message how many of the new message's words occur there.
    3. Answer with the reply to the overheard message with the most shared words; with no shared word at all, say nothing.
    4. Then ask what the reply is about: it fits the words, but O never saw the rope, the coconuts or the bear.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.LOG` holds the six exchanges O overheard. Each entry is a dictionary with `"heard"`, A's message as a list of words, and `"reply"`, what B answered. A and B write English, as in Bender and Koller's story. `C.overlap(message, heard)` counts the words of `message` that occur in `heard`, and `C.reply(message, log)` answers. The cell prints, for A's message `what did you eat`, each overheard message with its count, and then O's reply. Run the cell.
    """)
    return


@app.cell
def example_octopus():
    message = ["what", "did", "you", "eat"]
    for entry in C.LOG:
        print(entry["heard"], C.overlap(message, entry["heard"]))
    print(C.reply(message, C.LOG))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The second overheard message shares 4 words, more than any other, so O answers `Fish and two coconuts.`, just as B did. In Exercise 1, you write `overlap`; in Exercise 2, `reply`: the whole trick of the octopus.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_overlap():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count the shared words

        `overlap(message, heard)` counts how many words of `message` occur in `heard`; both are lists of words. `shared` starts at 0. The `for` goes through each `word` of `message`, and `shared = shared + 1` counts one more. `return shared` gives the count. Replace the `...` with the condition for counting: the word occurs in `heard`.

        The check calls `overlap(["what", "did", "you", "eat"], ["what", "did", "you", "eat", "today"])`, which should give `4`, and `overlap(["help", "a", "bear", "is", "coming"], ["the", "sea", "is", "calm", "today"])`, which should give `1`. Then other lists, with empty ones and words that come twice. The picture shows, for A's message about the bear, how many words your `overlap` finds in each overheard message.
        """),
        L.task("Count the words of `message` that occur in `heard`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overlap():
    box_overlap = L.code_box("overlap", lines=7)
    box_overlap
    return (box_overlap,)


@app.cell(hide_code=True)
def check_overlap(box_overlap):
    result_overlap = L.check("overlap", box_overlap.value)
    result_overlap
    return (result_overlap,)


@app.cell(hide_code=True)
def hints_overlap():
    L.hints(
        "overlap",
        [
            "`word` is one word of `message`, and `heard` is the list of words of an overheard message. Which test with `in` after `if` asks whether a value is one of the items of a list?",
            "Work out the second case by hand: of `help`, `a`, `bear`, `is` and `coming`, which words occur in the overheard message `the sea is calm today`?",
            "`        if ___:`",
        ],
        why="`word in heard` is `True` when the word is one of the overheard words. For the bear message, the hut message gets 2: `a` and `i`. Small words count as much as `bear`, since O knows nothing about which words matter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reply():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Answer as B

        `reply(message, log)` is the octopus. `log` is a list of overheard exchanges, each a dictionary with `entry["heard"]` and `entry["reply"]`. `best` starts as `""`, nothing to say, and `most` at 0. The `for` goes through each `entry`, and `shared` is what the course's `overlap` counts for it. The `if` lets this entry take over: `most = shared` and `best = entry["reply"]`. `return best` gives O's answer. Replace the `...` with the condition for taking over: this entry shares more words than the best so far.

        The check calls `reply(["good", "day"], LOG)`, which should give `"Fine, the sun is warm here."`, and `reply(["i", "built", "a", "catapult", "from", "rope", "and", "coconuts", "how", "do", "i", "aim", "it"], LOG)`, which should give `"Cool idea, great job!"`. `LOG` is the course's six exchanges, `C.LOG` in the worked example. Then other messages and other conversations. The picture shows A's five messages after O cut the cable, with the replies of your octopus.
        """),
        L.task("Answer with B's reply to the first overheard message that shares the most words."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reply():
    box_reply = L.code_box("reply", lines=10)
    box_reply
    return (box_reply,)


@app.cell(hide_code=True)
def check_reply(box_reply):
    result_reply = L.check("reply", box_reply.value)
    result_reply
    return (result_reply,)


@app.cell(hide_code=True)
def hints_reply():
    L.hints(
        "reply",
        [
            "`shared` is the number of words this entry shares with `message`, and `most` is the largest number so far. Which comparison after `if` tells that this entry beats the best so far?",
            "Work out the first case by hand: `good day` shares 1 word with the first exchange, `good morning how are you`, and 1 with the last, `good night`. O should keep the first. Should a tie take over?",
            "`        if ___:`",
        ],
        why="`shared > most` lets an entry take over only when it shares more words than every entry before it, so a tie keeps the first. To the catapult, O answers `Cool idea, great job!`, since the hut message shares 4 words: `i`, `built`, `a` and `i` again.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_debate():
    mo.md(r"""
    ### Exercise 3. Who is right?

    Your octopus fails at the bear, as Bender and Koller said O would. Their O is far smarter than yours, and still, they argue, it learns no meaning. Others disagree.
    """)
    return


@app.cell(hide_code=True)
def choice_debate_cell():
    choice_debate = L.choice(
        "debate",
        question="In a 2022 survey of researchers in natural language processing, 51% agreed that a model trained only on text could understand natural language in some non-trivial sense, and 49% disagreed. What does that show?",
        options={
            "most": "That researchers agree that language models understand",
            "settled": "That the question is settled, since 480 researchers answered",
            "right": "That the field is split about evenly: the question is still open",
            "vote": "That models understand, since more than half of the researchers said so, and a majority of experts decides what a word like understanding means",
        },
        correct="right",
        why={
            "right": "Right: \"essentially half (51%) agreed, and the other half (49%) disagreed\", as Mitchell and Krakauer put it. The debate turns on what understanding means, and on new ways to look inside models.",
            "most": "51% agreed and 49% disagreed: almost as many against as for. Is that agreement?",
            "settled": "Many answers do not settle a question when they split almost evenly. What do 51% and 49% say?",
            "vote": "A survey shows what researchers think, not what is true, and here they split almost evenly. What does the split say about the question?",
        },
    )
    choice_debate
    return (choice_debate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Where do symbols get their meaning? Symbol grounding](/course/open/phil-symbol-grounding?lang=en), words defined only by other words went round in loops until a few were tied to what was seen. A language model, as in [A language model predicts the next token](/course/open/lm-what-is-a-language-model?lang=en), learns from text alone which token comes next. Bender and Koller's octopus learns from form alone too, and your `reply` showed where that breaks: at the moment the words must connect to rope, coconuts or a bear. In *What is a mind? Dualism, behaviorism, identity and functionalism*, the question widens from understanding to the mind itself.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_debate, result_overlap, result_reply):
    L.wrap_up(result_overlap, result_reply, choice_debate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
