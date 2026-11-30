# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-symbol-grounding. Route: course/route/lessen/mens.yaml. Checks, the dictionary and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-symbol-grounding", "en")
    C = L.checks   # the course's dictionary and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en), and one about [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_chinese_room():
    quick_chinese_room = L.choice(
        "quick-chinese-room",
        question="In Searle's Chinese room, a person who reads no Chinese passes back Chinese answers by following a rule book. What did Searle conclude?",
        options={
            "learns": "The person learns Chinese after enough questions",
            "right": "Following rules for symbols is not enough to understand them",
            "fails": "The room fails, since its answers can be told from a speaker's",
            "faster": "Only a computer, faster than the person, would understand the Chinese symbols it passes back",
        },
        correct="right",
        why={
            "right": "Searle concluded that the person, and so a computer that runs a program, only follows rules for the shapes of symbols, and shapes alone do not give meaning. In this lesson, the Chinese room comes back as one of two examples of the symbol grounding problem.",
            "learns": "In Searle's story, the person never learns what the symbols mean, however many questions come in. What did Searle conclude from that? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "fails": "In the story, the answers cannot be told from those of a Chinese speaker. What did Searle conclude, even so? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
            "faster": "Searle's point is about rules for symbols, not about speed: a computer follows the same rules. What did Searle conclude? See [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en).",
        },
    )
    quick_chinese_room
    return (quick_chinese_room,)


