# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-memory-systems. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-memory-systems", "en")
    C = L.checks   # the course's chunk and span, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en) and [Text: strings](/course/open/py-strings?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rotation():
    quick_rotation = L.choice(
        "quick-rotation",
        question="In the experiment of Shepard and Metzler, how did the reaction time change with the angle between the two objects?",
        options={
            "flat": "It stayed about the same at every angle",
            "right": "It grew in a straight line with the angle",
            "zero": "It was longest at 0 degrees",
            "ninety": "It was longest at 90 degrees and fell again toward 180, since half a turn looks like a mirror image",
        },
        correct="right",
        why={
            "right": "Right: \"reaction time is a strikingly linear function of the angular difference\", from about 1 second at 0 degrees to 4 to 6 seconds at 180. In this lesson, experiments measure memory instead of turning.",
            "flat": "Then turning in the mind would take no time. What happened at larger angles? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "zero": "At 0 degrees, the two objects already line up. Which angle took the longest? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "ninety": "The time kept growing up to 180 degrees. In which shape did it grow? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
        },
    )
    quick_rotation
    return (quick_rotation,)


@app.cell(hide_code=True)
def quick_check_string():
    quick_string = L.choice(
        "quick-string",
        question="`number = \"0612345678\"`. What is `number[2]`?",
        options={
            "second": "`\"6\"`",
            "right": "`\"1\"`, the third character",
            "index": "`\"2\"`",
            "error": "An error, since only a list can be indexed and `number` is a string",
        },
        correct="right",
        why={
            "right": "Right: counting starts at 0, so place 2 is the third character. In this lesson, you cut such a number into pieces.",
            "second": "`\"6\"` is at place 1, the second character. Where does counting start? See [Text: strings](/course/open/py-strings?lang=en).",
            "index": "The index says which place, not which character is there. Which character is at place 2? See [Text: strings](/course/open/py-strings?lang=en).",
            "error": "A string can be indexed as well: `word[0]` is its first character. Which character is at place 2? See [Text: strings](/course/open/py-strings?lang=en).",
        },
    )
    quick_string
    return (quick_string,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Programs that act with the help of an LLM, called language agents, are often described with words from the psychology of memory: working memory, episodic memory, semantic memory. To read such descriptions well, you need to know what the words mean for people. The limits of memory matter in daily life as well: a phone number is easier to hold as 06 12 34 56 78 than as ten loose digits. In this lesson, you meet the memory systems, from a store that lasts half a second to one that lasts a lifetime, the limit of about seven items or about four chunks, and priming. With Python, you cut strings into chunks and measure a span on made-up test results.

    **An everyday example.** You read a login code in an email, look away to type it, and halfway through you have to look again.
    """)
    return


@app.cell(hide_code=True)
def predict_four():
    guess_four = L.guess(
        "four",
        question="In 1956, the psychologist George Miller wrote that people can hold about seven items. In 2001, Nelson Cowan looked at the evidence again. At how many chunks did Cowan put the limit? Answer before you think it through.",
        options={
            "two": "About 2",
            "right": "About 4",
            "seven": "About 7, as Miller wrote",
            "twenty": "About 20, since grouping lets you hold far more items",
        },
        reveal="**About 4.** Cowan wrote that Miller's number \"was meant more as a rough estimate and a rhetorical device than as a real capacity limit.\" Cowan's own conclusion: \"A single, central capacity limit averaging about four chunks is implicated along with other, noncapacity-limited sources.\" A chunk can hold several items. In the lesson's own reading, a span of seven digits and a limit of four chunks can then both be true.",
    )
    guess_four
    return (guess_four,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A moment.** In 1960, the psychologist George Sperling showed people a grid of letters, often 3 by 3 or 4 by 4, for 50 milliseconds. Asked for every letter, people named 4 to 6. Then Sperling asked for one row only, chosen by a signal right after the grid had gone. From the rows people named, Sperling could work out how many letters were still available at that moment: 8 for a grid of 3 by 3, and 10 for one of 4 by 4. The later the signal came, the fewer letters were left, down to the 4 to 6 of a single glance after about half a second. That brief store is called sensory memory.

        **While you use it.** What you hold while you work with it is **working memory**. "In 1974, Baddeley and Hitch proposed a three-component model of working memory": a central executive that directs attention, a phonological loop for sounds and words, and a visuospatial sketchpad for images and places. In 2000, Alan Baddeley added "a fourth component to the model, the episodic buffer".

        **A lifetime.** What stays for minutes to a lifetime is long-term memory, and it has kinds. Endel Tulving separated two of them in 1972. In Tulving's words of 2002, the distinction "centered on different kinds and sources of to-be-remembered information (personally experienced events versus general facts)." **Episodic memory** keeps events you lived through, with when and where: "Episodic memory is a neurocognitive (brain/mind) system, uniquely different from other memory systems, that enables human beings to remember past experiences." **Semantic memory** keeps facts and meanings, such as the capital of a country. Procedural memory keeps skills, such as cycling or typing. Tulving and Daniel Schacter (1990) described one more: "Priming is a nonconscious form of human memory, which is concerned with perceptual identification of words and objects and which has only recently been recognized as separate from other forms of memory or memory systems." With **priming**, a word you saw a moment ago is recognized a little faster, without your noticing.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Seven, or four.** In the words of the English Wikipedia article about Miller's paper of 1956, "Miller observed that the memory span of young adults is approximately seven items." The memory span is "the longest list of items (e.g., digits, letters, words) that a person can repeat back in the correct order on 50% of trials immediately after the presentation." The kind of item made little difference, although "binary digits have 1 bit each; decimal digits have 3.32 bits each; words have about 10 bits each." The article goes on: "Miller concluded that memory span is not limited in terms of bits but rather in terms of chunks." And: "A chunk is the largest meaningful unit in the presented material that the person recognizes". Cowan (2001) looked again: "Others have since suggested that there is a more precise capacity limit, but that it is only three to five chunks."

        **Recoding.** Eighteen binary digits, 101000100111001110, are far more than seven. Cut into pieces of three, they are 101 000 100 111 001 110, and each piece of three binary digits is one octal digit, from 0 to 7: 504716. Someone who knows the eight pieces by heart holds six chunks instead of eighteen digits. The example is the lesson's own.

        **Memory words in AI.** In *Cognitive Architectures for Language Agents* (2024), Theodore Sumers, Shunyu Yao, Karthik Narasimhan and Thomas Griffiths "draw on the rich history of cognitive science and symbolic artificial intelligence". The memories of their agents: "These include short-term working memory and several long-term memories: episodic, semantic, and procedural."

        | Memory | In people | In the agents of Sumers and colleagues |
        |---|---|---|
        | working | a few chunks, while you use them | "maintains active and readily available information as symbolic variables for the current decision cycle" |
        | episodic | events you lived through | "stores experience from earlier decision cycles." |
        | semantic | facts and meanings | "stores an agent’s knowledge about the world and itself." |
        | procedural | skills | "implicit knowledge stored in the LLM weights" and "explicit knowledge written in the agent’s code." |

        In the lesson's own reading, the agents borrow the words for roles, not for how a brain works: the episodic memory of an agent is a log that code searches, and nothing in it fades or gets primed.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **working memory** | WUR-king MEM-uh-ree | the small store in which a person holds a few pieces of information for a short time while working with them, such as a phone number while you type it; it holds only a handful of items at once | `span(results)` |
        | **episodic memory** | ep-ih-SOD-ik MEM-uh-ree | memory for particular events you lived through, including when and where they happened, such as your last birthday | — |
        | **semantic memory** | sih-MAN-tik MEM-uh-ree | memory for facts and meanings that have lost their link to the moment you learned them, such as that Paris is the capital of France | — |
        | **priming** | PRY-ming | a nonconscious form of memory: after meeting a word or object, a person recognizes or produces the same or a related one more quickly or easily, often without noticing the earlier encounter | — |
        """),
        L.watch_out("A chunk here is a unit that a person recognizes, such as 06 or a word. In *Cutting documents into pieces*, a chunk is a piece of a document that a program looks up. The word is the same; the idea differs."),
        L.watch_out("The context window of a model is sometimes compared to working memory, and in computing, memory means the RAM of a machine. In *What an agent remembers*, long-term memory means notes that an agent keeps outside the model. Say which sense you mean."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To measure a span, and to see what chunks do:

    1. Make lists of growing length, such as 3 to 9 digits.
    2. For each length, count the share of the lists that a person repeats right, in order.
    3. The span is the longest length at which at least half of the lists come back right.
    4. Group the items into pieces the person knows, such as pairs of digits or octal digits.
    5. Count the chunks, and compare them with about 7 items and about 4 chunks.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 4 and 5 of the recipe for a phone number and for 18 binary digits. Square brackets with a colon take a slice of a string: `number[0:2]` is the characters at places 0 and 1. The dictionary `code` gives the octal digit of each piece of three binary digits, and the loop adds them to `digits`. Run the cell.
    """)
    return


@app.cell
def example_chunks():
    number = "0612345678"
    print(len(number))
    print(number[0:2], number[2:4], number[4:6], number[6:8], number[8:10])
    bits = "101000100111001110"
    print(len(bits))
    print(bits[0:3], bits[3:6], bits[6:9], bits[9:12], bits[12:15], bits[15:18])
    code = {"000": "0", "001": "1", "010": "2", "011": "3", "100": "4", "101": "5", "110": "6", "111": "7"}
    digits = ""
    for piece in [bits[0:3], bits[3:6], bits[6:9], bits[9:12], bits[12:15], bits[15:18]]:
        digits = digits + code[piece]
    print(digits, len(digits))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The phone number has `10` digits, and as `06 12 34 56 78` it is 5 chunks. The `18` binary digits are far more than seven. In pieces of three, `101 000 100 111 001 110`, they are 6 pieces, and with `code` they become `504716`: `6` digits, which fit in a span of about seven. In Exercise 1, you write a function that cuts any string into pieces of a given size.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chunk():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Cutting into chunks

        `chunk(text, size)` cuts the string `text` into pieces of `size` characters and gives them back as the list `pieces`; the last piece can be shorter. `start` is the place where the next piece begins. The `while` loop runs as long as `start` is less than `len(text)`, adds a piece with `append`, and moves `start` on by `size`. Replace the `...` with the piece that begins at `start`.

        The check calls `chunk("0612345678", 2)`, which should give `["06", "12", "34", "56", "78"]`, `chunk("101000100111001110", 3)`, which should give `["101", "000", "100", "111", "001", "110"]`, and `chunk("ABCDEFGH", 3)`, which should give `["ABC", "DEF", "GH"]`. Then other strings, some empty or shorter than `size`. The picture runs your function on the 18 binary digits with sizes 1, 2, 3 and 6, and on the phone number in pairs.
        """),
        L.task("Write the piece that begins at start."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chunk():
    box_chunk = L.code_box("chunk", lines=8)
    box_chunk
    return (box_chunk,)


@app.cell(hide_code=True)
def check_chunk(box_chunk):
    result_chunk = L.check("chunk", box_chunk.value)
    result_chunk
    return (result_chunk,)


@app.cell(hide_code=True)
def hints_chunk():
    L.hints(
        "chunk",
        [
            "A slice of a string takes the characters from one place up to, but not including, another: `text[2:4]` is the characters at places 2 and 3. Write the slice of the piece with `text`, `start` and `size`; `pieces.append` adds it to the list.",
            "Check by hand with `chunk(\"ABCDEFGH\", 3)`: the first piece begins at 0 and is `\"ABC\"`, places 0 to 2; then `start` is 3, and the piece is `\"DEF\"`; then 6, and the piece is `\"GH\"`, since a slice stops at the end of the string. At which place does a piece end that begins at `start`?",
            "`        pieces.append(___)`",
        ],
        why="`text[start:start + size]` takes `size` characters, from place `start` up to `start + size`. At the end of the string, a slice just stops, so the last piece can be shorter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_span():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Measuring a span

        `span(results)` gets the results of one made-up digit-span test as a dictionary `results`: for each list length, the share of the lists of that length that the person repeated right, in order, from 0.0 to 1.0. It gives back the span, by the lesson's own rule: the longest length at which at least half of the lists came back right, or 0 when no length does. The `for` loop goes through each `length` in `results`, from short to long, and `longest` keeps the last length that counts. Replace the `...` with the test of the share.

        The check calls `span({4: 1.0, 5: 1.0, 6: 0.75, 7: 0.5, 8: 0.25})`, person A, which should give `7`, `span({3: 1.0, 4: 0.75, 5: 0.25, 6: 0.0})`, person B, which should give `4`, and `span({4: 1.0, 5: 0.5, 6: 0.5, 7: 0.25})`, person C, which should give `6`. Then other results. The picture shows the shares of the three made-up people, with the span that your function gives back.
        """),
        L.task("Write the test of the share."),
    ])
    return


@app.cell(hide_code=True)
def exercise_span():
    box_span = L.code_box("span", lines=7)
    box_span
    return (box_span,)


@app.cell(hide_code=True)
def check_span(box_span):
    result_span = L.check("span", box_span.value)
    result_span
    return (result_span,)


@app.cell(hide_code=True)
def hints_span():
    L.hints(
        "span",
        [
            "A length counts for the span when at least half of its lists came back right. The share of a `length` is `results[length]`; compare it with 0.5.",
            "Check by hand with person C: at 4, the share is 1.0; at 5 and at 6, it is exactly 0.5, so both count; at 7, it is 0.25. The last length that counts is 6. Which comparison counts a share of exactly 0.5?",
            "`        if ___:`",
        ],
        why="`results[length] >= 0.5` is true when at least half of the lists of that length came back right, a share of exactly 0.5 included. Each length that counts replaces `longest`, so the one left at the end is the longest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agent():
    mo.md(r"""
    ### Exercise 3. Memory in an agent

    Use the memory systems on an agent.
    """)
    return


@app.cell(hide_code=True)
def choice_agent_cell():
    choice_agent = L.choice(
        "agent",
        question="An agent keeps a log of its earlier conversations with a user, and looks up what happened last week. In the words of Sumers and colleagues, which memory is that log?",
        options={
            "working": "Working memory",
            "right": "Episodic memory",
            "semantic": "Semantic memory",
            "procedural": "Procedural memory, since the code that looks up the log is a skill of the agent",
        },
        correct="right",
        why={
            "right": "Right: \"Episodic memory stores experience from earlier decision cycles.\" A log of what happened, and when, fits that. Is such a log a memory in the sense of a person's episodic memory?",
            "working": "Working memory holds what the agent uses in the current decision cycle. Where does experience from earlier cycles go?",
            "semantic": "Semantic memory holds knowledge about the world and the agent itself, not what happened when. Which memory keeps experience from earlier decision cycles?",
            "procedural": "The code that looks up the log is procedural, and the log itself is not. Which memory keeps experience from earlier decision cycles?",
        },
    )
    choice_agent
    return (choice_agent,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), reaction times showed what goes on in a mind; here, a span measures how much a mind holds at once. With [Text: strings](/course/open/py-strings?lang=en), you counted and picked the characters of a string, and here you cut strings into chunks. *Cutting documents into pieces* cuts text for a program, and *What an agent remembers* builds the memory of an agent. In *Forgetting and remembering: Ebbinghaus, spacing and testing*, you see how fast long-term memory fades, and what helps to keep it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_agent, result_chunk, result_span):
    L.wrap_up(result_chunk, result_span, choice_agent)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
