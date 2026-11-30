# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-heuristics-biases. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-heuristics-biases", "en")
    C = L.checks   # the course's share_fallacy and share_right, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    A question about [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), and one about [Conditional probability](/course/open/prob-conditional?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_experiments():
    quick_experiments = L.choice(
        "quick-experiments",
        question="In the experiment of Shepard and Metzler, the reaction time grew in a straight line with the angle between two drawings. What does that line show?",
        options={
            "proof": "That people turn a picture in their head",
            "right": "That the result fits turning a picture in the head, without proving it",
            "nothing": "Nothing about the mind",
            "speed": "That every person turns pictures in the head at exactly 60 degrees per second, as the line of the average shows",
        },
        correct="right",
        why={
            "right": "Right: behavior gives clues, and another explanation, such as more eye movements, can predict the same line. In this lesson, the clues come from mistakes in judgment.",
            "proof": "The line fits mental rotation, but more eye movements would predict the same line. Can a line prove which of the two explanations is right? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "nothing": "The line says how much work the task takes, at the level of the steps of a mind. What does a reaction time give a clue about? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
            "speed": "Roughly 60 degrees per second was an average, and people ranged from 4 to 6 seconds at 180 degrees. Do all people turn at the same speed? See [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en).",
        },
    )
    quick_experiments
    return (quick_experiments,)


