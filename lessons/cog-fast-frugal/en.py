# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-fast-frugal. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-fast-frugal", "en")
    C = L.checks   # the course's take-the-best, its tree and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Losses weigh more: prospect theory](/course/open/cog-prospect-theory?lang=en) and [Tables with pandas](/course/open/data-pandas?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_prospect():
    quick_prospect = L.choice(
        "quick-prospect",
        question="In prospect theory, how heavily does a loss of 100 weigh against a gain of 100?",
        options={
            "same": "Just as heavily",
            "half": "Half as heavily",
            "right": "About 2.25 times as heavily",
            "expected": "Exactly as heavily as the expected value says, since a loss and a gain of the same size cancel out",
        },
        correct="right",
        why={
            "right": "Right: Tversky and Kahneman measured a loss aversion of 2.25. People do not weigh everything as a rule of expected value would; in this lesson, you see that a simple rule can still choose well.",
            "same": "That is what the expected value does. Which factor did Tversky and Kahneman measure for losses? See [Losses weigh more: prospect theory](/course/open/cog-prospect-theory?lang=en).",
            "half": "A loss weighs more than a gain, not less. By which factor? See [Losses weigh more: prospect theory](/course/open/cog-prospect-theory?lang=en).",
            "expected": "The expected value treats them alike, and people do not. Which factor did Tversky and Kahneman measure for losses? See [Losses weigh more: prospect theory](/course/open/cog-prospect-theory?lang=en).",
        },
    )
    quick_prospect
    return (quick_prospect,)


