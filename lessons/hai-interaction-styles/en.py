# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-interaction-styles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-interaction-styles", "en")
    C = L.checks   # asking_price and found, the made-up things and households, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="A person wants a timer from a voice assistant, and does not know which words it understands. Which gulf is wide here?",
        options={
            "evaluation": "The gulf of evaluation: seeing what it did",
            "right": "The gulf of execution: how to make it do it",
            "neither": "Neither",
            "natural": "Neither gulf, since talking to a system is as easy as talking to a person, so nothing has to be learned",
        },
        correct="right",
        why={
            "right": "Right: the person knows the goal, a timer, but not which words the system offers for it. In this lesson, talking to a system feels easy, and still hides what it can do. How could the assistant show its options?",
            "evaluation": "The gulf of evaluation is about seeing what the system did, after an action. Here the person does not know how to start: which gulf is that? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "neither": "The person wants something, and cannot find the way to ask for it. Which gulf lies between what a person wants and the actions a system offers? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "natural": "Words that work with a person may not work with the system, which understands only some of them. Which gulf lies between what a person wants and the actions a system offers? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def quick_check_image():
    quick_image = L.choice(
        "quick-image",
        question="A designer has a conceptual model of a photo app in mind. How does a user learn about it?",
        options={
            "right": "Through the system image: the app, its screen and its instructions",
            "tell": "The designer tells each user in person",
            "manual": "Through the manual, which every user reads first",
            "copy": "The user gets an exact copy of the designer's model, since the two models are always the same once the app is installed",
        },
        correct="right",
        why={
            "right": "Right: the designer and the user never meet, and the user builds a mental model from what the system shows. With one of the styles in this lesson, the screen shows the very things you work on. What does a voice assistant show?",
            "tell": "The designer cannot talk to each user, so the whole burden of communication is on the system. Through what does the user learn? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "manual": "Not everyone reads the instructions. Through what does the user see the designer's model? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
            "copy": "A mental model is often incomplete or wrong in places, and differs from the designer's model. Through what does the designer's model reach the user? See [What users think the system does: mental models](/course/open/hai-mental-models?lang=en).",
        },
    )
    quick_image
    return (quick_image,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    To make a photo brighter, you can drag a slider and see the photo change at once. You can tell a voice assistant "make it brighter". Or you can hand the job to an assistant that edits all your photos while you do something else. These are three ways to tell a system what you want: pointing at what you see, talking, and delegating. Each makes some things easy and others hard. AI makes talking and delegating possible for many more tasks, and so the choice between the styles matters more. In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), the gulf of execution was the distance between what a person wants to do and the actions a system offers for it. Each style of interaction bridges that gulf in its own way.

    **An everyday example.** In a car, you can turn the knob of the radio yourself, ask it by voice for the news, or let it pick the music on its own. With the knob, you see what happens at once and can turn it back. With your voice, you have to guess which words it knows. When it picks, you no longer choose each song.
    """)
    return


@app.cell(hide_code=True)
def predict_editors():
    guess_editors = L.guess(
        "editors",
        question="Around 1980, people edited text on a computer in two ways. With a line editor, you typed a command that named a line and the change. With a display editor, the text stood on the screen, and you moved a cursor to the spot and typed there. How long did the same work take with a display editor, by what Ben Shneiderman wrote in 1983? Answer before you read on.",
        options={
            "same": "About as long",
            "right": "About half as long",
            "twice": "About twice as long, since moving a cursor across the screen takes time",
            "tenth": "A tenth as long",
        },
        reveal="**About half as long.** Shneiderman (1983) wrote that \"the overall performance time of display editors is only half that of line-oriented editors\". In a display editor, you see the text you change, and each change shows at once.",
    )
    guess_editors
    return (guess_editors,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Pointing.** In 1983, Ben Shneiderman described what the successful systems of that time had in common, such as display editors, the spreadsheet VisiCalc and the Xerox Star: "The central ideas seemed to be visibility of the object of interest; rapid, reversible, incremental actions;" and "replacement of complex command language syntax by direct manipulation of the object of interest". On the Xerox Star, "Users can drag a document icon and drop it into a printer icon to generate a hardcopy printout." Shneiderman listed what such systems offer: "Rapid, incremental, reversible operations whose impact on the object of interest is immediately visible." And what that gives people: "Users gain confidence and mastery because they initiate an action, feel in control, and can predict system responses." The gulf of execution stays narrow, since you act on what you see, and so does the gulf of evaluation, since you see the result at once. **Direct manipulation** is a style of interaction in which you act on things that you see on the screen, by pointing, dragging or tapping, with small steps that show their result at once and can be undone.
        """),
        mo.md(r"""
        **Delegating.** Pattie Maes argued for software agents that act for a person: "A software agent knows the individual user's habits, preferences, and interests." Agents "can run autonomously while the user goes about and does other things." And: "whenever workload or information load gets too high, there is a point where a person has to delegate." One example was Kasbah, "another set of agents that buy and sell on behalf of users", tried in tests with 200 people. You tell your agent to sell a second-hand CD, to ask 12 dollars at first, to go as low as 9 dollars, and to sell it within two months, and the agent negotiates for you while you do other things. An **interface agent** is a program that acts for a person on a task that the person hands over, such as selling something or watching for news, often while the person does other things, within goals and limits that the person sets.
        """),
        mo.md(r"""
        **The debate.** In 1997, at two conferences on user interfaces, IUI 97 and CHI 97, Shneiderman and Maes debated the two styles. The introduction to the debate put it so: Maes "believes direct manipulation will have to give way to some form of delegation—namely software agents." Shneiderman: "Our goal is to create environments where users comprehend the display, where they feel in control". About agents, Shneiderman worried that "it reduces user control, and undermines users' responsibility", and that "users want to have the feeling they did the job". Maes answered that "They are actually complementary metaphors", since "an agent is not a substitute for an interface": "the true challenge lies is in designing the right user-agent interface". Shneiderman would "concede half a point and say that we now see two levels". One line of the debate names the aim of both: "users must be able to turn over control of tasks to agents but users must never feel out of control".
        """),
        mo.md(r"""
        **Talking.** Chat, voice and gestures promise that you can use a system the way you talk or move with people. Don Norman (2010) doubted the word natural: "Most gestures are neither natural nor easy to learn or remember." Even a shake of the head can mean different things: "Even the simple headshake is puzzling when cultures intermix." What a menu shows, a gesture or a voice hides: "The important design rule of a GUI is visibility", and "a pure gestural system makes it difficult to discover the set of possibilities". And: "Because gestures are ephemeral, they do not leave behind any record of their path". Norman asked for "means of providing feedback, explicit hints as to possible actions, and guides", and ended: "Are natural user interfaces natural? No. But they will be useful." Ewa Luger and Abigail Sellen (2016) interviewed people who used assistants that you talk with, such as the ones that Apple, Microsoft, Amazon, Google and Facebook built into their software: "This paper reports the findings of interviews with 14 users of CAs". They found "user expectations dramatically out of step with the operation of the systems, particularly in terms of known machine intelligence, system capability and goals." **Natural interaction** is a style of interaction in which you use a system by talking, typing plain sentences or moving, as you would with people; it feels easy to start, but it hides what the system can do, so people have to guess what works.

        The picture shows the three styles side by side, with made-up examples.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Each style has its catch. Pointing needs something to point at, and a slider does not help with "every photo from last summer". Talking is easy to start, but the options stay hidden. Delegating saves time, but the person has to trust the agent, and still feel in control.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **direct manipulation** | di-REKT muh-nip-yuh-LAY-shun | a style of interaction in which you act on things that you see on the screen, by pointing, dragging or tapping, with small steps that show their result at once and can be undone | — |
        | **interface agent** | IN-ter-fays AY-junt | a program that acts for a person on a task that the person hands over, such as selling something or watching for news, often while the person does other things, within goals and limits that the person sets | `asking_price(start, step, floor, week)` |
        | **natural interaction** | NATCH-ur-ul in-ter-AK-shun | a style of interaction in which you use a system by talking, typing plain sentences or moving, as you would with people; it feels easy to start, but it hides what the system can do, so people have to guess what works | `found(tries, commands)` |
        """),
        L.watch_out("The selling agent with its prices, the voice assistant with its 12 commands, the households and the photo app in this lesson are made up by the course. The debate does not say how Kasbah lowered a price: the agent that goes down step by step is the course's own. Kasbah, the debate and the numbers of the studies, such as the 14 interviews, are real."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose a style of interaction for an AI feature:

    1. When the person can see and point at the thing they work on, such as one photo or a list, let them act on it directly: small steps, a result they see at once, and undo.
    2. Use talking for requests that are hard to point at, such as "every photo from last summer", and show what the system can do: examples, hints, and what it understood.
    3. Delegate tasks that are long, repeat, or need watching, such as selling a CD over two months, and let the person set the goal and the limits, such as a lowest price.
    4. Show what an agent did and will do next, and let the person stop it or take over.
    5. Mix the styles: an agent still needs an interface in which the person sees and changes what it does.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A made-up agent sells a CD over 8 weeks in the "really tough" way that Maes described for Kasbah: it asks 12 at first, and changes its price to the lowest, 9, only near the end. The loop gives its price in each week, from week 0 to week 8. Run the cell.
    """)
    return


@app.cell
def example_tough():
    start = 12
    floor = 9
    weeks = 8
    prices = []
    for week in range(weeks + 1):
        if week < weeks - 1:
            prices.append(start)
        else:
            prices.append(floor)
    print(prices)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The tough agent asks 12 in weeks 0 to 6, and 9 in the last two weeks. The user said it once, and the agent did the rest. In Exercise 1, you write a steadier agent that goes down one step each week, but never below the lowest price. In Exercise 2, you count how many commands of a voice assistant a household found by talking: what about a command that a household says twice?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_asking_price():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A steady selling agent

        A made-up selling agent lowers its price step by step. `asking_price(start, step, floor, week)` gives the price that the agent asks in `week`: it starts at `start`, goes down one `step` each week, and never asks less than `floor`, the lowest price that the user set. `price` holds that price. Replace the `...`.

        The check calls `asking_price(12, 0.5, 9, 2)`, which should give `11.0`. Then `asking_price(12, 0.5, 9, 4)`, which should give `10.0`, and `asking_price(20, 2, 13, 3)`, which should give `14`. Then more cases, with the three made-up things of the picture among them.
        """),
        L.task("Give the price in the week, never below the floor."),
    ])
    return


