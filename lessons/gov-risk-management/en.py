# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-risk-management. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-risk-management", "en")
    C = L.checks   # scores, above and respond, PickCV's register, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en) and [Tables with pandas](/course/open/data-pandas?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_limits():
    quick_limits = L.choice(
        "quick-limits",
        question="Eight made-up uses of AI each had a score of expected harm, and limits sorted them into classes of risk. Then the limits were set lower. What happened?",
        options={
            "nothing": "Nothing: each use kept its class",
            "right": "Some uses moved up a class, while the uses stayed the same",
            "all": "All eight became high-risk",
            "scores": "The scores went down, since a lower limit also lowers the expected harm of each use",
        },
        correct="right",
        why={
            "right": "Right: with lower limits, 3 of the 8 uses moved up a class. Where the limits lie is a choice, not a fact about the uses. Who makes that choice inside one organization?",
            "nothing": "The scores stayed the same, but the limits between the classes moved, and a class depends on both. What happens to a use just under a limit that moves down? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "all": "Lower limits move only the uses close to a limit; a use with a tiny score, such as a game opponent, stays minimal. How many moved? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
            "scores": "The expected harm comes from the probability and the severity of each harm, and the limits do not change those. What do the limits change? See [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en).",
        },
    )
    quick_limits
    return (quick_limits,)


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="`df` is a table of a week of weather, with the columns `day`, `temp` and `rain`. What does `df[df[\"rain\"] > 0][\"day\"]` give?",
        options={
            "mask": "`True` or `False` for each day",
            "right": "The names of the days with rain",
            "count": "How many days had rain",
            "table": "The whole table, with only the column `day` left, since a mask keeps every row of the table",
        },
        correct="right",
        why={
            "right": "Right: the mask keeps the rows with rain, and `[\"day\"]` then takes their names. How would you keep the risks of a register whose score is above a limit?",
            "mask": "That is what `df[\"rain\"] > 0` alone gives. What happens when the mask goes between the square brackets of `df`? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "count": "The expression keeps rows and takes a column; it counts nothing. What is left after the mask? See [Tables with pandas](/course/open/data-pandas?lang=en).",
            "table": "Between the square brackets of `df`, a mask keeps only the rows where it is `True`. Which rows are those? See [Tables with pandas](/course/open/data-pandas?lang=en).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    An organization that builds or uses an AI system takes on its risks: a model that ranks people unfairly, leaks data, or gets trusted more than it deserves. In [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en), you saw how a law sorts whole uses of AI by risk. This lesson is about the work inside one organization: finding the risks of one system, giving each a number, deciding how much risk is acceptable, and doing something about the rest. For high-risk systems, the AI Act asks for this work in Article 9. In this lesson, you keep the risk register of PickCV, a made-up system that ranks job applications, and write functions that score its risks, find the ones that stay above what the company accepts, and say what to do with each.

    **An everyday example.** Before a long bike ride, you pump up the tires and pack a repair kit and a rain jacket. A flat tire can still happen, but it now costs you twenty minutes, not the whole day. What is left, you accept: staying home would cost you the ride.
    """)
    return


@app.cell(hide_code=True)
def predict_coverage():
    guess_coverage = L.guess(
        "coverage",
        question="In 2024, researchers at MIT compared 43 frameworks for AI risk with a list of 23 kinds of AI risk. On average, how many of the 23 kinds did one framework mention? Answer before you read on.",
        options={
            "right": "About a third",
            "half": "About half",
            "most": "About four in five",
            "all": "Almost all 23, since each framework sets out to cover the risks of AI",
        },
        reveal="**About a third: 34%.** Even the most thorough framework mentioned 70% of the 23 kinds, and together the 43 frameworks named 777 risks. By December 2025, the MIT AI Risk Repository held over 1,600 risks from 65 frameworks. No single list finds every risk of a system: finding them is a step of its own, which the NIST AI RMF calls MAP. In Exercise 1, you score the risks of one register.",
    )
    guess_coverage
    return (guess_coverage,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The NIST AI RMF.** On 26 January 2023, the US National Institute of Standards and Technology (NIST) released its AI Risk Management Framework, the AI RMF 1.0. It is voluntary: no law requires it, and many organizations use it to organize their work on AI risk. It defines risk as a combination of how likely an event is and how bad its consequences would be, as the course does, and it splits the work into four functions, as the picture shows. GOVERN runs through the other three: a culture of risk management, policies, and who is accountable. MAP sets the context of a system, its use and the people it affects, and finds its risks. MEASURE assesses and tracks them, with numbers where it can. MANAGE decides what to do with each risk, and keeps watching. In July 2024, NIST added a profile for generative AI, NIST AI 600-1, and in December 2026, NIST is revising the AI RMF itself, with no date yet for the new version.

        **ISO/IEC 23894.** In February 2023, ISO and IEC published ISO/IEC 23894, guidance on the risk management of AI. It is meant to be used with ISO 31000, the general standard for risk management, and follows its structure: principles, a framework with leadership and commitment, and a process of communication, setting the scope, context and criteria, assessing risks (identifying, analyzing and evaluating them), treating them, monitoring and reviewing, and recording and reporting. Its Annex C maps that process onto the life cycle of an AI system. Different words, much the same work.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Appetite, treatment and residual risk.** Before scoring anything, an organization decides how much risk it is willing to take on or keep to reach its goals: its risk appetite, in the words of ISO Guide 73. The AI RMF leaves that choice to the organization: it does not prescribe a risk tolerance, and MAP 1.5 only asks that the tolerances be determined and documented. Every risk above the appetite gets a response, and MANAGE 1.3 names four options: mitigating, transferring, avoiding and accepting. What remains after the measures is the residual risk, the risk remaining after treatment. It reaches the people who use the system or get judged by it, so MANAGE 1.4 asks to document the residual risks for those who buy the system and for its end users. And when a risk is unacceptable, the AI RMF says that development and deployment should cease in a safe manner, until the risk can be managed.

        **The AI Act.** For high-risk AI systems, Article 9 of the AI Act requires a risk management system: a continuous iterative process, planned and run throughout the entire lifecycle of the system. Risks are first removed or reduced by design, then mitigated and controlled, and the deployers get information and, where needed, training; after that, the residual risk of each hazard, and of the system as a whole, must be judged acceptable.
        """),
        mo.md(r"""
        **PickCV's register.** PickCV ranks job applications for a company, so under Annex III of the AI Act, it is a high-risk system. Its risk register, `C.REGISTER`, has one row per risk, with the columns `"risk"`, `"likelihood"`, `"impact"`, `"likelihood_after"` and `"impact_after"`: the likelihood and the impact of each risk on a scale from 1 to 5, before the measures and after them. The score of a risk is likelihood times impact, from 1 to 25. The company accepts a score up to 6, its appetite, and stops the system at a score of 15 or more, its limit.

        | `"risk"` | what can go wrong | the measure |
        |---|---|---|
        | `bias` | it ranks some groups lower, such as applicants over 50 | test each group every quarter |
        | `overtrust` | recruiters follow the ranking without looking | recruiters read a sample of the rejected applications |
        | `injection` | hidden text in an application pushes it up | remove hidden text from every application |
        | `leak` | the personal data of applicants leaks | encrypt the data, and delete it after six months |
        | `opaque` | applicants cannot learn why they were rejected | a short reason with every decision |
        | `drift` | the ranking gets worse as job ads change | compare with the recruiters' choices every month |
        | `outage` | it is down during a hiring round | none |
        | `language` | it misreads applications in other languages | a recruiter reads those applications |
        | `dates` | it reads dates wrong, and counts experience wrong | none |
        | `vendor` | its provider changes the model without notice | a contract: the provider announces every change |

        One risk has left the register. The first plan let PickCV read emotions from video interviews, and Article 5 of the AI Act forbids that at work; the company avoided the risk by dropping the feature. The contract with the provider transfers part of the vendor risk.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **NIST AI RMF** | nist ay-eye ar-em-EF | the AI Risk Management Framework of the US National Institute of Standards and Technology, from 2023: voluntary, with four functions, GOVERN, MAP, MEASURE and MANAGE | |
        | **risk appetite** | risk AP-uh-tite | how much risk an organization is willing to take on or keep to reach its goals, set in advance; in a risk register, often a score above which a risk needs a response | `appetite` |
        | **residual risk** | rih-ZIJ-oo-ul risk | the risk that remains after the measures; the AI RMF asks to document it, and the AI Act that it be judged acceptable | `"likelihood_after"`, `"impact_after"` |
        """),
        L.watch_out("This lesson is not legal advice, and neither the NIST AI RMF nor ISO/IEC 23894 is a law: the first is voluntary, and the second is a standard that an organization chooses to follow. The course read the texts as they stood on 3 December 2026. ISO sells the full text of ISO/IEC 23894, so the course follows its table of contents."),
        L.watch_out("A likelihood of 4 is a judgment, not a measurement, and likelihood times impact makes a risk matrix, with the flaws that Cox (2008) found in such matrices, as you saw in [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en). Two teams can score the same risk differently."),
        L.watch_out("The words differ between texts. ISO Guide 73 calls risk appetite the amount and type of risk that an organization is willing to pursue or retain, and risk tolerance its readiness to bear a risk after treatment; the AI RMF speaks of risk tolerance. In this lesson, the appetite is one score, the same for every risk."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To manage the risks of one AI system, in the order of the AI RMF:

    1. GOVERN: decide who is accountable, and set the appetite and the limit before you score anything.
    2. MAP: describe the system, its use and the people it affects, and list its risks, with more than one list to help you.
    3. MEASURE: give each risk a likelihood and an impact, and a score.
    4. MANAGE: at or above the limit, stop until the risk is managed; above the appetite, mitigate, transfer or avoid it; at or below the appetite, accept it.
    5. Score again after the measures: what is left is the residual risk. Write it down, and tell the people who use the system.
    6. Start again whenever the system, its use or the world around it changes.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.REGISTER` holds the ten risks of PickCV. The cell shows the columns `"risk"`, `"likelihood"` and `"impact"`, then likelihood times impact for each risk, and the sum of those scores. Run the cell.
    """)
    return


@app.cell
def example_register():
    print(C.REGISTER[["risk", "likelihood", "impact"]])
    before = C.REGISTER["likelihood"] * C.REGISTER["impact"]
    print(before)
    print(before.sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.REGISTER["likelihood"] * C.REGISTER["impact"]` multiplies the two columns row by row, the way `*` multiplies two NumPy arrays element by element: bias gets `4 * 5`, so `20`, and the result is a Series with one score per row, under the same row labels. Before the measures, three risks are at or above the limit of 15, bias at `20`, overtrust at `16` and opaque at `15`, and only outage, at `4`, and dates, at `6`, are within the appetite. `.sum()` adds up all ten scores: `110`. In Exercise 1, `scores` gives the scores for any two columns; in Exercise 2, `above` gives the risks that stay above the appetite after the measures; in Exercise 3, `respond` says what to do with a score.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scores():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A score for each risk

        `scores(register, likelihood, impact)` gives the score of each risk of `register`: the column whose name is in `likelihood`, times the column whose name is in `impact`, row by row. `register` is a table like `C.REGISTER`, and `likelihood` and `impact` are names of columns, such as `"likelihood"` and `"impact"` for the scores before the measures, or `"likelihood_after"` and `"impact_after"` for the scores after them. Replace the `...` with an expression that gives a Series with one score per row.

        The check calls `scores(C.REGISTER, "likelihood", "impact")`, which should give `[20, 16, 12, 10, 15, 9, 4, 9, 6, 9]`, as the check writes a Series. Then more cases, with the columns after the measures and `C.SHOP`, a smaller register of a made-up chatbot in a webshop, among them.
        """),
        L.task("Make `scores` give, for each row of `register`, the column named in `likelihood` times the column named in `impact`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scores():
    box_scores = L.code_box("scores", lines=3)
    box_scores
    return (box_scores,)


@app.cell(hide_code=True)
def check_scores(box_scores):
    result_scores = L.check("scores", box_scores.value)
    result_scores
    return (result_scores,)


@app.cell(hide_code=True)
def hints_scores():
    L.hints(
        "scores",
        [
            "`register[likelihood]` takes the column whose name is in `likelihood`, without quotes, since `likelihood` holds the name; `register[impact]` does the same for `impact`. Which sign multiplies two columns row by row?",
            "Check by hand with `C.REGISTER`: bias has a likelihood of 4 and an impact of 5, so its score is `4 * 5`, which is `20`; overtrust has 4 and 4, so `16`. So the check expects `[20, 16, 12, 10, 15, 9, 4, 9, 6, 9]`.",
            "`    return register[___] * register[___]`",
        ],
        why="`register[likelihood] * register[impact]` takes the two columns whose names the check gives, and multiplies them row by row. In the case that the check shows first, the columns are `\"likelihood\"` and `\"impact\"`, so fixed names only show up as wrong in the other cases, such as the columns after the measures.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_above():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which risks stay above the appetite?

        `above(register, appetite)` gives the names of the risks of `register` whose score after the measures is above `appetite`: multiply the column `"likelihood_after"` by the column `"impact_after"`, keep the rows where that score is greater than `appetite`, and take their column `"risk"`. A score equal to the appetite is within it. Replace the `...` with an expression that does all three.

        The check calls `above(C.REGISTER, 6)`, which should give `["bias", "overtrust"]`. Then `above(C.SHOP, 6)`, which should give `["price"]`. Then more cases, with other appetites among them.
        """),
        L.task("Make `above` give the `\"risk\"` of the rows of `register` whose score after the measures is above `appetite`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_above():
    box_above = L.code_box("above", lines=3)
    box_above
    return (box_above,)


@app.cell(hide_code=True)
def check_above(box_above):
    result_above = L.check("above", box_above.value)
    result_above
    return (result_above,)


@app.cell(hide_code=True)
def hints_above():
    L.hints(
        "above",
        [
            "`register[\"likelihood_after\"] * register[\"impact_after\"]` gives the score of each row after the measures, and a comparison with `>` and `appetite` turns it into a mask. `register[...]` with that mask keeps the rows where it is `True`, and `[\"risk\"]` then takes their names.",
            "Check by hand with `C.REGISTER`: after the measures, bias has `2 * 4`, which is `8`, and overtrust `3 * 3`, which is `9`, both above 6; opaque, language and dates have exactly 6, and the other risks less. So the check expects `[\"bias\", \"overtrust\"]`.",
            "`    return register[register[___] * register[___] > ___][___]`",
        ],
        why="`register[register[\"likelihood_after\"] * register[\"impact_after\"] > appetite][\"risk\"]` scores each risk after the measures, keeps the rows above `appetite`, and takes their names. In the cases that the check shows first, the appetite is 6, so a fixed `6` only shows up as wrong in the other cases, such as an appetite of 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Accept, treat or stop

        `respond(score, appetite, limit)` says what the company does with a risk of score `score`: `"stop"` when `score` is at `limit` or above it, since the AI RMF says to cease until such a risk is managed; `"treat"` when `score` is above `appetite`; and `"accept"` otherwise. The second `if` and the last `return` are already there. Replace the `...` with the condition for a stop.

        The check calls `respond(20, 6, 15)`, which should give `"stop"`. Then `respond(9, 6, 15)`, which should give `"treat"`. Then more cases, with a score of exactly `limit` and other limits among them.
        """),
        L.task("Make `respond` give `\"stop\"` when `score` is at `limit` or above it."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=7)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`score` and `limit` are numbers, and a comparison such as `>` or `>=` gives `True` or `False`. Which of the two also counts a `score` equal to `limit`?",
            "Check by hand with `respond(9, 6, 15)`: 9 is below the limit of 15, so the function does not stop, and 9 is above the appetite of 6. So the check expects `\"treat\"`.",
            "`    if score ___ limit:`",
        ],
        why="`score >= limit` is `True` for a score at the limit or above it, so `respond` stops before it looks at the appetite. In the cases that the check shows first, the scores are far from the limit, so `score > limit` only shows up as wrong in the other cases, such as `respond(15, 6, 15)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_function():
    mo.md(r"""
    ### Exercise 4. Which function?

    After the measures, two risks of PickCV stay above the appetite. The team now decides for each of the two whether to reduce it further, pass part of it on to someone else, avoid it, or accept it.
    """)
    return


@app.cell(hide_code=True)
def choice_function_cell():
    choice_function = L.choice(
        "function",
        question="Which function of the NIST AI RMF covers that decision?",
        options={
            "govern": "GOVERN",
            "map": "MAP",
            "measure": "MEASURE",
            "right": "MANAGE",
        },
        correct="right",
        why={
            "right": "Right: MANAGE 1.3 asks that the responses to the risks with the highest priority be planned and documented, with mitigating, transferring, avoiding or accepting as the options, and MANAGE 1.4 that the residual risks be documented. Which function set the appetite that these decisions follow?",
            "govern": "GOVERN is the culture, the policies and who is accountable, and it runs through the other three; it can set the appetite, and the decision about each risk comes later. Which function deals with the risks one by one?",
            "map": "MAP sets the context of the system and finds its risks; here, the risks are already found and scored. Which function comes after that?",
            "measure": "MEASURE gives the risks their numbers, as your `scores` does; here, the numbers are known. Which function decides what to do with them?",
        },
    )
    choice_function
    return (choice_function,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Regulating by risk: before or after the harm](/course/open/law-risk-based-regulation?lang=en), you multiplied probability by severity, and saw that where the limits lie is a choice; in [Tables with pandas](/course/open/data-pandas?lang=en), you took columns and kept rows with a mask. Here, an organization makes that choice for itself: its appetite and its limit. By your `scores`, the measures bring the risks of PickCV from a total of 110 to 56, and no risk ends below 4. By your `above`, bias and overtrust stay above the appetite of 6. By your `respond`, three risks called for a stop before the measures, and none after them. The NIST AI RMF and ISO/IEC 23894 organize this work, and the AI Act requires it for high-risk systems. In *Summits and red lines*, you see how governments meet about AI, and which lines scientists want no AI to cross.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_function, result_above, result_respond, result_scores):
    L.wrap_up(result_scores, result_above, result_respond, choice_function)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