@app.cell(hide_code=True)
def quick_check_pandas():
    quick_pandas = L.choice(
        "quick-pandas",
        question="`towns` is a DataFrame with a column `eredivisie` of 0 and 1. What does `towns[towns[\"eredivisie\"] == 1]` give?",
        options={
            "column": "The column `eredivisie`",
            "right": "The rows where `eredivisie` is 1, with all their columns",
            "mask": "`True` or `False` for each row",
            "count": "The number of rows where `eredivisie` is 1, since a mask between square brackets counts the rows it keeps",
        },
        correct="right",
        why={
            "right": "Right: the mask inside the square brackets keeps whole rows. In this lesson, you keep the rows of two municipalities this way.",
            "column": "One column comes from its name between the square brackets. What does a mask between them keep? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "mask": "That is what `towns[\"eredivisie\"] == 1` alone gives. What happens when that mask goes between the square brackets of the DataFrame? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "count": "A mask does not count; it keeps rows. How would you then get the number of rows? See [Tables with pandas](/course/open/data-pandas?lang=en).",
        },
    )
    quick_pandas
    return (quick_pandas,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Doctors, pilots and firefighters often decide quickly, with only part of the information. *Heuristics and biases* treated such rules of thumb as sources of error. Another view says that a simple rule that ignores most of the information can predict as well as a model that weighs all of it, and on new cases sometimes better. That matters for AI as well: a model that follows its data closely can do worse on new data than a simpler one, and a short rule that a doctor can follow and check is easier to trust. In this lesson, you meet ecological rationality, take-the-best and fast-and-frugal trees. With Python, you write take-the-best for the question which of two Dutch municipalities has more inhabitants, and the fast-and-frugal tree of a hospital.

    **An everyday example.** In a city you do not know, you pick the restaurant with people inside and stop looking, instead of reading every menu and every review.
    """)
    return


@app.cell(hide_code=True)
def predict_new():
    guess_new = L.guess(
        "new",
        question="Two methods learn from 16 of the 32 largest Dutch municipalities which cues go with many inhabitants: take-the-best, which looks at one cue at a time, and a model that weighs all four cues. Then both choose, for pairs of the other 16, which one has more inhabitants. Which one chooses right more often? Answer before you think it through.",
        options={
            "weights": "The model that weighs all cues, by a wide margin",
            "right": "Take-the-best",
            "same": "Both exactly as often",
            "coin": "Neither does better than a coin, since 16 municipalities are too few to learn anything from",
        },
        reveal="**Take-the-best.** In the lesson's own computation, averaged over 200 random ways of splitting the municipalities, take-the-best chose right in 67.7% of the pairs of the other 16, and the model that weighs all cues in 62.0%. Gerd Gigerenzer and Daniel Goldstein, who compared such methods on German cities, wrote: \"To our surprise, the Take The Best algorithm drew as many correct inferences as any of the other algorithms, and more than some.\"",
    )
    guess_new
    return (guess_new,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Which city is larger?** In 1996, the psychologists Gerd Gigerenzer and Daniel Goldstein asked questions such as "Which city has a larger population? (a) Hamburg (b) Cologne." "The environment was the set of all cities in Germany with more than 100,000 inhabitants (83 cities after German reunification), with population as the target variable." That makes 3,403 pairs. A person seldom knows the numbers of inhabitants, but often knows cues: whether a city is the national capital, has a team in the top soccer league, or has a university. The validity of a cue is how often it points to the larger city, counted over the pairs in which one city has the cue and the other does not: 100% for the national capital, 87% for a soccer team and 71% for a university.

        **Take the best, ignore the rest.** Their heuristic, **take-the-best**, follows the policy "take the best, ignore the rest." It looks at the cues from the highest validity to the lowest, and "If the cue discriminates, then stop searching for cue values." It chooses the city that has the cue, and "If no cue discriminates, then choose randomly." It adds nothing up: one good reason decides. Gigerenzer and Goldstein compared it with methods that weigh all cues, such as a multiple regression, a linear regression on all the cues at once. On average over their tests, take-the-best chose right in 65.8% of the pairs, the regression in 65.7%, and tallying, which counts the cues each city has, in 65.6%.

        **The 32 largest Dutch municipalities.** The lesson's own version uses the 32 Dutch municipalities with more than 100,000 inhabitants on 1 January 2025, from Statistics Netherlands (CBS): 496 pairs, and four cues. They are the national capital (only Amsterdam, validity 100%), a club in the Eredivisie of 2024-25 (77.3%), the seat of a university (75.3%) and a provincial capital (65.2%). Over all pairs of the 32, take-the-best chooses right in 70.5% of the pairs, counting the cues in 70.2%, and a linear regression on the four cues, fitted on the same 32, in 71.1%. Take-the-best looks up 2.73 of the 4 cues per pair on average. The picture follows it for Breda and Haarlem.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Fitting and predicting.** Choosing among the cases a model was fitted on is easier than choosing among new ones. Gigerenzer and Henry Brighton (2009) describe 20 studies of Czerlinski and colleagues (1999), in which "the model was fitted to one half of the data and tested on the other half". "Averaged across all data sets, tallying achieved a higher predictive accuracy than multiple regression." And: "Regression tended to overfit the data." Its weights also follow chance patterns of the half it was fitted on; *Overfitting and underfitting*, a later lesson, is about this. Take-the-best "looks up, on average, only 2.4 cues", and "inferences relying on one good reason were more accurate than both multiple regression and tallying." The Dutch municipalities show the same pattern: fitted on 16 and tested on the other 16, averaged over 200 random splits, the linear regression chooses right in 62.0% of the pairs, take-the-best in 67.7%, and counting in 70.2%.

        **Ecological rationality.** Gigerenzer and Goldstein start from Herbert Simon: "Simon (1956, 1982) argued that information-processing systems typically need to satisfice rather than optimize." To satisfice is to stop at the first option that is good enough. "Let us stress that Simon's notion of bounded rationality has two sides, one cognitive and one ecological." Bounded rationality means choosing as well as you can within limits on time, memory and information. Gigerenzer and Brighton add: "Heuristics are efficient cognitive processes that ignore information." The study of **ecological rationality** "examines in which environments a given strategy succeeds or fails, and why". In their words: "The rationality of heuristics is therefore ecological, not logical." In the lesson's own reading, take-the-best fits an environment in which the best cue is much better than the rest; where several weaker cues together often outweigh it, adding them up does better.

        **A tree in the hospital.** Green and Mehr (1997) studied how doctors in a 100-bed rural community hospital sent 292 patients with suspected acute ischemic heart disease, a heart attack or the threat of one, either to the coronary care unit (CCU) or to a regular nursing bed. A heart disease predictive instrument gave them a probability, computed from several factors. Green and Mehr call their simple rule take the best too: it is positive "if the patient has: (1) ST segment changes, or (2) a chief complaint of chest pain", in the second case "plus any one other factor." ST segment changes are a sign on the ECG, the trace of the heart's electrical activity. Written as three questions, each with an exit, the rule is a **fast-and-frugal tree**: "A characteristic property of fast-and-frugal trees is that, for each question, there is at least one possible answer that leads to an exit." Green and Mehr found that "Explicit probability calculation was not necessary in order to change decision-making." And: "Teaching simple decision-making strategies might effectively reduce unnecessary CCU utilization."
        """),
        mo.Html(C.tree_picture(L.lang)),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **ecological rationality** | ee-kuh-LOJ-i-kul rash-uh-NAL-i-tee | the view that how good a decision strategy is depends on the environment it is used in: a simple heuristic that ignores information can be the better choice where its structure fits the structure of that environment | — |
        | **take-the-best** | TAYK thuh BEST | a heuristic for choosing which of two options has more of something: look at yes-or-no cues one at a time, from the most valid to the least, stop at the first cue on which the two differ, and choose the option that has it; when no cue differs, guess | `take_the_best(a, b)` |
        | **fast-and-frugal tree** | FAST and FROO-gul TREE | a rule for a decision that asks one yes-or-no question at a time, with an exit at every question: at least one answer to each question ends in a decision, so the rule stops as soon as it can | `place(st, pain, other)` |
        """),
        L.watch_out("Less is not always more. Gigerenzer and Brighton write that \"the term less-is-more does not mean that the less information one uses, the better the performance.\" Which method wins depends on the environment: on the new Dutch municipalities, counting does best, and in the 20 studies, take-the-best did."),
        L.watch_out("Validity here belongs to a cue: how often it points the right way when it differs. In research methods, validity means whether a measurement measures what it should."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose with take-the-best which of two has more of something:

    1. Pick yes-or-no cues, and a set of cases with a known answer.
    2. Count for each cue, over the pairs in which it differs, how often the one with the cue has more: that share is its validity.
    3. Order the cues from the highest validity to the lowest.
    4. For a new pair, look at the cues in that order, and stop at the first on which the two differ.
    5. Choose the one with the cue; when no cue differs, guess.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 3 to 5 of the recipe for Breda and Haarlem, with the table of the 32 municipalities in `data/dutch-municipalities-2025.csv`. The list `cues` holds the four cues in the order of their validity, and `iloc[0]` takes the one row that a mask keeps. The loop stops with `break` at the first cue that differs, and the last line prints the numbers of inhabitants, to check the choice. Run the cell.
    """)
    return


