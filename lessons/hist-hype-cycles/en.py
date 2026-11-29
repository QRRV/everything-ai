# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-hype-cycles. Route: course/route/lessen/mens.yaml. Checks, the series and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-hype-cycles", "en")
    C = L.checks   # the series from Google Books, the course's functions, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en) and [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="What changed in the statistical turn, from the late 1980s on?",
        options={
            "rules": "Rules got longer, written by more experts at once",
            "right": "AI turned from rules written by hand to probabilities counted from data",
            "brain": "Computers began to copy the brain",
            "money": "Companies stopped paying for AI, and only universities went on with it, still with rules written by hand",
        },
        correct="right",
        why={
            "right": "Speech recognition, translation and spam filters began to count in data, and got better with more of it. In this lesson, you look at the waves of hope and disappointment around such turns.",
            "rules": "More rules made the trouble worse, since every rule still came from a person. What did speech recognition at IBM use instead? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
            "brain": "Networks inspired by the brain are a different story. What took the place of rules in speech recognition and translation? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
            "money": "Companies kept paying: from 2006, Google's translation service ran on statistics. What took the place of the rules? See [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_plot():
    quick_plot = L.choice(
        "quick-plot",
        question="`years` and `values` are two lists of the same length. Which line draws `values` over the years as a line chart?",
        options={
            "flip": "`plt.plot(values, years)`",
            "bar": "`plt.bar(years)`",
            "right": "`plt.plot(years, values)`",
            "scatter": "`plt.scatter(years, values)`",
        },
        correct="right",
        why={
            "right": "`plt.plot` takes the x values first, here the years along the bottom, then the y values, and joins the points with a line. In the worked example of this lesson, it draws 70 years of a real series.",
            "flip": "That puts the values along the bottom and the years up the side. Which list goes first: the one along the bottom, or the one up the side? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
            "bar": "`plt.bar` draws bars, and needs a height for each bar as well as its place. Which function joins points with a line? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
            "scatter": "A scatter plot draws loose points, for pairs of measurements without an order. Years have an order: which kind of chart joins them with a line? See [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en).",
        },
    )
    quick_plot
    return (quick_plot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    AI is in the news every day: new models, big promises, and more money than ever. It has been like this before. Twice, AI was going to change everything within a few years, and twice the promises did not come true, the money dried up, and for years few people wanted to hear about AI: the AI winters. In this lesson, you measure such a rise and fall in real data, and see what a pattern from the past can and cannot tell you about today.

    **An everyday example.** A new game, an app or a gadget: for a few weeks everyone talks about it, and it seems it will change everything. Then the talk dies down, some people are disappointed, and a few years later the part that lasted is simply used, without any fuss. Does the same happen to a whole field, such as AI?
    """)
    return


@app.cell(hide_code=True)
def predict_fall():
    guess_fall = L.guess(
        "fall",
        question="In 1989, books in English printed the phrase *artificial intelligence* about 5,900 times in every billion two-word phrases: more often than ever before. How far had that fallen at its lowest point, years later?",
        options={
            "tenth": "About a tenth: to about 5,300",
            "third": "About a third: to about 3,900",
            "right": "More than half: to about 2,400",
            "rose": "It did not fall at all: AI stayed in the news, and books printed the phrase more often every year",
        },
        reveal="**More than half.** The lowest point came in 2012, 59% below 1989, and only then did the phrase begin to rise again. In Exercise 1, you work out that fall year by year; in Exercise 2, you find the year of the lowest point yourself.",
    )
    guess_fall
    return (guess_fall,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Promises.** In July 1958, The New York Times reported that the US Navy had shown "the embryo of an electronic computer" which, the Navy expected, "will be able to walk, talk, see, write, reproduce itself and be conscious of its existence": the perceptron of Frank Rosenblatt. The same year, Herbert Simon and Allen Newell predicted "that within ten years a digital computer will be the world's chess champion". It took until 1997, when IBM's Deep Blue beat the world champion, Garry Kasparov. In 1967, Marvin Minsky wrote that "within a generation" the problems of creating artificial intelligence "will be substantially solved".

        **The first winter.** The results lagged behind the promises. In 1969, the US Congress passed the Mansfield Amendment: military money could only go to research with "a direct and apparent relationship to a specific military function", so AI researchers now had to show results soon. In 1971, DARPA, the research agency of the US military, began a five-year program on computers that understand speech, at about 3 million dollars a year; by 1976 the best system met the program's goals, but DARPA did not pay for a follow-up. In 1973, the mathematician James Lighthill reviewed AI for the British Science Research Council: "In no part of the field have the discoveries made so far produced the major impact that was then promised." Methods that worked on small problems broke down on real ones, where the number of possibilities grew too fast. After the report, Britain stopped funding AI research at most of its universities.

        **The second wave, and the second winter.** In the early 1980s, expert systems brought the money back. In 1982, Japan began its Fifth Generation project, a ten-year plan for intelligent computers, and in 1983 DARPA began its Strategic Computing Initiative, which planned to spend a billion dollars over ten years. In August 1984, at the AAAI conference in Austin, Texas, a panel called "The Dark Ages of AI" warned that expectations had grown too high. Researchers began to speak of an "AI winter", after "nuclear winter". Then it came. In 1987, the market for Lisp machines, computers built to run AI programs, collapsed: ordinary desktop computers had become cheaper and fast enough. From 1987, DARPA cut its money for AI deeply, and in 1992 the ten years of Japan's Fifth Generation plan ran out, far short of what the project had promised.

        **The pattern.** Both times, the same steps: big promises, money pouring in, results that lag behind, disappointment, and then a winter, until a new idea starts the next wave. In 1995, Jackie Fenn, an analyst at the research firm Gartner, began describing a pattern like this as the **hype cycle**: a new technology rises to a peak of inflated expectations, falls into a trough of disillusionment, and then climbs slowly to a plateau of real use. Gartner names five phases. For AI, the trough was a winter.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Bubbles.** Money can run ahead of results in a market too. In the late 1990s, investors poured money into companies on the internet, many of which had never made a profit. On 10 March 2000, the NASDAQ Composite, an index full of technology shares, closed at a record 5,048.62. On 9 October 2002, it closed at about 1,114: of every 100 dollars of value at the top, about 78 were gone. This was the dot-com bubble, and the index took until April 2015 to set a new record. Yet the internet itself did not go away.

        **Today.** From 2012 on, deep learning started a new wave, and after ChatGPT appeared at the end of 2022, money poured into AI on a large scale. Whether this wave is a bubble is debated; the lesson *An investment wave or a bubble?* looks at the arguments. A pattern from the past does not tell you what comes next. A saying often attributed to the American futurist Roy Amara puts it like this: "We tend to overestimate the effect of a technology in the short run and underestimate the effect in the long run." The internet after 2002 is an example of the second half.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **hype cycle** | HYPE SY-kul | a pattern in which a new technology first draws inflated expectations, then disappoints, and only later finds realistic uses; named after a chart by the research firm Gartner | |
        | **bubble** | | prices that rise far above what the things bought are worth, since people expect them to rise further, until they fall | |
        """),
        L.watch_out("The hype cycle is a picture, not a law: one analysis by The Economist (2024) estimated that only about one in five breakthrough technologies goes through the full cycle. And a count of words in books measures attention, not money: in the worked example, look for the first winter."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Measuring a rise and fall in a yearly series:

    1. Put the years in one list and the values in another, in the same order.
    2. Draw the values over the years, to see the shape.
    3. For each year, keep the highest value so far, and work out how far this year lies below it, as a share of it: 0 at a new peak, 0.5 when half of it is gone.
    4. Find the peak, then the lowest value after it: the bottom of the fall, and its year.
    5. Set the years beside what happened, and ask what the series measures: words in books, money, or something else.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.YEARS` holds the years from 1950 to 2019, and `C.PER_BILLION` how often books in English printed the phrase *artificial intelligence* in each of those years, in every billion two-word phrases, upper and lower case together. Each value is the average of seven years around it, so that the line is smooth. The numbers come from the [Google Books Ngram Viewer](https://books.google.com/ngrams), which counts words in millions of books. The cell finds the year with the highest value, and draws the series. Run the cell.
    """)
    return


@app.cell
def example_peak():
    import matplotlib.pyplot as plt

    _top = 0
    for _i in range(len(C.YEARS)):
        if C.PER_BILLION[_i] > C.PER_BILLION[_top]:
            _top = _i
    print(C.YEARS[_top], C.PER_BILLION[_top])

    plt.plot(C.YEARS, C.PER_BILLION)
    plt.title("artificial intelligence in books")
    plt.xlabel("year")
    plt.ylabel("per billion two-word phrases")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The loop keeps `_top`, the index of the highest value so far, and moves it whenever a year is higher: the peak is 1989, at 5,921 per billion. The chart shows a slow rise from the 1950s, a steep climb with the expert systems of the early 1980s, the peak, and a long fall. And the first winter? In the 1970s, the line keeps rising: books went on writing about AI while the money for research was cut. In Exercise 1, you measure the fall; in Exercise 2, you find its bottom.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_drops():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. How far below the top

        `drops(values)` gets a list of values, one per year, and gives back a list with one number per year: how far that year lies below the highest value so far, as a share of that highest value. `result` starts empty, and `highest` starts at the first value. The loop goes through the values, and each `v` that is higher than `highest` becomes the new `highest`. Replace the `...` with how far `v` lies below `highest`, as a share of `highest`, so that `append` adds it to `result`: 0 when `v` is a new peak, 0.5 when half of the peak is gone.

        The check calls `drops([2, 4, 2, 1, 5])`, which should give `[0.0, 0.0, 0.5, 0.75, 0.0]`. Then other lists. The picture runs your function on the real series.
        """),
        L.task("Write how far `v` lies below `highest`, as a share of `highest`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drops():
    box_drops = L.code_box("drops", lines=9)
    box_drops
    return (box_drops,)


@app.cell(hide_code=True)
def check_drops(box_drops):
    result_drops = L.check("drops", box_drops.value)
    result_drops
    return (result_drops,)


@app.cell(hide_code=True)
def hints_drops():
    L.hints(
        "drops",
        [
            "`result` gets one number per year from `append`. That number is a share: how much of `highest` is gone when the value is `v`. For a fall, it lies between 0 and 1.",
            "First the fall itself: the highest value minus the value now. Then divide it by the highest value, with brackets around the fall, since Python divides before it subtracts.",
            "`        result.append(___)`",
        ],
        why="`result.append((highest - v) / highest)` takes the fall, `highest - v`, and divides it by the highest value: 2 below a peak of 4 gives 0.5, half of it. At a new peak, `v` is `highest`, and the fall is 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bottom():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The bottom of the fall

        `bottom(values, start)` gives back the index of the lowest value from index `start` on; when two values are equally low, the first of them. `best` starts at `start`, and the loop goes through every index `i` from `start` to the end of the list, with `range` and `len`. Replace the `...` with a test that is true when the value at index `i` is lower than the value at index `best`, so that `best` moves there.

        The check calls `bottom([5, 9, 4, 2, 2, 6], 1)`, which should give `3`: from index 1 on, the lowest value is 2, first at index 3. Then other lists. The picture calls `bottom` on the real series, from the peak of 1989.
        """),
        L.task("Write the test that moves `best` to a lower value."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bottom():
    box_bottom = L.code_box("bottom", lines=7)
    box_bottom
    return (box_bottom,)


@app.cell(hide_code=True)
def check_bottom(box_bottom):
    result_bottom = L.check("bottom", box_bottom.value)
    result_bottom
    return (result_bottom,)


@app.cell(hide_code=True)
def hints_bottom():
    L.hints(
        "bottom",
        [
            "`best` holds the index of the lowest value found so far, and `values[best]` holds that value. The test should be true only when the value at index `i` is lower still.",
            "When two values are equally low, the test should be false, so that `best` stays at the first of them. Which comparison of two numbers is false when they are equal?",
            "`        if ___:`",
        ],
        why="`if values[i] < values[best]:` moves `best` only to a value lower than every value before it, so `best` ends at the first lowest value. On the real series, from 1989 on, that is 2012.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pattern():
    mo.md(r"""
    ### Exercise 3. What the pattern tells you

    Back to today.
    """)
    return


@app.cell(hide_code=True)
def choice_pattern_cell():
    choice_pattern = L.choice(
        "pattern",
        question="Since 2014, books print *artificial intelligence* more often again, and since the end of 2022, money has poured into AI. What do the two winters of the past tell you about today?",
        options={
            "winter": "A third winter will come soon, since it happened twice before",
            "nothing": "Nothing at all: the past says nothing about today",
            "right": "To check the promises against the results closely, without forecasting a winter",
            "different": "That there can be no winter this time, since the technology works now and millions of people use it every day",
        },
        correct="right",
        why={
            "right": "The pattern is a reason to look closely: which promises are made, how much money goes in, and whether the results keep up. It is not a forecast: the internet kept growing after the dot-com bubble burst.",
            "winter": "Twice is not a law, and the hype cycle is a picture, not a forecast. What could a pattern from the past still be good for?",
            "nothing": "The past does not forecast, but it shows what to look for: promises, money and results. What can you check, now that you know the two winters?",
            "different": "Expert systems worked too, and companies used them every day, before the boom ended. What does a technology that works not rule out?",
        },
    )
    choice_pattern
    return (choice_pattern,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The statistical turn: from rules to counting](/course/open/hist-statistical-turn?lang=en), counting in data took over from rules, from the late 1980s on, right through the second winter; in this lesson, you saw the waves of promise and disappointment around such turns, and measured one in a real series with the charts of [Drawing numbers: line, scatter and bar charts](/course/open/py-plotting?lang=en). In the next lesson, *Who writes the history of AI?*, you ask who decides how this history is told, and why the same years can look like a winter to one person and like progress to another.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_pattern, result_bottom, result_drops):
    L.wrap_up(result_drops, result_bottom, choice_pattern)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
