# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-conversation-design. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-conversation-design", "en")
    C = L.checks   # run and options, the made-up ticket bot with its stations and chats, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en) and [Repeating until something happens: while](/course/open/py-while?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_approval():
    quick_approval = L.choice(
        "quick-approval",
        question="A made-up agent plans a weekend away. At which step should it stop and ask its user first?",
        options={
            "right": "Buying train tickets that cannot be refunded",
            "search": "Searching for trains",
            "compare": "Comparing two hotels",
            "every": "At every step, since an agent that asks more often is always safer for its user",
        },
        correct="right",
        why={
            "right": "Right: a step that costs money and cannot be undone deserves an approval step. In this lesson, a bot stops in another way: it hands over to a person. When should a system stop trying on its own?",
            "search": "Searching costs nothing and can be undone. At which steps did the agent of that lesson ask? See [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en).",
            "compare": "Comparing costs nothing and changes nothing. At which steps did the agent of that lesson ask? See [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en).",
            "every": "An agent that asks at every step gets approvals that nobody reads: a rubber stamp. Where is a question worth it? See [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en).",
        },
    )
    quick_approval
    return (quick_approval,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="When does a `while` loop stop?",
        options={
            "count": "After a fixed number of rounds",
            "right": "When its condition is false, or a `break` runs",
            "list": "At the end of a list",
            "once": "Never, since Python checks the condition only once, before the first round",
        },
        correct="right",
        why={
            "right": "Right: Python checks the condition before every round, and `break` stops the loop at once. In this lesson, a conversation runs in such a loop: what should end a conversation with a bot?",
            "count": "A `for` loop over a `range` runs a fixed number of rounds, and a `while` loop runs as long as its condition is true. When does Python check that condition? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "list": "A `for` loop over a list stops at its end, and a `while` loop looks at its condition. When does that loop stop? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
            "once": "Python checks the condition of a `while` loop before every round. What makes the loop stop? See [Repeating until something happens: while](/course/open/py-while?lang=en).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A system that talks, such as a chatbot or a voice assistant, misunderstands people again and again: a typo, a word that it does not know, a sentence that it cannot place. Many systems then say the same thing each time, such as "Sorry, I didn't get that.", and the person tries again, in other words, until they give up. People in a conversation fix such problems all the time, so quickly that they hardly notice. A system only does this when someone wrote it out beforehand: what it asks, what it does when it misunderstands, and when it stops trying. In [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en), a chat was one of the patterns. This lesson is about the conversation itself.

    **An everyday example.** You call a ticket desk and say: "Almelo." The person at the desk is not sure, and asks: "Almere or Almelo?" You answer with one word, and the conversation goes on. Nobody had to start over.
    """)
    return


@app.cell(hide_code=True)
def predict_repair():
    guess_repair = L.guess(
        "repair",
        question="In a study, 203 people compared eight ways in which a chatbot can recover after it did not understand a question, such as repeating its question, asking whether it understood right, offering a few options to choose from, and handing over to a person. Which way did people prefer most? Answer before you read on.",
        options={
            "repeat": "Repeating its question",
            "confirm": "Asking whether it understood right",
            "right": "Offering a few options",
            "person": "Handing over to a person, since a person can help with any question",
        },
        reveal="**Offering a few options.** In the study of Ashktorab and others (2019), \"the Options repair was unarguably the most favored strategy, preferred in pairwise comparisons over all other strategies\". Handing over to a person came last when the chatbot's own repair worked: \"Defer was outranked by all other repairs when the repair was successful\". But when the repair failed, handing over \"ranked second\": then people \"desire a human agent to be involved, even if the human agent is unable to resolve it immediately\".",
    )
    guess_repair
    return (guess_repair,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Turns.** A conversation goes in turns: one speaks, then the other. Stivers and others (2009) measured this in 10 languages from all over the world, and found in each of them "a general avoidance of overlapping talk and a minimization of silence between conversational turns". The languages differ only a little, "within a range of 250 ms from the cross-language mean". In National Geographic, Ed Yong wrote about the study: in Japanese, there were "just 7 milliseconds between turns" on average, and in Danish, "the average delay was just half a second". A system that talks has to know whose turn it is as well. A good turn of a system asks one thing, and makes clear what kind of answer fits, such as a station.
        """),
        mo.md(r"""
        **Repair.** Misunderstandings are part of every conversation. Dingemanse and others (2015) looked at conversations in 12 languages: people ask what the other meant "on average about once per 1.4 minutes in any language". The shortest way to ask is "Huh?". In conversations in ten languages, Dingemanse, Torreira and Enfield (2013) found a word like it, with the same use, and argue "that Huh? is universal, and that it is a word". But "Huh?" is an open question: it does not say what went wrong. All 12 languages have three kinds of question for this, from open to specific, and "People prefer to choose the type that is the most specific possible", a principle that, in the words of the authors, "minimizes cost" for both speakers. "Almere or Almelo?" costs the other one word. **Conversational repair** is what the speakers in a conversation do when something was not heard or not understood, such as asking what was meant, asking again in other words, or offering choices, so that the conversation can go on. A system can repair too. A post of Google Developers on voice apps (2018) gives a bot "three chances": first "Rephrase the question in a condensed form and ask again", then "Clarify the original question with added details", and "Consider including examples of acceptable utterances". Each time, the bot says something new, "instead of repeating the same prompt at each turn".
        """),
        mo.md(r"""
        **Fallback.** Repair does not always work. After the third miss, the post of Google Developers says: "Terminate the conversation." A chatbot of a company can do better, and hand the conversation to a person: in the study of the guess, people preferred that once the repair had failed. Braggaar and others (2023), at Tilburg University, read "real-life conversations (N=100) with a customer service chatbot", and then let 150 people judge three repairs: repeating, offering options, and handing over. Handing over "most positively impacted perceptions of trust and brand attitude, followed by the strategy options, and lastly repeat." A **fallback strategy** is what a system does when repair keeps failing, such as handing over to a person after two misses, showing a menu, or pointing to another way to reach the goal, so that nobody stays stuck.
        """),
        mo.md(r"""
        **Writing it out.** All of this happens before anyone talks to the system. **Conversation design** is writing out ahead of time how a conversation between a person and a system goes: the questions that the system asks in each turn, what it does when it does not understand, and when it stops and hands over. The designer writes the path on which all goes well, and then each path on which something goes wrong: a typo, silence, a word that the system does not know, a person who wants to talk to a person. The picture shows one question of a made-up ticket bot, written out.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Each box is a state of the bot: what it says, and what it waits for. Each arrow is a turn of the person, and leads to the next state. The bot counts its misses, so that it never asks forever.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **conversation design** | kon-vur-SAY-shun dih-ZINE | writing out ahead of time how a conversation between a person and a system goes: the questions that the system asks in each turn, what it does when it does not understand, and when it stops and hands over | `run(turns, known)` |
        | **conversational repair** | kon-vur-SAY-shun-ul rih-PAIR | what the speakers in a conversation do when something was not heard or not understood, such as asking what was meant, asking again in other words, or offering choices, so that the conversation can go on | `options(said, known)` |
        | **fallback strategy** | FAWL-bak STRAT-uh-jee | what a system does when repair keeps failing, such as handing over to a person after two misses, showing a menu, or pointing to another way to reach the goal, so that nobody stays stuck | `state = "person"` |
        """),
        L.watch_out("The ticket bot with its 12 stations, the six chats, the typed words, the worked example and the bank of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 203 people who compared repairs, the 12 languages, and the 100 real conversations with a chatbot."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To design one question of a system that talks:

    1. Ask one thing per turn, and make clear what kind of answer fits, such as a station.
    2. Write out the path on which all goes well, then each way in which the answer can go wrong: a typo, silence, a word that the system does not know.
    3. At a miss, repair: ask again in fewer words, or offer the known answers that look like what the person said, instead of repeating the same sentence.
    4. Count the misses, and after a set number, such as two or three, switch to a fallback: a person, a menu, or another way to the goal.
    5. Let the person leave at any moment, such as by asking for a person.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A made-up bot without a fallback asks for a station until it understands one. The list `turns` holds what a made-up person typed, turn by turn, and `known` the stations that the bot knows. The `while` loop goes on as long as the bot does not know the turn, and counts the misses. Run the cell.
    """)
    return


@app.cell
def example_misses():
    turns = ["amsterdm", "amstrdam", "amsterdan", "amsterdam"]
    known = ["amsterdam", "utrecht", "zwolle"]
    misses = 0
    i = 0
    while turns[i] not in known:
        misses = misses + 1
        i = i + 1
    print(misses)
    print(turns[i])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The bot missed 3 times before it understood `amsterdam`, and each time it asked the same question again. This person kept trying, and many give up sooner. With a list in which no turn is known, the loop would even run past the end of `turns`, and stop with an error. In Exercise 1, your bot counts its misses and hands over after the second one. In Exercise 2, it repairs with a choice: which stations look like what the person typed?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_run():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A bot that hands over

        A made-up ticket bot asks: to which station? `run(turns, known)` plays one conversation. `turns` holds what the person types, one turn at a time, and `known` the stations that the bot knows. `state` is `"ask"` while the bot still asks, `"book"` once it understood a station, and `"person"` when it hands over to a person. `misses` counts the turns that the bot did not understand, `i` counts the turns so far, and `said` is the turn of this round. After each turn, `replies.append(state)` notes the state in `replies`, and the `while` loop goes on as long as the state is `"ask"` and `i` is below `len(turns)`, so as long as turns are left. The bot hands over after the second miss, and at once when the person types `"person"`. Replace the `...` with the test.

        The check calls `run(["utrecht"], ["utrecht", "zwolle"])`, which should give `["book"]`. Then `run(["utrect", "utrecht"], ["utrecht", "zwolle"])`, which should give `["ask", "book"]`, and `run(["zwole", "zwol", "zwolle"], ["utrecht", "zwolle"])`, which should give `["ask", "person"]`. Then more cases, with the six made-up chats of the picture among them.
        """),
        L.task("Hand over after the second miss, or when the person asks for a person."),
    ])
    return