@app.cell
def example_towns():
    import pandas as pd

    towns = pd.read_csv("data/dutch-municipalities-2025.csv")
    print(towns.shape)
    cues = ["national_capital", "eredivisie", "university", "provincial_capital"]
    breda = towns[towns["municipality"] == "Breda"].iloc[0]
    haarlem = towns[towns["municipality"] == "Haarlem"].iloc[0]
    for cue in cues:
        print(cue, breda[cue], haarlem[cue])
        if breda[cue] != haarlem[cue]:
            break
    print(breda["population"], haarlem["population"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The table has 32 rows and 7 columns, `(32, 7)`. The first cue is the same for both, `0` and `0`, so the loop goes on. At the second, Breda has a club in the Eredivisie and Haarlem does not, so take-the-best stops and chooses Breda, without looking at the last two cues. Breda has `188779` inhabitants and Haarlem `168743`: the choice is right. Counting would find one cue for each, the club for Breda and the provincial capital for Haarlem, and guess. In Exercise 1, you write take-the-best as a function.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_ttb():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Take-the-best

        `take_the_best(a, b)` gets the cue values of two municipalities as lists `a` and `b` of 0 and 1, in the order of validity. It gives back `"a"` or `"b"` for the one that take-the-best chooses, or `"guess"` when no cue differs. The `for` loop goes through the places `i` of the cues, with `range` and `len`, and the first `if` stops when `a` has the cue and `b` does not. Replace the `...` with the test that stops for `b`.

        The check calls `take_the_best([0, 0, 0, 1], [0, 1, 0, 0])`, Haarlem against Breda, which should give `"b"`, `take_the_best([0, 1, 1, 0], [0, 1, 0, 1])`, Tilburg against Zwolle, which should give `"a"`, and `take_the_best([0, 1, 1, 1], [0, 1, 1, 1])`, Utrecht against Groningen, which should give `"guess"`. Then other lists, some with more or fewer cues. The picture runs your function on all pairs of the 32 municipalities and on new municipalities, beside counting and weighing all cues.
        """),
        L.task("Write the test that stops for b."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ttb():
    box_ttb = L.code_box("ttb", lines=8)
    box_ttb
    return (box_ttb,)


@app.cell(hide_code=True)
def check_ttb(box_ttb):
    result_ttb = L.check("ttb", box_ttb.value)
    result_ttb
    return (result_ttb,)


@app.cell(hide_code=True)
def hints_ttb():
    L.hints(
        "ttb",
        [
            "Take-the-best stops for `b` when `b` has the cue and `a` does not. With cues of 0 and 1, compare `b[i]` with `a[i]`, the two values at place `i`, the way the first `if` does for `a`.",
            "Check by hand with the second call: at place 0, both values are 0, and at place 1, both are 1, so the function goes on; at place 2, `a` has 1 and `b` has 0, and the first `if` gives back `\"a\"`. The second `if` should be true only when the two values are the other way round.",
            "`        if ___:`",
        ],
        why="`b[i] > a[i]` is true only when `b` has the cue and `a` does not: then the cue differs, and take-the-best stops and chooses `b`. When the two values are equal, the loop goes on to the next cue.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The tree of the coronary care unit

        `place(st, pain, other)` follows the tree of Green and Mehr for one patient. `st` is 1 when the ECG shows ST segment changes, `pain` is 1 when chest pain is the main complaint, and `other` is 1 when at least one other factor is present; each is 0 otherwise. It gives back `"ccu"` for the coronary care unit or `"bed"` for a regular bed. The first question and the third are already there. Replace the `...` with the condition of the second exit.

        The check calls `place(1, 0, 0)`, which should give `"ccu"`, `place(0, 1, 1)`, which should give `"ccu"`, and `place(0, 1, 0)`, which should give `"bed"`. Then the other kinds of patient. The picture shows, for all 8 kinds, where your tree sends the patient.
        """),
        L.task("Write the condition of the second exit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=9)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "The second question of the tree is whether chest pain is the main complaint, and the answer that leads straight to a regular bed is no. `pain` is 1 for yes and 0 for no. Write the condition with `pain`.",
            "Check by hand with the third call, `place(0, 1, 0)`: no ST changes, so the first question sends the patient on; chest pain, so the second question sends the patient on as well; no other factor, so the last line gives back `\"bed\"`.",
            "`    if ___:`",
        ],
        why="`pain == 0` is true for a patient whose main complaint is not chest pain: that answer is an exit of its own, to a regular bed, whatever the other factors.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.md(r"""
    ### Exercise 3. Where take-the-best fits

    Use the idea of ecological rationality on the cues themselves.
    """)
    return


@app.cell(hide_code=True)
def choice_where_cell():
    choice_where = L.choice(
        "where",
        question="In which environment would you expect take-the-best to do worst against a model that weighs all cues?",
        options={
            "few": "When there are few cases to fit the weights on",
            "right": "When the cues are about equally good, and two weaker cues together often outweigh the best one",
            "fast": "When a decision has to be made quickly",
            "spread": "When one cue is far better than all the others, and the weaker cues seldom point the other way when it differs, even taken together",
        },
        correct="right",
        why={
            "right": "Right: take-the-best stops at the first cue that differs, so it never sees two weaker cues that point the other way. Where the cues are about equally good, adding them up does better; where one cue stands out, stopping costs little. That is ecological rationality: the question is where a strategy fits.",
            "few": "With few cases, the weights of a model follow chance patterns, as on the 16 municipalities of this lesson, and a simple rule loses little. Where would stopping at one cue cost the most?",
            "fast": "Little time favors a rule that stops early; it says nothing about how often its choices are right. Where would stopping at one cue cost the most?",
            "spread": "Then the best cue is almost always right, and take-the-best looks at it first. Where would stopping at one cue cost the most?",
        },
    )
    choice_where
    return (choice_where,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Losses weigh more: prospect theory](/course/open/cog-prospect-theory?lang=en), people departed from the rule of expected value; this lesson asks where a simple rule is the better tool. With [Tables with pandas](/course/open/data-pandas?lang=en), you read the table of municipalities and kept the rows of Breda and Haarlem with a mask. *Heuristics and biases* showed heuristics as sources of error, and *Overfitting and underfitting* explains why the weights of a model can follow chance. In *Memory systems: from a moment to a lifetime*, you see how people keep what they know, such as the cues of this lesson.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_where, result_place, result_ttb):
    L.wrap_up(result_ttb, result_place, choice_where)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
