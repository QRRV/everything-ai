# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-lowlands-institutions. Route: course/route/lessen/mens.yaml. Checks, the naming game and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-lowlands-institutions", "en")
    C = L.checks   # the naming game, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en) and [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ants():
    quick_ants = L.choice(
        "quick-ants",
        question="In ant colony optimization, the pheromone on every road evaporates a little each round. What is that for?",
        options={
            "food": "So that the ants find more food",
            "right": "So that pheromone laid early, partly by chance, stops counting",
            "speed": "So that the simulation runs faster",
            "long": "So that the long route gets more pheromone than the short one, since its ants are on the way longer and leave more behind",
        },
        correct="right",
        why={
            "right": "Without evaporation, what the first ants laid by chance keeps counting forever. In this lesson, the agents forget words too, and a word that keeps working wins.",
            "food": "The amount of food stays the same. What happens to the pheromone that ants laid early on, by chance? See [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en).",
            "speed": "Evaporation is a step in each round, so it does not save time. What does it do to old pheromone? See [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en).",
            "long": "An ant on a long route makes fewer trips, so the long route gets less pheromone, not more. What does evaporation do to pheromone laid early? See [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en).",
        },
    )
    quick_ants
    return (quick_ants,)


@app.cell(hide_code=True)
def quick_check_set():
    quick_set = L.choice(
        "quick-set",
        question='What does `len(set(["a", "b", "a"]))` give?',
        options={
            "three": "3, one for each value in the list",
            "one": "1",
            "right": "2, since a set keeps each value once",
            "error": "An error, since `len` only works on lists and strings, and never on a set made with `set`",
        },
        correct="right",
        why={
            "right": '`set(["a", "b", "a"])` keeps `"a"` and `"b"`, and `len` counts the 2 values. In this lesson, a set counts the different words of 20 agents.',
            "three": 'The list has 3 values, but `set` keeps each value once. How many values are left? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).',
            "one": 'The set keeps `"a"` once, and `"b"` too. How many different values are there? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).',
            "error": "`len` counts the values of a set too. What is left after `set` removes the repeats? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
        },
    )
    quick_set
    return (quick_set,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Ideas need people, places and money to grow. Whoever studies AI in the Netherlands or Belgium today meets a method for building knowledge systems from Amsterdam, research on how robots get words from Brussels, and a field with its own conference, degree programs and plans. In this lesson, you meet that field, and you let 20 agents agree on a word without anyone choosing it.

    **An everyday example.** In a group of friends, someone gives a teacher a nickname. Nobody votes on it, and a few others use a nickname of their own. Each time a nickname works in a conversation, it gets used a bit more, and after a few weeks, the whole group uses the same one.
    """)
    return


@app.cell(hide_code=True)
def predict_words():
    guess_words = L.guess(
        "words",
        question="20 agents start without a word for an object. In each game, two of them meet: one says a word, and invents one if it has none. If the other already knew the word, both keep only that word; if not, the other learns it. After 400 games, how many different words do the 20 agents use?",
        options={
            "twenty": "About 20, one for each agent",
            "ten": "About 10",
            "right": "One",
            "many": "More than 40, since the agents keep inventing new words and only forget a word now and then",
        },
        reveal="**One.** In the lesson's run, the 20 agents use 10 different words after game 27, and many of them know two or three words at once. From game 304 on, all 20 say \"polu\", and nobody chose it. In this lesson, you find out why each success makes the words fewer.",
    )
    guess_words
    return (guess_words,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Knowledge systems as a method: Amsterdam, from 1985.** The expert systems of the 1980s, which you met in *Expert systems and the boom of the 1980s*, were often built by trial and error: interview an expert, write rules, test, and write more rules. From 1985 to 1990, the European ESPRIT project KADS, with the University of Amsterdam among its partners, made this work a method: first describe the knowledge in models, of the expertise, the cooperation, the requirements and the design, and only then write the program. Bob Wielinga, a professor at the University of Amsterdam from 1986, led KADS and its follow-up project KADS-II. KADS-II, in which the AI Lab of the Vrije Universiteit Brussel worked too, led to **CommonKADS**, with models of, among others, the organization, the task, the agents, the knowledge and the communication. In 2000, seven authors, Wielinga among them, wrote the book on it: "Knowledge Engineering and Management: The CommonKADS Methodology".

        **Words that nobody chose: Brussels, from 1983.** In 1983, Luc Steels founded the AI Lab of the Vrije Universiteit Brussel. It first built knowledge-based systems for industry and moved more and more to basic research; from around 1986, it also studied AI inspired by living systems. In 1995, Steels proposed the **naming game**: agents meet two at a time, one says a word for an object, and the population ends up with a shared word, without anyone deciding it. In the Talking Heads experiment of 1999 to 2001, robotic agents at sites in Antwerp, Brussels, Paris, Tokyo, London, Cambridge and other places played language games about real scenes and made a new shared vocabulary; the agents could travel between the sites through the Internet, and people could join in, on site or online. It was the work of the VUB AI Lab and the Sony Computer Science Laboratory in Paris, which Steels founded in 1996.

        In 2006, Baronchelli and colleagues, with Steels among them, studied a minimal naming game: every agent starts with no words, and after a success, the speaker and the hearer both keep only the word that worked. The number of different words first grows, since agents without words invent new ones, and then falls, since every success removes words. Here are the words of the lesson's 20 agents after game 27 and after game 400:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A field of their own.** Ideas grow where people meet, teach and get money for their work:

        | Year | What happened |
        |---|---|
        | 1983 | Luc Steels founds the AI Lab of the Vrije Universiteit Brussel |
        | 1985 | KADS starts, an ESPRIT project with the University of Amsterdam among its partners |
        | 1988 | the earliest conference in the list of BNAIC, the Benelux AI conference, meets in Amsterdam; it is held every year |
        | 1992 | the University of Amsterdam starts an AI degree program, one of the first in the Netherlands |
        | 1998 | the Dutch and Belgian AI associations merge: the NVKI becomes the BNVKI, the Benelux Association for Artificial Intelligence; Luxembourg joins in 2008 |
        | 2018 | ICAI, the Innovation Center for Artificial Intelligence, starts in Amsterdam on 26 April, with labs in which a university and a company work together |
        | 2019 | the Flemish government launches the Flemish AI plan, with 32 million euros a year |
        | 2019 | the Netherlands AI Coalition starts on 8 October with more than 65 partners, on the same day as the Dutch government's Strategic Action Plan for AI |

        **Who belongs to the field?** As with the ideas in [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en), drawing a border around a field is a choice. KADS had partners in four countries, the Talking Heads ran in Paris and Tokyo too, and a conference list shows who organized meetings, not who did the work. A degree program, a conference and a plan decide who meets whom, and that shapes which ideas grow next.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **CommonKADS** | KOM-un-kads | a method for building knowledge systems, from the University of Amsterdam with European partners, that describes a system in linked models, such as of the organization, the task and the expertise, before the program is written | |
        | **naming game** | NAY-ming gaym | a game in which agents, two at a time, name an object; after a success, both keep only the word that worked, so the whole population ends up with one shared word without anyone choosing it | `C.play()` |
        """),
        L.watch_out("In this game, the hearer always knows which object the word is for. With real scenes, as in the Talking Heads experiment, the hearer also has to work out what the speaker points at, and a game can fail on that too."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    One game of the lesson's minimal naming game:

    1. Pick two different agents at random: a speaker and a hearer.
    2. A speaker without words invents a new one, of two made-up syllables.
    3. The speaker says one of its words, picked at random.
    4. Did the hearer know the word already, then the game is a success: the speaker and the hearer both keep only that word.
    5. Otherwise, the game fails: the hearer adds the word to its words.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.play()` runs the lesson's 400 games with a fixed seed and gives back a dictionary. Under `"counts"`, it has the number of different words after each game, and under `"agreed"`, the first game after which all agents have the same one word. With `keep=(27,)`, it also keeps the words of every agent after game 27, under `"snapshots"`. The cell shows the counts of the first 30 games, the words of the first five agents after game 27, and the end. Run the cell.
    """)
    return


@app.cell
def example_games():
    _run = C.play(keep=(27,))
    print(_run["counts"][:30])
    print(_run["snapshots"][27][:5])
    print(_run["agreed"], _run["lists"][0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In the first games, almost every speaker has no words yet and invents one, so the count climbs: 10 different words after game 27, when many agents know two or three. Then every success takes words away, since both agents keep only the word that worked. A word that wins a few games is known by more agents, so it wins even more often, and the other words die out. From game 304 on, all 20 agents say "polu". In Exercise 1, you write what a hearer keeps; in Exercise 2, you count the different words.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_heard():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What the hearer keeps

        `heard(words, word)` gets the list `words` of a hearer and the `word` the speaker said. If the hearer already knew `word`, the game is a success: replace the `...` with what the hearer keeps then, a list with only `word`. After a failure, the last line adds `word` to `words`.

        The check calls `heard(["mosa", "polu"], "polu")`, which should give `["polu"]`. Then other lists, among them an empty one. The picture runs the lesson's 400 games with your function.
        """),
        L.task("Write what the hearer keeps after a success."),
    ])
    return


@app.cell(hide_code=True)
def exercise_heard():
    box_heard = L.code_box("heard", lines=5)
    box_heard
    return (box_heard,)


@app.cell(hide_code=True)
def check_heard(box_heard):
    result_heard = L.check("heard", box_heard.value)
    result_heard
    return (result_heard,)


@app.cell(hide_code=True)
def hints_heard():
    L.hints(
        "heard",
        [
            "The hearer knew the word, so the two agents just agreed on it. After a success, the hearer forgets all its other words, and the function gives back a list.",
            "A list with one value is that value between square brackets: `[\"polu\"]` is a list with only `\"polu\"` in it.",
            "`        return ___`",
        ],
        why="`return [word]` leaves the hearer with only the word that worked. In the course's code, the speaker does the same, so after a success both know only that word, and each success makes the words of the population fewer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_different():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Count the different words

        `different(lists)` gets a list with the words of each agent. The two `for` lines go through the `words` of each agent, and `seen.append(word)` puts each `word` in the list `seen`, so a word that two agents know is in `seen` twice. Replace the `...` with the number of different words in `seen`.

        The check calls `different([["mosa", "polu"], ["mosa", "polu", "fesa"], ["polu"], []])`, which should give `3`: `"mosa"`, `"polu"` and `"fesa"`. Then other lists. The picture shows your count after each of the lesson's 400 games.
        """),
        L.task("Count the different words of all the agents."),
    ])
    return


@app.cell(hide_code=True)
def exercise_different():
    box_different = L.code_box("different", lines=7)
    box_different
    return (box_different,)


@app.cell(hide_code=True)
def check_different(box_different):
    result_different = L.check("different", box_different.value)
    result_different
    return (result_different,)


@app.cell(hide_code=True)
def hints_different():
    L.hints(
        "different",
        [
            "`seen` holds every word of every agent, repeats included. A set keeps each value once, and `len` counts values.",
            "Make a set from the list first, and count its values after that: `set([\"a\", \"b\", \"a\"])` keeps `\"a\"` and `\"b\"`, two values.",
            "`    return ___`",
        ],
        why="`return len(set(seen))` makes a set of all the words, which keeps each word once, and counts its values. After game 27 of the lesson's run, `seen` holds 33 words, and 10 of them are different.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_commonkads():
    mo.md(r"""
    ### Exercise 3. What CommonKADS gave

    Back to Amsterdam, and the knowledge systems of the 1980s and 1990s.
    """)
    return


@app.cell(hide_code=True)
def choice_commonkads_cell():
    choice_commonkads = L.choice(
        "commonkads",
        question="What did KADS and CommonKADS give the people who built knowledge systems?",
        options={
            "system": "A finished expert system for hospitals",
            "right": "A method: first models of the task, the organization and the expertise, then the program",
            "net": "A neural network that learns rules by itself",
            "law": "A European law that told companies which knowledge systems they were allowed to build and sell, with fines for the rest",
        },
        correct="right",
        why={
            "right": "CommonKADS describes a knowledge system in models before anyone writes the program, so that the expertise is written down in a form people can discuss and check. KADS began with models of the expertise, the cooperation, the requirements and the design.",
            "system": "KADS did not build one system for one field: it described how to build them. What do you get from a method that you do not get from one finished system?",
            "net": "KADS and CommonKADS are about knowledge that people write down, not about a network that learns from examples. What did the models describe?",
            "law": "KADS was a research project, not a law, and nobody was fined for building a system another way. What did the project write down for builders?",
        },
    )
    choice_commonkads
    return (choice_commonkads,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Ideas from the Low Countries: shortest paths, ants and probabilistic logic](/course/open/hist-lowlands-ideas?lang=en), you met three ideas told by place; here, you met the methods, labs and institutions around such ideas. As the pheromone of the ants evaporated, the agents of the naming game forget words, and what keeps working wins. The set of [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en) counted the different words of 20 agents. The next lesson, *Made beings in stories: from golems to robots on screen*, goes back much further: to stories about made beings, long before computers.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_commonkads, result_different, result_heard):
    L.wrap_up(result_heard, result_different, choice_commonkads)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
