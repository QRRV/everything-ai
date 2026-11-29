# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-artificial-beings. Route: course/route/lessen/mens.yaml. Checks, the stories and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-artificial-beings", "en")
    C = L.checks   # the lesson's stories, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en) and [Dictionaries](/course/open/py-dicts?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_decide():
    quick_decide = L.choice(
        "quick-decide",
        question="In 1936, Church and Turing each answered the Entscheidungsproblem. What did they show?",
        options={
            "think": "That a machine can think",
            "right": "That no procedure decides for every statement of logic whether it is valid",
            "boole": "That logic can be written as an algebra of true and false",
            "all": "That a machine answers every question about numbers, if it gets enough time and enough paper to write on",
        },
        correct="right",
        why={
            "right": "Church and Turing each showed that no such procedure exists. In this lesson, you go back further: to stories about made beings, some of them centuries old.",
            "think": "In 1936, Church and Turing did not answer whether a machine can think. What did the Entscheidungsproblem ask? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
            "boole": "That was Boole, in 1854. What did the Entscheidungsproblem of 1928 ask? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
            "all": "Church and Turing showed that some questions have no procedure that always answers them. Which question was it? See [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en).",
        },
    )
    quick_decide
    return (quick_decide,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='With `years = {"WALL-E": 2008, "Portal": 2007}`, what does `years["Portal"]` give?',
        options={
            "key": 'The key `"Portal"`',
            "first": "2008, the value of the first key",
            "right": '2007, the value of the key `"Portal"`',
            "error": "An error, since a dictionary is looked up by position, like a list, and not by its keys",
        },
        correct="right",
        why={
            "right": '`years["Portal"]` looks up the key `"Portal"` and gives its value, 2007. In this lesson, two dictionaries give the type and the year of each of 15 stories.',
            "key": 'Square brackets with a key give the value of that key, not the key itself. Which value belongs to `"Portal"`? See [Dictionaries](/course/open/py-dicts?lang=en).',
            "first": '2008 belongs to the key `"WALL-E"`. Which value belongs to `"Portal"`? See [Dictionaries](/course/open/py-dicts?lang=en).',
            "error": 'A dictionary is looked up by its keys, not by position. Which value belongs to `"Portal"`? See [Dictionaries](/course/open/py-dicts?lang=en).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most people meet AI in stories long before they meet it in code. Stories about made beings are much older than computers, and they shape what people expect: that a machine will turn against its makers, or help them, or keep them company. In this lesson, you meet the oldest of these stories, and you sort 15 stories by type with a dictionary.

    **An everyday example.** When a newspaper writes about a new chatbot, the picture above the article often shows a metal robot with glowing eyes, although a chatbot has no body at all. The picture comes from films, not from the chatbot.
    """)
    return


@app.cell(hide_code=True)
def predict_type():
    guess_type = L.guess(
        "type",
        question="The lesson's list has 15 stories with a made being in them, from 1818 to 2021, each with one of four types: the rebel, which turns against its makers, the helper, the companion and the mind that outgrows us. Which type has the most stories?",
        options={
            "helper": "The helper",
            "right": "The rebel",
            "companion": "The companion, which keeps someone company",
            "even": "All four have the same number of stories, since the list was made to be fair to each type",
        },
        reveal="**The rebel.** 6 of the 15 stories, from \"Frankenstein\" (1818) to \"Portal\" (2007), have a made being that turns against its makers; each other type has 3. In the list, the oldest helper, companion and mind that outgrows us are all from 1956 or later. In this lesson, you count the types and find the oldest story of each.",
    )
    guess_type
    return (guess_type,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Made beings in old stories.** In the Greek myths, a man of bronze guarded the island of Crete. In Jewish folklore, a golem is a being made from clay or mud and brought to life. The best-known golem story links one to Judah Loew ben Bezalel, a rabbi in Prague at the end of the 16th century, but that story was written down only in the early 19th century, in German literature. In some tales, the word emet, Hebrew for truth, is written on the golem, sometimes on its forehead; erase the first letter, and met is left: dead. In some versions, the golem ends up on a murderous rampage.

        **Machines that wrote and drew.** Between 1768 and 1774, Pierre and Henri-Louis Jaquet-Droz, father and son, and Jean-Frédéric Leschot built three automata in Switzerland: a writer, a musician and a draughtsman. The writer writes any text of up to 40 letters, coded letter by letter on a wheel: a program, almost two centuries before the first computers. The three still work, in the Musée d'Art et d'Histoire of Neuchâtel.

        **A creature and a word.** On 1 January 1818, the novel "Frankenstein; or, The Modern Prometheus" was published in London, without the author's name; the author was Mary Shelley. Victor Frankenstein makes a living creature from body parts in a scientific experiment, never gives it a name, and the creature turns against its maker. In 1920, the Czech writer Karel Čapek published the play "R.U.R.", Rossum's Universal Robots, which was first performed in Prague in 1921. Its made workers gave the world the word robot, from the Czech robota: forced labor. Čapek's robots are not metal machines; they are made in a chemical and biological way, not a mechanical one. In the end, they revolt against the humans.

        **A few types.** Films, books and games keep returning to a few types of made being, the **robot archetypes**. This lesson uses four, a grouping of its own: the **rebel** turns against its makers, the **helper** serves them, the **companion** keeps someone company, and the **mind that outgrows us** grows past what its makers can understand or control. The lesson's list puts 15 stories on a timeline, one row per type:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Type | What the made being does | In the lesson's list |
        |---|---|---|
        | rebel | turns against its makers | "Frankenstein" (1818), "R.U.R." (1920), "2001: A Space Odyssey" (1968) with HAL 9000, "Blade Runner" (1982), "The Terminator" (1984), the game "Portal" (2007) |
        | helper | serves its makers | "Forbidden Planet" (1956) with Robby the Robot, "Star Wars" (1977) with R2-D2 and C-3PO, "WALL-E" (2008) |
        | companion | keeps someone company | "The Iron Giant" (1999), "A.I. Artificial Intelligence" (2001), the novel "Klara and the Sun" (2021) |
        | mind that outgrows us | grows past its makers | Isaac Asimov's story "The Last Question" (1956), "Colossus: The Forbin Project" (1970), "Transcendence" (2014) |

        **One story, more types.** A type is a way of reading a story, not a fact about it. A helper that goes wrong becomes a rebel, as some golems do, and another reader may put WALL-E with the companions. What counts is that you say which types you use, and why a story belongs where you put it.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **robot archetype** | ROH-bot AR-ki-type | a type of made being that stories keep returning to, such as the rebel, the helper, the companion or the mind that outgrows us | `C.STORIES` |
        """),
        L.watch_out("The list has 15 stories that the course chose, not every story with a made being. A different list gives different counts, so a count says something about the list first, and about stories in general only as far as the list is a fair sample."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Sort stories by type with a dictionary:

    1. Find the made being in the story.
    2. Ask what it does with its makers: turn against them, serve them, keep one of them company, or grow past them.
    3. Put the title in a dictionary as a key, with the type as its value.
    4. Go through the keys with a `for` loop, and look up the value of each key.
    5. Keep a second dictionary with a number for each type, and add 1 for each story of that type.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.STORIES` is a dictionary with the title of each of the lesson's 15 stories as a key and its type as the value, such as `"rebel"`; `C.YEARS` has the year of each title. The cell goes through the titles and shows the companions with their years, then the number of stories and the type of `"R.U.R."`. Run the cell.
    """)
    return


@app.cell
def example_stories():
    for _title in C.STORIES:
        if C.STORIES[_title] == "companion":
            print(_title, C.YEARS[_title])
    print(len(C.STORIES), C.STORIES["R.U.R."])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The loop finds the three companions in the order of the dictionary, not in the order of time: "Klara and the Sun" (2021) comes before "A.I. Artificial Intelligence" (2001). To find the oldest story of a type, you compare years. In Exercise 1, you count the stories of each type; in Exercise 2, you find the oldest story of each type.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Count the types

        `count_types(stories)` gets a dictionary `stories` with a type for each title. The loop goes through each `title`, and `kind = stories[title]` looks up its type. The dictionary `counts` holds a number for each type met so far. If `kind` is already a key of `counts`, replace the `...` with its new count: the count so far, plus this story. Otherwise, the `else` part starts it at 1.

        The check calls `count_types({"The Iron Giant": "companion", "2001: A Space Odyssey": "rebel", "Frankenstein": "rebel", "R.U.R.": "rebel", "Star Wars": "helper"})`, which should give `{"companion": 1, "rebel": 3, "helper": 1}`. Then other dictionaries, among them an empty one. The picture runs your function on the lesson's 15 stories.
        """),
        L.task("Count the stories of each type."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count_types", lines=10)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count_types", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count_types",
        [
            "`counts[kind]` is the count of `kind` so far, and this story is one more of that type.",
            "To add one to a value in a dictionary, look the value up and add 1: with `d = {\"a\": 2}`, `d[\"a\"] + 1` gives 3.",
            "`            counts[kind] = ___`",
        ],
        why="`counts[kind] = counts[kind] + 1` adds the story to the count of its type. In the lesson's 15 stories, the rebels come to 6, and each other type to 3.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_earliest():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The oldest story of each type

        `earliest(stories, years)` gets the dictionary `stories` and a dictionary `years` with the year of each title. The dictionary `first` holds, for each type, the title of the oldest story so far. In the loop, `kind = stories[title]` looks up the type of `title`, and the story becomes `first[kind]` when its type is not in `first` yet, or when it is older than the story in `first[kind]`. Replace the `...` with that second test.

        The check calls `earliest` with the same five stories and their years, which should give `{"companion": "The Iron Giant", "rebel": "Frankenstein", "helper": "Star Wars"}`. Then other dictionaries. The picture rings the story your function gives for each type of the lesson's 15 stories.
        """),
        L.task("Find the oldest story of each type."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earliest():
    box_earliest = L.code_box("earliest", lines=8)
    box_earliest
    return (box_earliest,)


@app.cell(hide_code=True)
def check_earliest(box_earliest):
    result_earliest = L.check("earliest", box_earliest.value)
    result_earliest
    return (result_earliest,)


@app.cell(hide_code=True)
def hints_earliest():
    L.hints(
        "earliest",
        [
            "`first[kind]` is the title of the oldest story of `kind` so far, and `years` gives the year of a title. The older story has the smaller year.",
            "Look up both years and compare them with `<`: `years[\"R.U.R.\"] < years[\"2001: A Space Odyssey\"]` is `True`, since 1920 comes before 1968.",
            "`        if kind not in first or ___:`",
        ],
        why="`years[title] < years[first[kind]]` is `True` when this story is older than the oldest story so far, and then it takes its place. In the lesson's list, \"Frankenstein\" (1818) is the oldest rebel, and the oldest stories of the other types are from 1956 and later.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_robot():
    mo.md(r"""
    ### Exercise 3. Where the word comes from

    Back to Prague, and the play of 1920.
    """)
    return


@app.cell(hide_code=True)
def choice_robot_cell():
    choice_robot = L.choice(
        "robot",
        question="Where does the word robot come from?",
        options={
            "talos": "From the man of bronze in the Greek myths",
            "right": "From Čapek's play \"R.U.R.\" (1920), after the Czech robota: forced labor",
            "factory": "From the first robots in factories",
            "fair": "From a company that showed a walking metal machine at a world's fair and named it after a Greek word for servant",
        },
        correct="right",
        why={
            "right": "Čapek's play of 1920 gave the world the word robot, from the Czech robota, forced labor. The robots of the play are made in a chemical and biological way, not of metal, and in the end they revolt.",
            "talos": "The myths are much older than the word, and they speak of a man of bronze. Which play of 1920 had made workers?",
            "factory": "Robots in factories came decades after the word. Which play of 1920 gave its made workers that name?",
            "fair": "The word is not Greek. What does the Czech word robota mean?",
        },
    )
    choice_robot
    return (choice_robot,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Thinking machines before computers: from syllogisms to the decision problem](/course/open/hist-before-computers?lang=en), you met people who dreamed of reasoning as calculating; here, you met stories of beings that are made, from the golem to robots on screen. The dictionaries of [Dictionaries](/course/open/py-dicts?lang=en) gave each story its type and year, and a second dictionary counted the types. The next lesson, *Stories and the AI debate: Asimov, the Terminator and what science fiction got right*, asks how such stories shape what people think AI will do.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_robot, result_count, result_earliest):
    L.wrap_up(result_count, result_earliest, choice_robot)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