@app.cell(hide_code=True)
def exercise_asking_price():
    box_asking_price = L.code_box("asking_price", lines=4)
    box_asking_price
    return (box_asking_price,)


@app.cell(hide_code=True)
def check_asking_price(box_asking_price):
    result_asking_price = L.check("asking_price", box_asking_price.value)
    result_asking_price
    return (result_asking_price,)


@app.cell(hide_code=True)
def hints_asking_price():
    L.hints(
        "asking_price",
        [
            "`start` is the price in week 0, `step` how much lower the price gets each week, and `week` the number of weeks so far. `floor` is the lowest price. `max(a, b)` gives the larger of two numbers, so that `price` never comes below `floor`.",
            "Check by hand with `asking_price(12, 0.5, 9, 8)`: 8 steps of 0.5 take 12 down to 8, below the floor of 9. So the check expects `9`.",
            "`    price = ___`",
        ],
        why="`max(floor, start - step * week)` takes one `step` off `start` for each week, and gives the larger of that and `floor`, so the price stops at the floor. `min` gives the smaller of the two instead: the floor, or less, from week 0 on.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_found():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What a household found

        A made-up voice assistant knows 12 commands, and nothing on it shows which. `found(tries, commands)` gives the share of the `commands` that a household found by trying. `tries` holds what the household said, in order, and `commands` the commands that the assistant knows. The `for` loop goes through each thing the household `said`, and `used` collects, with `used.append(said)`, each command that the household found. The `return` line divides `len(used)` by `len(commands)`. Replace the `...` with the test.

        The check calls `found(["timer", "play jazz", "weather"], ["timer", "weather", "alarm", "news"])`, which should give `0.5`. Then `found(["news", "radio", "alarm", "lights", "timer"], ["timer", "weather", "alarm", "news"])`, which should give `0.75`, and `found(["what can you do", "help"], ["timer", "weather", "alarm", "news"])`, which should give `0.0`. Then more cases, with the three made-up households among them.
        """),
        L.task("Count each command that the household said, once."),
    ])
    return


@app.cell(hide_code=True)
def exercise_found():
    box_found = L.code_box("found", lines=7)
    box_found
    return (box_found,)


@app.cell(hide_code=True)
def check_found(box_found):
    result_found = L.check("found", box_found.value)
    result_found
    return (result_found,)


@app.cell(hide_code=True)
def hints_found():
    L.hints(
        "found",
        [
            "`said` is one try, `commands` the list of commands, and `used` the commands found so far. A test can join two parts with `and`, and `in` and `not in` ask whether a value is in a list.",
            "Check by hand with `found([\"timer\", \"timer\", \"weather\"], [\"timer\", \"weather\", \"alarm\", \"news\"])`: the household found timer and weather, 2 of the 4 commands, however often it said timer. So the check expects `0.5`.",
            "`        if ___:`",
        ],
        why="`said in commands and said not in used` is true for a command that the household had not found yet. `said in commands` on its own counts timer each time it is said, and gives 0.75 for timer, timer, weather.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Cropping a photo

    Use what you read about the three styles, and what the pictures of Exercises 1 and 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_crop():
    choice_which = L.choice(
        "which",
        question="A made-up photo app adds AI. A user wants to crop one photo, exactly to the edge of a table. Which design fits best?",
        options={
            "voice": "A voice command: \"crop it to the table\"",
            "right": "The photo with handles to drag, the new edge visible at once, and an undo",
            "agent": "An agent that crops every photo on its own, in the background",
            "pixels": "Four boxes in which the user types the pixels of each edge, since numbers are the most exact way to say where an edge goes",
        },
        correct="right",
        why={
            "right": "Right: this is direct manipulation. The user acts on the photo itself, sees each small step at once, and can undo it. Where would talking or an agent help more, such as with every photo from last summer?",
            "voice": "Words are easy to start with, but the edge the app picks for \"the table\" may not be the one the user wants, and an exact edge is hard to fine-tune by voice. How could the user act on the photo itself?",
            "agent": "An agent helps with long or repeated tasks, and this is one photo with one exact edge. Which style lets the user see each step?",
            "pixels": "Numbers are exact, but the user does not see the photo change while typing, and has to guess the pixels. Which style shows the result at once?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [What users think the system does: mental models](/course/open/hai-mental-models?lang=en), the gulf of execution was the distance between what a person wants to do and the actions a system offers for it. Here, you saw three ways to bridge it. With direct manipulation, you act on what you see, and see the result at once. With an interface agent, you set a goal and limits, such as a floor of 9 euros for the CD, and your `asking_price` acted for you, week after week. With natural interaction, you talk, and the options stay hidden: by your `found`, household c found 2 of the 12 commands in 8 tries. In *Chat, copilot, agent: patterns for generative AI*, you see how these styles come back in tools with generative AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_asking_price, result_found):
    L.wrap_up(result_asking_price, result_found, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
