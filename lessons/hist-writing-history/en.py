# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-writing-history. Route: course/route/lessen/mens.yaml. Checks, the claims and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-writing-history", "en")
    C = L.checks   # the claims for five inventions, the course's functions, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en) and [Reading AI claims critically](/course/open/res-reading-claims?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hype():
    quick_hype = L.choice(
        "quick-hype",
        question="From 1989 to 2012, books in English printed the phrase *artificial intelligence* less and less often. What does that series measure?",
        options={
            "money": "How much money went to AI research",
            "progress": "How fast AI research made progress",
            "right": "How much attention books gave to the phrase",
            "winters": "The exact years of the AI winters, from their start to their end, as historians date them",
        },
        correct="right",
        why={
            "right": "A count of words in books measures attention, not money or progress: in the 1970s, the line kept rising while the money for research was cut. In this lesson, you look at another source about the past: the years that histories give.",
            "money": "Money is not in the series: in the 1970s, the money for AI research was cut while the line kept rising. What do the counts come from? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
            "progress": "Research went on under other names, such as machine learning, while the phrase fell. What does a count of words in books measure? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
            "winters": "The first winter barely shows in the series: books kept printing the phrase in the 1970s. What does a count of words in books measure? See [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en).",
        },
    )
    quick_hype
    return (quick_hype,)


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="A press release says: \"Our model understands language better than people do.\" What do you ask first?",
        options={
            "right": "What was measured, and against what?",
            "who": "Who wrote the press release?",
            "size": "How big is the model?",
            "trust": "Nothing: a company would not publish a claim that is not true, so the press release can be trusted as it is",
        },
        correct="right",
        why={
            "right": "First the measurement: which test, which score, against which baseline; then what the claim says beyond it. In this lesson, you ask the same of claims about the past: who was first, and when?",
            "who": "Who wrote it matters, but it does not tell you what was measured. Which question goes to the measurement itself? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
            "size": "A big model can still score low on the test that counts. What would you want to know about the measurement? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
            "trust": "A press release is the shortest and most confident version of a claim, and the furthest from the measurement. What do you check before you believe it? See [Reading AI claims critically](/course/open/res-reading-claims?lang=en).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Who invented backpropagation? Ask three sources, and you may get three answers: 1986, 1974 or 1970. When did AI begin: in 1956, in 1950, or even earlier? History looks like a list of facts, but someone chose which facts go in, which dates count and whose names are remembered. In this lesson, you set the years that sources give side by side, find out why they differ, and learn to ask who tells the story.

    **An everyday example.** Ask two people in a family when a family tradition started. One names the year a grandparent began it, the other a later year, when the whole family joined in. Both can be right: they count a different moment. Who tells the story, and what does that person count?
    """)
    return


@app.cell(hide_code=True)
def predict_spread():
    guess_spread = L.guess(
        "backprop",
        question="Several people found or used backpropagation before it became widely known. How many years lie between the earliest of them and the paper that made it widely known?",
        options={
            "none": "None: everyone means the same year",
            "few": "About 5 years",
            "right": "About 25 years",
            "fifty": "About 50 years, from the first computers of the 1940s to the deep learning of the 1990s",
        },
        reveal="**About 25 years: 26, to be exact.** Henry Kelley used a gradient method of this kind in 1960, Seppo Linnainmaa described the calculation in 1970, Paul Werbos wrote a thesis on it in 1974, and in 1986 Rumelhart, Hinton and Williams made it widely known. Who invented it depends on what you count; in this lesson, you find out why.",
    )
    guess_spread
    return (guess_spread,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who invented backpropagation?** In 1986, David Rumelhart, Geoffrey Hinton and Ronald Williams showed in the journal Nature how backpropagation trains networks with hidden layers, and after that paper the method was widely known; the lesson *Neural networks come back: Hopfield, PDP and the prizes decades later* tells that story. But others came earlier. In 1960, the engineer Henry Kelley used a gradient method of the same kind to compute the best flight paths, step by step backward. In 1970, the Finnish student Seppo Linnainmaa described, in a master's thesis about rounding errors, how to compute all the derivatives of a long calculation in one pass backward: today this is called the reverse mode of automatic differentiation. The thesis said nothing about neural networks. In 1974, Paul Werbos finished a PhD thesis at Harvard on the method, and in 1981 applied it explicitly to neural networks. In 1985, David Parker and Yann LeCun published related work. So who invented backpropagation? It depends on what you count: the calculation, its use for neural networks, or the work that made everyone use it.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Why sources give different years.** Four reasons come back again and again.

        1. **An idea is found more than once.** Backpropagation was found several times, by people who did not always know of each other's work.
        2. **Each step has its own date.** Frank Rosenblatt described the perceptron in a report of 1957 at the Cornell Aeronautical Laboratory. In July 1958, the US Navy showed it to the press, simulated on an IBM 704, and a paper followed the same year. The Mark I, the machine itself, was built in 1959 and first shown in public on 23 June 1960. In 1948, Alan Turing and David Champernowne wrote Turochamp, a chess program that never ran on a computer in Turing's lifetime: in 1952, Turing worked out its moves by hand, on paper, in a game against a colleague.
        3. **Sources count different things.** In November 1951, Dietrich Prinz ran a chess program on the Ferranti Mark I at the University of Manchester. It could only solve mate-in-two problems: find a checkmate in two moves. In 1957, Alex Bernstein's program on an IBM 704 played whole games. So was the first chess program written in 1948, 1951 or 1957? The same goes for the first AI program: one history names Christopher Strachey's draughts program, begun in May 1951, and Prinz's chess program among "the first working AI programs", while the Logic Theorist of Allen Newell, Cliff Shaw and Herbert Simon, completed in 1956, "has been described as 'the first artificial intelligence program'".
        4. **Sources disagree about the same event.** Wikipedia's history of chess engines gives 1957 for Bernstein's program, and the Computer History Museum gives 1958. The proposal for the workshop at Dartmouth is dated 31 August 1955, and Wikipedia says the project was formally proposed on 2 September 1955.

        **When did AI begin?** The workshop at Dartmouth College in the summer of 1956 is widely considered the founding event of AI as a field. The proposal for it, written in 1955 by John McCarthy, Marvin Minsky, Nathaniel Rochester and Claude Shannon, gave the field its name. In 1950, Alan Turing asked whether machines can think, and some timelines begin in 1943, when Warren McCulloch and Walter Pitts described neurons as small logic circuits.

        **Who writes the history.** The best-known histories of AI were each written from somewhere:

        - Pamela McCorduck, a writer who taught English at Carnegie Mellon University, wrote "Machines Who Think" (1979; second edition 2004). The university paid for the book, and McCorduck interviewed many of the researchers in it.
        - Daniel Crevier, an engineering professor in Quebec who also started AI companies, wrote "AI: The Tumultuous History of the Search for Artificial Intelligence" (1993): a story of booms and busts.
        - Margaret Boden, a cognitive scientist, wrote "Mind as Machine: A History of Cognitive Science" (2006), in two volumes: AI as one part of the study of the mind.
        - Nils Nilsson, who worked for 23 years at the AI Center of SRI International and later led the computer science department at Stanford, wrote "The Quest for Artificial Intelligence" (2009): history told by someone who took part in it.

        Each one chooses what goes in the middle, whose work gets told and what counts as AI. The study of how history is written, from which sources and from whose point of view, is called **historiography**.

        **Winners and hindsight.** A history is often told by those whose ideas won, as a straight road to today. In 1931, the historian Herbert Butterfield criticized history written as a journey toward a glorious present, and called it the Whig interpretation of history. Judging the past by what we know today is **presentism**: laughing at a program of the 1950s for being slow by the standards of today, or telling the years of rules and symbols as a detour on the way to deep learning. People in 1958 or 1980 did not know what would work; to understand their choices, you need what they knew. And credit is still argued about. In 2015, Jürgen Schmidhuber wrote an overview of deep learning, and one of its goals, in its own words, was "to assign credit to those who contributed to the present state of the art"; it called itself only a snapshot of a process that is still going on.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **historiography** | hi-stor-ee-OG-ruh-fee | the study of how history is written: from which sources, what is counted and what is left out, and from whose point of view | |
        | **presentism** | PREZ-un-tiz-um | judging the past by today's knowledge and values, for example calling early AI researchers naive because we now know which ideas worked | |
        """),
        L.watch_out("A name on an idea tells you who became known for it, not always who was first. In 1980, the statistician Stephen Stigler wrote: \"No scientific discovery is named after its original discoverer.\" Stigler named the sociologist Robert K. Merton as the one who found it first, so the law keeps itself."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Comparing the years that sources give:

    1. For one invention, collect each year that a source gives, with who or what that year belongs to.
    2. Ask what each year marks: an idea, a report, a paper, a working machine, or the moment many people heard of it.
    3. Find the earliest claim, and how many years lie between the earliest and the latest.
    4. Ask who tells the story: someone who took part, a writer who knew them, or someone who came later.
    5. Read the past with what people knew then, not with what we know now.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CLAIMS` is a dictionary with five inventions as keys, such as `"chess"` and `"backpropagation"`. The value for each is another dictionary: a year for each claim, with who or what the year belongs to as its key. The cell takes the claims for backpropagation, and prints each name with its year and how many years before 1986 it came. Run the cell.
    """)
    return


@app.cell
def example_claims():
    _dates = C.CLAIMS["backpropagation"]
    for _name in _dates:
        print(_name, _dates[_name], 1986 - _dates[_name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Four claims, from 1960 to 1986: Kelley came 26 years before the paper in Nature, Linnainmaa 16 and Werbos 12. In Exercise 1, you find the earliest claim for each invention; in Exercise 2, how many years lie between the earliest claim and the latest.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_earliest():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The earliest claim

        `earliest(dates)` gets a dictionary like the ones in `C.CLAIMS`, with a year for each claim. It gives back the name of the claim with the earliest year; when two claims have the same earliest year, the first of them. `first` starts as an empty text, and `year` at 3000, later than any year in the table. The loop goes through every `name` in `dates`. Replace the `...` with a test that is true when the year of `name` is earlier than `year`, so that `first` and `year` move to this claim.

        The check calls `earliest({"Strachey": 1951, "Prinz": 1951, "Samuel": 1952})`, which should give `"Strachey"`: Strachey and Prinz both have 1951, and Strachey comes first. Then other dictionaries. The picture runs your function on all five inventions.
        """),
        L.task("Write the test that moves `first` to an earlier claim."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earliest():
    box_earliest = L.code_box("earliest", lines=9)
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
            "`dates[name]` is the year of the claim `name`, and `year` holds the earliest year found so far. The test should be true only when the year of `name` is earlier still.",
            "An earlier year is a smaller number. Which comparison is true for 1950 and 1951, and false for 1951 and 1951, so that a later claim with the same year leaves `first` alone?",
            "`        if ___:`",
        ],
        why="`if dates[name] < year:` moves `first` only to a claim earlier than every claim before it, so a later claim with the same year leaves `first` alone. For backpropagation, that gives Kelley, 1960.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spread():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How far apart

        `spread(dates)` gives back how many years lie between the earliest and the latest claim in `dates`. `years` is a list of all the years in `dates`, from earliest to latest: the list comprehension takes the year of each `name`, and `sorted` puts them in order. Replace the `...` with the latest year minus the earliest, both taken from `years`.

        The check calls `spread({"Bernstein": 1957, "Turing & Champernowne": 1948, "Prinz": 1951, "Shannon": 1950})`, which should give `9`: from 1948 to 1957. Then other dictionaries. The picture runs your function on all five inventions.
        """),
        L.task("Write the latest year minus the earliest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread():
    box_spread = L.code_box("spread", lines=4)
    box_spread
    return (box_spread,)


@app.cell(hide_code=True)
def check_spread(box_spread):
    result_spread = L.check("spread", box_spread.value)
    result_spread
    return (result_spread,)


@app.cell(hide_code=True)
def hints_spread():
    L.hints(
        "spread",
        [
            "`years` is in order, so the earliest year is its first item and the latest its last. Which index gives the first item of a list, and which the last, whatever its length?",
            "Take the latest year minus the earliest, so that the answer is a number of years above zero: from 1948 to 1957 is 9.",
            "`    return ___`",
        ],
        why="`return years[-1] - years[0]` takes the last item of the sorted list, the latest year, minus the first, the earliest. For backpropagation, 1986 minus 1960 gives 26.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_presentism():
    mo.md(r"""
    ### Exercise 3. Reading the past

    Four sentences about the history of AI.
    """)
    return


@app.cell(hide_code=True)
def choice_presentism_cell():
    choice_presentism = L.choice(
        "presentism",
        question="Which of these sentences about the history of AI is presentism?",
        options={
            "dates": "Sources give different years for backpropagation, from 1960 to 1986",
            "right": "Rosenblatt was naive, since we now know that one layer is not enough",
            "credit": "Werbos described the method in 1974, and it was widely known after 1986",
            "context": "In 1958, few people had ever seen a machine learn anything, so big promises sounded possible to many",
        },
        correct="right",
        why={
            "right": "That is presentism: it judges 1958 with what came out later. In 1958, nobody knew yet how far one layer would go, and the sentence says more about today than about Rosenblatt.",
            "dates": "That only reports what sources say, without judging anyone. Which sentence judges a person in the past by what we know now?",
            "credit": "That puts two events in order, as they happened. Which sentence judges someone in the past with knowledge from later?",
            "context": "That reads 1958 with what people knew in 1958: the opposite of presentism. Which sentence uses the knowledge of today to judge the past?",
        },
    )
    choice_presentism
    return (choice_presentism,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Hype, winters and bubbles](/course/open/hist-hype-cycles?lang=en), you measured waves of promise and disappointment; in this lesson, you asked who tells such a history, and why the years in it differ. The questions of [Reading AI claims critically](/course/open/res-reading-claims?lang=en), what was measured and against what, work for the past too: what does this year mark, and who says so? In the next lesson, *Ideas from the Low Countries: shortest paths, ants and probabilistic logic*, you meet three ideas from the Netherlands and Belgium that AI uses today.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_presentism, result_earliest, result_spread):
    L.wrap_up(result_earliest, result_spread, choice_presentism)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