@app.cell(hide_code=True)
def quick_check_conditional():
    quick_conditional = L.choice(
        "quick-conditional",
        question="Of 1000 people, 40 are bank tellers, and 10 of those 40 are active feminists. What is P(feminist | bank teller)?",
        options={
            "flip": "40 / 10 = 4",
            "right": "10 / 40 = 0.25",
            "all": "10 / 1000 = 0.01",
            "tellers": "40 / 1000 = 0.04, the share of bank tellers among all 1000 people",
        },
        correct="right",
        why={
            "right": "Right: you count only among the 40 bank tellers, and 10 of them are feminists. In this lesson, this number shows why one judgment can never be right.",
            "flip": "A probability is never above 1. Among which people do you count the feminists? See [Conditional probability](/course/open/prob-conditional?lang=en).",
            "all": "10 / 1000 is the probability of bank teller and feminist among all people. Among which people does the condition tell you to count? See [Conditional probability](/course/open/prob-conditional?lang=en).",
            "tellers": "40 / 1000 is P(bank teller), with nothing about feminists in it. Which part of the 40 is feminist? See [Conditional probability](/course/open/prob-conditional?lang=en).",
        },
    )
    quick_conditional
    return (quick_conditional,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    People rarely work out a probability; they judge, quickly and mostly well. In the 1970s, Amos Tversky and Daniel Kahneman showed that those quick judgments follow a few shortcuts, and that the shortcuts go wrong in ways you can predict. That matters for AI twice over. The people who build AI, label its data and read its answers judge with the same shortcuts. And a language model learns from text that people wrote: in a test of GPT-3, it made one of the classic mistakes "just like people". In this lesson, you meet four of these shortcuts and the mistakes they lead to, and you measure two of the mistakes with Python.

    **An everyday example.** A shop puts "was 199, now 99" on a price tag. The 199 tells you nothing about what the thing is worth, yet 99 now feels cheap. That first number does the work.
    """)
    return


@app.cell(hide_code=True)
def predict_linda():
    guess_linda = L.guess(
        "linda",
        question="\"Linda is 31 years old, single, outspoken and very bright.\" A philosophy major, deeply concerned as a student with discrimination and social justice, and at anti-nuclear demonstrations. Which is more probable?",
        options={
            "equal": "Both are equally probable",
            "both": "Linda is a bank teller and is active in the feminist movement",
            "right": "Linda is a bank teller",
            "unknown": "That cannot be said, since nothing in the description says anything about the job Linda has now or had before",
        },
        reveal="**Linda is a bank teller.** Every feminist bank teller is a bank teller, so the second option can never be more probable than the first. Yet in 1983, of 142 students, \"85% of respondents indicated that T&F was more probable than T\": bank teller and feminist above bank teller alone.",
    )
    guess_linda
    return (guess_linda,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Shortcuts.** In 1974, Tversky and Kahneman wrote in the journal Science: "This article shows that people rely on a limited number of heuristic principles". A heuristic is a rule of thumb: a quick way to an answer that skips the full working out. "In general, these heuristics are quite useful, but sometimes they lead to severe and systematic errors." Such a systematic error is a **cognitive bias**: not a slip that goes one way today and the other way tomorrow, but a pull in the same direction, in many people.

        **What comes to mind.** "There are situations in which people assess the frequency of a class or the probability of an event by the ease with which instances or occurrences can be brought to mind." "This judgmental heuristic is called availability." Tversky and Kahneman asked: "Is it more likely that the word starts with r or that r is the third letter?" "Because it is much easier to search for words by their first letter than by their third letter, most people judge words that begin with a given consonant to be more numerous". That is the **availability heuristic**: what is easy to recall seems common, whether it is or not.

        **What fits the picture.** The description of Linda "was constructed to be representative of an active feminist (F)". In 1983, Tversky and Kahneman asked 142 students whether "Linda is a bank teller. (T)" or "Linda is a bank teller and is active in the feminist movement. (T&F)" is more probable: "Overall, 85% of respondents indicated that T&F was more probable than T". The second fits the picture of Linda better, but it cannot be more probable: "A conjunction cannot be more probable than one of its constituents." With conditional probability: P(T and F) = P(T) × P(F | T), and P(F | T) is at most 1, so P(T and F) is at most P(T). "The violation of the conjunction rule in a direct comparison of B to A&B is called the conjunction fallacy." A language model can make the **conjunction fallacy** too. In 2022, Marcel Binz and Eric Schulz put the Linda problem to GPT-3: "GPT-3, just like people, chose the second option, thereby falling for the conjunction fallacy." They add a warning about the texts GPT-3 learned from: "these vignettes or similar texts might have been part of its training set."

        **The first number.** In another experiment of 1974, "a number between 0 and 100 was determined by spinning a wheel of fortune", and people then estimated the percentage of African countries in the United Nations. The result: "the median estimates of the percentage of African countries in the United Nations were 25 and 45 for groups that received 10 and 65, respectively, as starting points." "Payoffs for accuracy did not reduce the anchoring effect." In a third, "Two groups of high school students estimated, within 5 seconds, a numerical expression that was written on the blackboard": 8×7×6×5×4×3×2×1 for one group and 1×2×3×4×5×6×7×8 for the other. "The median estimate for the ascending sequence was 512, while the median estimate for the descending sequence was 2,250. The correct answer is 40,320." The first few steps set a starting point, and the guess stays close to it: **anchoring**.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **How a choice is put.** In 1981, Tversky and Kahneman described an "unusual Asian disease, which is expected to kill 600 people", and two programs to fight it. To 152 people, the safe program read: "If Program A is adopted, 200 people will be saved." 72 percent chose it over a gamble. To 155 others, it read: "If Program C is adopted 400 people will die." Then only 22 percent chose it. "However, it is easy to see that the two problems are effectively identical." 200 of 600 saved is 400 of 600 dead; only the frame changed, from lives saved to lives lost, and the choice flipped with it.

        **Surer than right.** A judge who says 80 percent should, "in the long run", be right 80 percent of the time. "If, instead, only 70% are true," then "you are overconfident", wrote Sarah Lichtenstein, Baruch Fischhoff and L. D. Phillips in 1976. "Overconfidence is found in most tasks; that is, people tend to overestimate how much they know." Asked for a range that holds the true value with 98 percent certainty, "20 to 50% of the true values lie outside", "instead of the prescribed 2%". That is **overconfidence**. How often you are right when you say 80 percent is a conditional probability: P(right | said 80 percent). Weather forecasters, with years of practice in stating probabilities, come close.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **cognitive bias** | KOG-nih-tiv BY-us | a systematic way in which human judgment departs from what logic or probability would say, such as sticking to the first number you hear or overrating what easily comes to mind | — |
        | **availability heuristic** | uh-vay-luh-BIL-ih-tee hyoo-RIS-tik | judging how often something happens, or how likely it is, by how easily examples come to mind; it misleads when some examples are easier to recall than others | — |
        | **conjunction fallacy** | kun-JUNK-shun FAL-uh-see | judging two things together as more likely than one of them alone, such as 'bank teller and feminist' above 'bank teller'; P(A and B) is never more than P(A) | `share_fallacy` |
        | **anchoring** | ANG-kur-ing | letting a number you saw first pull an estimate toward it, even when that number has nothing to do with the question | — |
        | **overconfidence** | oh-ver-KON-fih-dens | being surer than you are right: of all the answers given with 80 percent certainty, fewer than 80 percent turn out right | `share_right` |
        """),
        L.watch_out("A cognitive bias is a pull in human judgment. It is not the bias of a data set or of a model, and not the bias term of a neuron; the course always says which bias it means."),
        L.watch_out("Knowing a shortcut does not switch it off. Tversky and Kahneman: \"Experienced researchers are also prone to the same biases\", when they think intuitively. Counting, as in the exercises, is one way to check a judgment."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check a quick judgment against the rules of probability:

    1. Write the judgment as the probability of an event, such as P(T) or P(T and F).
    2. If the event has "and" in it, compare it with each part alone: P(T and F) = P(T) × P(F | T), so it is never above P(T).
    3. For an estimate, ask which number you saw first, and whether that number has anything to do with the question.
    4. For a choice, put it once in gains and once in losses; if the choice flips, the frame decided, not the facts.
    5. For your own confidence, count: of all the answers you gave with 80 percent certainty, how many were right?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Step 2 of the recipe for Linda, with made-up numbers: among 1000 people like Linda, 40 are bank tellers, and 10 of those 40 are active feminists. The cell works out P(T), P(F | T) and their product. Run the cell.
    """)
    return


@app.cell
def example_conjunction():
    people = 1000
    tellers = 40
    feminist_tellers = 10
    p_teller = tellers / people
    p_feminist_given_teller = feminist_tellers / tellers
    print(p_teller)
    print(p_feminist_given_teller)
    print(p_teller * p_feminist_given_teller)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    0.04, 0.25 and 0.01: P(T and F) is P(T) times a number of at most 1, so it comes out at 0.01, the same as 10 / 1000, and below the 0.04 of P(T). Whatever the numbers, the feminist bank tellers are part of the bank tellers. In Exercise 1, you count how many people break this rule.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fallacy():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who breaks the rule?

        `share_fallacy(p_teller, p_both)` gives back the share of people who make the conjunction fallacy. `p_teller[i]` is the probability that person `i` gives to "Linda is a bank teller", and `p_both[i]` the probability that person `i` gives to "Linda is a bank teller and is active in the feminist movement". `count` begins at 0, the `for` loop goes over every person `i` with `range(len(p_teller))`, and `count = count + 1` counts one person; `return count / len(p_teller)` gives back the share. Replace the `...` with the test that person `i` breaks the rule of the worked example.

        The check calls `share_fallacy([0.1, 0.2, 0.3, 0.4], [0.3, 0.2, 0.1, 0.5])`, which should give `0.5`, and `share_fallacy([0.05, 0.1, 0.2, 0.15, 0.3], [0.2, 0.3, 0.35, 0.3, 0.2])`, which should give `0.8`. Then other people. The picture shows the judgments of twenty made-up people, and which ones your function counts.
        """),
        L.task("Count a person who puts bank teller and feminist above bank teller."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fallacy():
    box_fallacy = L.code_box("fallacy", lines=7)
    box_fallacy
    return (box_fallacy,)


@app.cell(hide_code=True)
def check_fallacy(box_fallacy):
    result_fallacy = L.check("fallacy", box_fallacy.value)
    result_fallacy
    return (result_fallacy,)


@app.cell(hide_code=True)
def hints_fallacy():
    L.hints(
        "fallacy",
        [
            "`p_teller[i]` and `p_both[i]` are the two probabilities that person `i` gives. The rule says `p_both[i]` may be at most `p_teller[i]`. Which comparison is true exactly when a person breaks the rule?",
            "Check by hand with the first call: the first person gives 0.1 and 0.3, so bank teller and feminist is higher: counted. The second gives 0.2 and 0.2, which the rule allows: not counted. Two of the four are counted, which gives 0.5.",
            "`        if ___:`",
        ],
        why="`p_both[i] > p_teller[i]` is true when this person puts bank teller and feminist above bank teller, which the rule forbids. With `>=`, a person who gives both the same would count too, while that can be right.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rate():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Surer than right?

        `share_right(confidences, correct, level)` gives back how often the answers given with confidence `level` were right. `confidences[i]` is how sure answer `i` was, from 0.5 to 1.0, and `correct[i]` is `True` when that answer was right. `said` counts the answers given with this confidence, and `right` the right ones among them: the `for` loop goes over every answer `i` with `range(len(confidences))`, `if confidences[i] == level:` keeps only the answers at this level, and `if correct[i]:` only the right ones. Replace the `...` with the share of right answers, P(right | said `level`), from the two counts.

        The check calls `share_right([0.8, 0.8, 0.5, 0.8, 0.8], [True, False, False, True, False], 0.8)`, which should give `0.5`, and `share_right([0.9, 0.6, 0.9, 0.9, 0.9], [True, True, False, True, True], 0.9)`, which should give `0.75`. Then other answers and levels. The picture shows your share of right answers at each level for one made-up person who answered 60 quiz questions.
        """),
        L.task("Give back the share of right answers among the answers at this level."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rate():
    box_rate = L.code_box("rate", lines=10)
    box_rate
    return (box_rate,)


@app.cell(hide_code=True)
def check_rate(box_rate):
    result_rate = L.check("rate", box_rate.value)
    result_rate
    return (result_rate,)


@app.cell(hide_code=True)
def hints_rate():
    L.hints(
        "rate",
        [
            "After the loop, `said` holds how many answers were given with this `level`, and `right` how many of those were right. A conditional probability counts only among the cases where the condition holds. Which count do you divide by which?",
            "Check by hand with the first call: four answers were given at 0.8, and two of those four were right, so the share of right answers is 2 / 4 = 0.5. The answer at 0.5 does not count.",
            "`    return ___`",
        ],
        why="`right / said` is the share of right answers among the answers at this level: P(right | said `level`). Dividing by `len(confidences)` would count among all answers, which gives P(right and said `level`).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shortcut():
    mo.md(r"""
    ### Exercise 3. Which shortcut?

    Each shortcut of this lesson leaves its own trace. Which one fits this judgment?
    """)
    return


@app.cell(hide_code=True)
def choice_shortcut_cell():
    choice_shortcut = L.choice(
        "shortcut",
        question="After a week of news about plane crashes, someone judges flying to be far more dangerous than the numbers of crashes per flight say. Which shortcut is at work?",
        options={
            "anchor": "Anchoring on a number from the news",
            "right": "The availability heuristic: crashes come to mind easily",
            "conjunction": "The conjunction fallacy",
            "over": "Overconfidence, since the person is sure of something that the numbers contradict, and surer than the facts allow",
        },
        correct="right",
        why={
            "right": "Right: the news makes crashes easy to recall, and what is easy to recall seems common. The numbers per flight did not change that week.",
            "anchor": "Anchoring needs a first number that pulls an estimate toward it. What does this person lean on: a number, or examples that come to mind?",
            "conjunction": "The conjunction fallacy puts two things together above one of them alone. Which two things are joined here?",
            "over": "Overconfidence is about being surer than you are right, over many answers. What made flying seem more dangerous in the first place?",
        },
    )
    choice_shortcut
    return (choice_shortcut,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Measuring a mind: reaction times and brain scans](/course/open/cog-experiments?lang=en), you timed a mind to learn about its steps; here, the experiments asked people to judge, and the mistakes showed which shortcuts the judgments take. [Conditional probability](/course/open/prob-conditional?lang=en) gave you P(F | T); here, it showed why P(T and F) can never be above P(T), and your `share_right` was a conditional probability too: P(right | said 80 percent). In *Fast and slow: System 1 and System 2*, you meet a picture of two ways of thinking: a fast one that takes these shortcuts, and a slow one that can check them.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_shortcut, result_fallacy, result_rate):
    L.wrap_up(result_fallacy, result_rate, choice_shortcut)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