@app.cell(hide_code=True)
def exercise_run():
    box_run = L.code_box("run", lines=17)
    box_run
    return (box_run,)


@app.cell(hide_code=True)
def check_run(box_run):
    result_run = L.check("run", box_run.value)
    result_run
    return (result_run,)


@app.cell(hide_code=True)
def hints_run():
    L.hints(
        "run",
        [
            "`misses` counts the turns so far that the bot did not understand, and `said` is what the person typed in this turn. `a or b` is true when at least one of the two is true, and `==` works on texts too.",
            "Check by hand with `run([\"person\"], [\"utrecht\"])`: the bot does not know `\"person\"`, so this is its first miss, but the person asks for a person, so the bot hands over at once. So the check expects `[\"person\"]`.",
            "`            if ___:`",
        ],
        why="`misses == 2 or said == \"person\"` is true at the second miss, and at once when someone asks for a person. `misses == 2` alone makes a person who asks for help wait for a second miss first, and in a chat of one turn, the bot then never hands over.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_options():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A repair with a choice

        When the bot does not understand, it can ask an open question: which station do you mean? Or it can offer the stations that look like what the person typed. `options(said, known)` gives the stations in `known` that begin with the same three letters as `said`, the word that the bot did not understand. `for word in known:` goes through the stations, and `close` collects the close ones, with `close.append(word)`. `word[:3]` is the first three letters of `word`: slicing works on texts as it does on lists. Replace the `...` with the test.

        The check calls `options("almre", ["almere", "almelo", "zwolle"])`, which should give `["almere", "almelo"]`. Then `options("zwole", ["zaandam", "zwolle"])`, which should give `["zwolle"]`, and `options("maastricht", ["utrecht", "zwolle"])`, which should give `[]`. Then more cases, with the six made-up words of the picture among them.
        """),
        L.task("Offer each station that begins with the same three letters as the typed word."),
    ])
    return


@app.cell(hide_code=True)
def exercise_options():
    box_options = L.code_box("options", lines=7)
    box_options
    return (box_options,)


@app.cell(hide_code=True)
def check_options(box_options):
    result_options = L.check("options", box_options.value)
    result_options
    return (result_options,)


@app.cell(hide_code=True)
def hints_options():
    L.hints(
        "options",
        [
            "`word` is one station of `known`, and `said` is what the person typed. `word[:3]` gives the first three letters of `word`, and `==` asks whether two texts are the same.",
            "Check by hand with `options(\"den hag\", [\"den haag\", \"den helder\", \"delft\"])`: `\"den haag\"` and `\"den helder\"` begin with `\"den\"`, like `\"den hag\"`, and `\"delft\"` begins with `\"del\"`. So the check expects `[\"den haag\", \"den helder\"]`.",
            "`        if ___:`",
        ],
        why="`word[:3] == said[:3]` is true for each station that begins with the same three letters as the typed word. With two letters, `\"amsterdm\"` also gets Amersfoort, and the choice grows longer than it needs to be.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A bank's chatbot

    Use what you read about repair and fallback, and what the picture of Exercise 1 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_bank():
    choice_which = L.choice(
        "which",
        question="A made-up bank's chatbot did not understand a customer twice. The customer wants to block a lost card, and writes, annoyed: \"just block it!!\". What should the chatbot do now?",
        options={
            "repeat": "Ask its question again",
            "right": "Hand over to a person, and say so",
            "rephrase": "Ask for other words",
            "end": "End the chat, since a third try only annoys the customer more, and the website has the answer",
        },
        correct="right",
        why={
            "right": "Right: after two misses, more repair rarely helps, and a lost card cannot wait. In the study of Ashktorab and others, people wanted a person once the repair had failed, and in the study of Braggaar and others, handing over gave the most trust. What should the person who takes over know, so that the customer does not have to start over?",
            "repeat": "The chatbot already missed twice, and the same question again rarely works. What do people prefer once the repair has failed?",
            "rephrase": "Asking for other words puts the work on the customer, after two misses and with a lost card. What could the chatbot do itself?",
            "end": "Ending the chat leaves the customer with a lost card and no way forward. What did people in the study of Braggaar and others trust most?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Chat, copilot, agent: patterns for generative AI](/course/open/hai-genai-patterns?lang=en), a chat was one pattern among five. Here, you designed one question of such a chat, with a `while` loop as in [Repeating until something happens: while](/course/open/py-while?lang=en), which stops when the bot books, hands over, or runs out of turns. By your `run`, 2 of the six chats ended with a ticket, 3 with a person, and 1 still waited for an answer. By your `options`, 5 of the 6 typed words got a specific repair, and only maastricht an open question. In *Designing with users: personas, Wizard of Oz and usability tests*, you test a design such as this one with the people who will use it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_options, result_run):
    L.wrap_up(result_run, result_options, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