@app.cell(hide_code=True)
def quick_check_graphs():
    quick_graphs = L.choice(
        "quick-graphs",
        question="A directed graph stored as an adjacency list: `graph = {\"zebra\": [\"horse\", \"stripes\"], \"horse\": [\"animal\"]}`. What is `graph[\"zebra\"]`?",
        options={
            "count": "`2`, the degree of the node zebra",
            "path": "A path from zebra back to zebra",
            "right": "`[\"horse\", \"stripes\"]`: the nodes that the edges of zebra point to",
            "into": "Every node with an edge that points to zebra, which here is none at all",
        },
        correct="right",
        why={
            "right": "An adjacency list gives each node the list of its neighbors: in a directed graph, the nodes its edges point to. In this lesson, a dictionary is such a graph, with an edge from each word to the words of its definition.",
            "count": "The degree is the number of edges, here 2, and `len(graph[\"zebra\"])` gives it. What does `graph[\"zebra\"]` itself give? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "path": "A path is a row of nodes joined by edges, and you find one by searching. What does a single lookup in the adjacency list give? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "into": "An adjacency list stores the edges that leave a node, not the ones that arrive. Which nodes do the edges of zebra point to? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
        },
    )
    quick_graphs
    return (quick_graphs,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A language model learns words from text, and every piece of text explains words with more words. Do its words mean anything to the model itself, or only to the people who read them? In 1990, Stevan Harnad called this question the symbol grounding problem. In this lesson, you take a dictionary apart as a graph and see why definitions alone go round in circles, and how a few words that are tied to the world can break the circle.

    **An everyday example.** Look up a word in a dictionary of a language you cannot read. The definition gives you more words you cannot read; look those up, and you get still more. However long you keep going, you never reach anything but words.
    """)
    return


@app.cell(hide_code=True)
def predict_trip():
    guess_trip = L.guess(
        "trip",
        question="The course's dictionary has 15 words, and every word of a definition has its own entry. Start at zebra, look up the first word of its definition, then the first word of that definition, and so on. Where does the trip end?",
        options={
            "stop": "At a word without a definition, where the trip can stop",
            "all": "Back at zebra, after passing all 15 words",
            "right": "Nowhere: living and alive define each other, so it goes round",
            "thing": "At the most basic word of the dictionary, which is defined by itself",
        },
        reveal="**Nowhere: living and alive define each other, so it goes round.** zebra, horse, animal, living, alive, living, alive, and so on. Every word has a definition, so the trip can never stop; with only 15 words, it has to come back to a word it passed, and from there it goes round forever.",
    )
    guess_trip
    return (guess_trip,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The symbol grounding problem.** In "The Symbol Grounding Problem", a paper in the journal "Physica D" from 1990, Stevan Harnad asked: "How can the meanings of the meaningless symbol tokens, manipulated solely on the basis of their (arbitrary) shapes, be grounded in anything but other meaningless symbols?" Harnad gave two examples. The first is Searle's Chinese room. The second is a dictionary: "Suppose you had to learn Chinese as a second language and the only source of information you had was a Chinese/Chinese dictionary. The trip through the dictionary would amount to a merry-go-round, passing endlessly from one meaningless symbol or symbol-string (the definientes) to another (the definienda), never coming to a halt on what anything meant." Learning Chinese as a first language from such a dictionary is the version Harnad called, "I think, impossible".

        **Harnad's answer.** "Symbolic representations must be grounded bottom-up in nonsymbolic representations": representations that come from what the senses pick up of objects and events, not from more symbols. Harnad proposed "a hybrid nonsymbolic/symbolic system". Once a few symbols are grounded, definitions can do the rest: in Harnad's example, ""Zebra" = "horse" & "stripes"", and because horse and stripes are grounded, zebra "inherits the grounding".
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A dictionary as a graph.** Write a dictionary as a directed graph, as in [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en): an edge runs from each word to the words of its definition. When every word of a definition has its own entry, a trip along the edges can never stop, and in a dictionary with a limited number of words it comes back to a word it passed: a loop. Grounding breaks the loops. A word can be learned from its definition once every word of that definition is known, and in the course's dictionary, 5 seen words, one in each loop, are enough for all 15.

        **Language models.** A language model that learned from text alone links tokens to other tokens. Emily Bender and Alexander Koller argued in 2020 that "a system trained only on form has a priori no way to learn meaning", and wrote that "for a human or a machine to learn a language, they must solve what Harnad (1990) calls the symbol grounding problem." Models that learn from images as well as text, and robots that act in the world, are proposed answers; whether they solve the problem is still debated.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **symbol grounding problem** | SIM-bul GROWN-ding PROB-lem | the question of how symbols in a system, such as words or tokens, get their meaning if the system only links them to other symbols and never to the things in the world they stand for | `C.follow(C.DICTIONARY, "zebra")` |
        """),
        L.watch_out("Harnad asks about meaning for the system itself. That people find the output meaningful does not count: then the meaning is, in Harnad's words, \"parasitic on the meanings in our heads\"."),
        L.watch_out("Grounding in this lesson is about meaning. Visual grounding in computer vision, finding the part of an image that a phrase names, is a technical task with a related name."),
        L.watch_out("The course's dictionary is made up for this lesson: 15 words, each defined by one or two others. A real dictionary has many thousands of words, and its definitions are longer, but in a dictionary that gives every word it uses an entry of its own, the trips loop in the same way."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Find out where the meaning of a dictionary's words can come from:

    1. Write the dictionary as a directed graph: an edge from each word to the words of its definition.
    2. Follow the edges from a word, always taking the first one, until you come back to a word you passed: a loop.
    3. Mark a few words as seen: grounded outside the dictionary.
    4. Go through the dictionary again and again, and learn every word of which all definition words are known, until nothing changes.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.DICTIONARY` is the course's dictionary as an adjacency list: each word with the list of the words of its definition. `C.GROUNDED` holds five words that are seen, one in each loop. Run the cell.
    """)
    return


@app.cell
def example_dictionary():
    print(C.DICTIONARY["zebra"])
    print(C.DICTIONARY["horse"])
    print(len(C.DICTIONARY), C.GROUNDED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    zebra points to horse and stripes, and horse to animal and big. Each word in these lists has its own entry among the 15. In Exercise 1, you follow the first word of each definition; in Exercise 2, you learn words from the seen ones.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Round and round

        `follow(dictionary, word)` takes the trip through a dictionary from `word`. `path` starts as an empty list; as long as `word not in path`, the loop adds `word` with `path.append(word)` and moves on to the next word. At the end, `path + [word]` is the trip, with the word where it comes back as its last item. Replace the `...` with the first word of the definition of `word`.

        The check calls `follow({"big": ["large"], "large": ["great", "big"], "great": ["big", "large"]}, "big")`, which should give `["big", "large", "great", "big"]`, and `follow({"zebra": ["horse", "stripes"], "horse": ["animal"], "stripes": ["lines"], "animal": ["horse"], "lines": ["stripes"]}, "zebra")`, which should give `["zebra", "horse", "animal", "horse"]`. Then other dictionaries. The picture shows your trips from zebra, stripes and night in the course's dictionary.
        """),
        L.task("Take the first word of the definition of `word`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow", lines=7)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow",
        [
            "`word` is the word you are at, and `dictionary[word]` is the list of the words of its definition. Which item of a list does index `0` give?",
            "Work out the first case by hand: the definition of big is `[\"large\"]`, and the definition of large is `[\"great\", \"big\"]`. Which word comes after large in the trip?",
            "`        word = ___`",
        ],
        why="`dictionary[word][0]` is the first word of the definition. From zebra, the course's trip goes zebra, horse, animal, living, alive, and back to living: every word has an entry, so the trip never stops, and with 15 words it must come back to one it passed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learnable():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Words tied to what is seen

        `learnable(dictionary, grounded)` gives every word you can know when the words in `grounded` are seen, not looked up. `known` starts as `set(grounded)`. The outer loop, `for _ in range(len(dictionary))`, goes through the dictionary as many times as it has words, enough for any chain of definitions. For each `word`, `count` counts the words `part` of its definition, `dictionary[word]`, that are in `known`, and `known.add(word)` adds a word. At the end, `sorted(known)` gives the words in alphabetical order. Replace the `...` with the condition for learning `word`: every word of its definition is known.

        The check calls `learnable({"zebra": ["horse", "stripes"], "horse": ["animal", "big"]}, ["animal", "big", "stripes"])`, which should give `["animal", "big", "horse", "stripes", "zebra"]`, and `learnable({"zebra": ["horse", "stripes"], "horse": ["animal", "big"], "big": ["large"]}, ["stripes", "animal"])`, which should give `["animal", "stripes"]`: horse needs big, and big needs large, which nobody has seen. Then other dictionaries. The picture shows what your function learns in the course's dictionary from three sets of seen words.
        """),
        L.task("Learn `word` when every word of its definition is known."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learnable():
    box_learnable = L.code_box("learnable", lines=12)
    box_learnable
    return (box_learnable,)


@app.cell(hide_code=True)
def check_learnable(box_learnable):
    result_learnable = L.check("learnable", box_learnable.value)
    result_learnable
    return (result_learnable,)


@app.cell(hide_code=True)
def hints_learnable():
    L.hints(
        "learnable",
        [
            "`count` is the number of words of `dictionary[word]` that are in `known`, and `len` gives the length of a list. What do you write after `if` so that it holds when every word of the definition of `word` is known?",
            "Work out zebra in the first case: its definition has 2 words. How large must `count` be before you may add zebra?",
            "`            if ___:`",
        ],
        why="`count == len(dictionary[word])` holds when no word of the definition is missing. In the course's dictionary, 5 seen words, alive, object, large, marks and night, are enough for all 15, and no 4 words are: each of the 5 loops needs a seen word of its own.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_text_only():
    mo.md(r"""
    ### Exercise 3. Text alone

    Your functions show two things: definitions alone go round, and a few seen words ground the rest. A language model that learned from text alone has no seen words at all.
    """)
    return


@app.cell(hide_code=True)
def choice_text_only_cell():
    choice_text_only = L.choice(
        "text-only",
        question="A language model learns from text alone: which tokens follow which. What does the symbol grounding problem ask about it?",
        options={
            "right": "How its tokens can mean anything, when it only links them to other tokens",
            "speed": "Whether it answers fast enough to pass a chat of five minutes",
            "numbers": "Whether its tokens are stored as numbers or as letters",
            "size": "Nothing, since Harnad showed that a big enough text grounds every symbol in it by itself",
        },
        correct="right",
        why={
            "right": "Harnad asks how symbols get their meaning when they only link to other symbols. A model that learned from text alone is in that spot; Bender and Koller argue that such a system \"has a priori no way to learn meaning\", and models that learn from images, or robots that act, are proposed answers.",
            "speed": "That is a question for the Turing test, about behavior. Harnad asks something else: where do the symbols get their meaning?",
            "numbers": "Letters and numbers are both symbols with an arbitrary shape. Does storing a token another way tie it to anything in the world?",
            "size": "Harnad's dictionary is all text, and it is the merry-go-round itself. Does more text add something that is not a symbol?",
        },
    )
    choice_text_only
    return (choice_text_only,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The Chinese Room: strong and weak AI](/course/open/phil-chinese-room?lang=en), Searle argued that rules for symbols do not give meaning; Harnad used that room as one of two examples of the symbol grounding problem. In [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en), you stored graphs as adjacency lists; here a dictionary was one, and its loops were the merry-go-round. In *The frame problem*, you look at another old problem for AI built from symbols: how a system knows what an action does not change.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_text_only, result_follow, result_learnable):
    L.wrap_up(result_follow, result_learnable, choice_text_only)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
