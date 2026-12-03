# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-summits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-summits", "en")
    C = L.checks   # dropped, everywhere and came_back, the lists of signatories, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en) and [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_residual():
    quick_residual = L.choice(
        "quick-residual",
        question="What is residual risk?",
        options={
            "willing": "The risk an organization is willing to take on",
            "right": "The risk that remains after the measures",
            "stop": "A risk at or above the limit",
            "transfer": "The part of a risk that a contract transfers to another company, such as the provider of the model",
        },
        correct="right",
        why={
            "right": "Right: after the measures, the risks of PickCV went from a total of 110 to 56, and none ended below 4. One company can lower its own risks; how do countries agree on risks that cross every border?",
            "willing": "That is the risk appetite, set before anything is scored. What is left of a risk once the measures are in place? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "stop": "A risk at or above the limit calls for a stop, before or after the measures. Which score does the residual risk describe? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "transfer": "Transferring is one of the four responses of MANAGE 1.3, and what a contract does not cover stays. What remains of a risk after all the measures? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
        },
    )
    quick_residual
    return (quick_residual,)


@app.cell(hide_code=True)
def quick_check_set():
    quick_set = L.choice(
        "quick-set",
        question="What does `set([\"Kenya\", \"Chile\", \"Kenya\"])` keep?",
        options={
            "list": "All three, in the same order",
            "right": "`\"Kenya\"` and `\"Chile\"`, once each",
            "first": "Only `\"Kenya\"`",
            "sorted": "`\"Chile\"` and `\"Kenya\"`, as a list from A to Z, since a set puts its values in order",
        },
        correct="right",
        why={
            "right": "Right: a set keeps each value once, in no fixed order. How would you find the countries that are in one set but not in another?",
            "list": "That is what the list itself holds; `set(...)` makes something new from it. What happens to the second `\"Kenya\"`? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
            "first": "A set keeps every different value, not just the first one. How many different values does the list hold? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
            "sorted": "`sorted` gives a list in order; a set has no order of its own. What does the set keep? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
        },
    )
    quick_set
    return (quick_set,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    AI does not stop at borders. A model trained in one country gets used in another, and the risks that worry governments most, such as help with weapons or cyberattacks, reach every country at once. In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), one organization set its own appetite and limit. Between countries, nobody can set a limit for all of them: governments meet at summits, write declarations, and each decides whether to sign. Since 2023, four summits on AI have each ended in a declaration, and each time, some countries signed and others did not. Scientists ask for something stricter: red lines that no AI system may cross. In this lesson, you work with the lists of who signed what, as Python sets, and find out who dropped out, who signed every time, and who came back.

    **An everyday example.** A group of friends plans a trip each year. Every year, someone writes a plan and asks who is in. A few say yes every time, some skip a year and come back, and one says yes to the plan but no to sharing the costs.
    """)
    return


@app.cell(hide_code=True)
def predict_delhi():
    guess_delhi = L.guess(
        "delhi",
        question="In February 2026, the AI Impact Summit in New Delhi ended with the New Delhi Declaration on AI Impact. By 5 March 2026, how many countries and organizations had endorsed it? Answer before you read on.",
        options={
            "right": "About 90",
            "thirty": "About 30",
            "sixty": "About 60",
            "all": "All 193 members of the United Nations, since every country wants a say in AI",
        },
        reveal="**About 90: 92.** The list of 5 March 2026 holds 90 countries, the European Union and IFAD, the International Fund for Agricultural Development of the United Nations. Bletchley had 29, and Paris 65. The United States and China both endorsed it, and so did the United Kingdom and Russia; a year earlier, the United States and the United Kingdom had not signed in Paris. In Exercise 1, you find out who dropped out between two declarations.",
    )
    guess_delhi
    return (guess_delhi,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four summits.** In November 2023, the United Kingdom brought governments, companies and researchers together at Bletchley Park for the AI Safety Summit. 28 countries and the European Union signed the Bletchley Declaration, the United States and China among them. It warns that "There is potential for serious, even catastrophic, harm, either deliberate or unintentional" from the most capable models, and says that such risks are "best addressed through international cooperation". In May 2024, South Korea and the United Kingdom held the AI Seoul Summit: 10 countries and the EU signed a declaration of the leaders, and the next day, 27 countries and the EU signed a statement of the ministers, without China, about thresholds at which the risks of frontier AI would be severe. In February 2025, France and India chaired the AI Action Summit in Paris. Its statement, on AI that is inclusive and sustainable for people and the planet, got the signatures of 63 countries, the African Union Commission and the EU; the United States and the United Kingdom did not sign. In February 2026, India held the AI Impact Summit in New Delhi, and by 5 March 2026, 92 had endorsed its declaration.

        **From safety to impact.** The names of the summits show a shift: from safety, to action, to impact. Bletchley was about the risks of the most capable models. Paris put access to AI and its use of energy first, with priorities such as "Promoting AI accessibility to reduce digital divides". New Delhi spoke of sharing the benefits of AI with all of humanity, around seven themes it calls chakras, among them secure and trusted AI. None of these declarations binds the countries that sign it: a signature is a promise to cooperate, not a law.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Red lines.** A red line is a limit that no AI system may cross, whatever the benefits. In March 2024, at the International Dialogues on AI Safety (IDAIS) in Beijing, scientists from China and the West, among them Yoshua Bengio, Geoffrey Hinton and Andrew Yao, agreed on five red lines: no AI system should copy or improve itself without explicit human approval, seek more power than it should, substantially help design weapons of mass destruction, carry out serious cyberattacks on its own, or deceive its designers or regulators about its risks. For the first, the statement says: "No AI system should be able to copy or improve itself without explicit human approval and assistance." In September 2025, at the opening of the high-level week of the 80th UN General Assembly, the journalist Maria Ressa announced the Global Call for AI Red Lines, an open letter with more than 200 signatures at launch, 10 Nobel Prize winners among them: "We urge governments to reach an international agreement on red lines for AI", by the end of 2026. The letter names no list of red lines of its own. And not every government wants such an agreement: days later, at the United Nations, Michael Kratsios, director of the White House Office of Science and Technology Policy, said: "We totally reject all efforts by international bodies to assert centralized control and global governance of AI."

        **A red line or an appetite?** In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), every risk got a score: above the appetite it got treated, and at the limit it stopped the system until it could be managed. A red line skips the weighing. It holds for every developer, and it only works when countries agree on where it lies, which is what the summits could do.

        **The lists in code.** `C.BLETCHLEY`, `C.SEOUL_LEADERS`, `C.SEOUL`, `C.PARIS` and `C.NEW_DELHI` hold the signatories of five declarations as sets of names, such as `"Kenya"` and `"European Union"`: Bletchley, the two texts of Seoul (the declaration of the leaders, and the statement of the ministers, which the course follows for Seoul), Paris, and New Delhi as of 5 March 2026. The names are short: `"South Korea"` for the Republic of Korea, `"United States"` for the United States of America. Python shows these sets as `frozenset`, a set that cannot change, so that your code cannot damage them; `-`, `&` and <code>&#124;</code> work on them as on any set.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI summit** | ay-eye SUM-it | a meeting of governments about AI, often with companies and researchers, that usually ends in a declaration; since 2023: Bletchley Park, Seoul, Paris and New Delhi | `C.BLETCHLEY` |
        | **red line** | red line | a limit that no AI system may cross, whatever the benefits, such as copying or improving itself without human approval | |
        | `-`, `&`, <code>&#124;</code> on sets | | `a - b` is the set of the items in `a` but not in `b`, `a & b` of the items in both, <code>a &#124; b</code> of the items in at least one | `{"Chile", "Kenya"} - {"Kenya"}` gives `{"Chile"}` |
        """),
        L.watch_out("This lesson is not legal advice. None of these declarations is a treaty: they bind no one, and a country can sign one and act otherwise. The course read the texts and the lists as they stood on 3 December 2026."),
        L.watch_out("Counts differ between sources. For Paris, reports from February 2025 give 58, 61 or 62 countries; the course follows the list of the Élysée, with 63 countries and two organizations. For New Delhi, 88 had endorsed the declaration on 21 February 2026, and 92 by 5 March; the course follows the list of 5 March. New Zealand joined the Bletchley Declaration in October 2024; `C.BLETCHLEY` holds the list as signed at the summit."),
        L.watch_out("The five red lines of IDAIS are a statement of scientists, and the Global Call asks governments for an agreement; neither is an agreement between countries itself."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To compare who signed what, with sets:

    1. Make one set per declaration, with one short name per signatory, so that a country has the same name in every set.
    2. Who signed both? `a & b`. Who signed at least one? <code>a &#124; b</code>.
    3. Who signed the first but not the second? `a - b`. Turned around, `b - a` gives the newcomers.
    4. Who signed every declaration of a list? Start from the first, and combine it with each next one with `&`.
    5. Count with `len`, and put names in order with `sorted`.
    6. Before you draw a conclusion, check the date of each list, and whether an organization such as the EU is among the names.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Who signed at Bletchley and in Paris? The cell shows the sizes of the two sets, the first five names in both, from A to Z, the number of names in at least one of the two, and whether China signed the statement of the ministers in Seoul. Run the cell.
    """)
    return


@app.cell
def example_summits():
    print(len(C.BLETCHLEY), len(C.PARIS))
    print(sorted(C.BLETCHLEY & C.PARIS)[:5])
    print(len(C.BLETCHLEY | C.PARIS))
    print("China" in C.SEOUL)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.BLETCHLEY & C.PARIS` keeps the names in both sets, 22 of them, and `sorted(...)[:5]` shows the first five from A to Z: `['Australia', 'Brazil', 'Canada', 'Chile', 'China']`. <code>C.BLETCHLEY &#124; C.PARIS</code> holds every name in at least one of the two: `72`, which is 29 plus 65 minus the 22 names counted twice. `"China" in C.SEOUL` is `False`: China did not sign the statement of the ministers in Seoul. In Exercise 1, `dropped` gives the names that signed one declaration but not a later one; in Exercise 2, `everywhere` gives the names that signed every declaration of a list; in Exercise 3, `came_back` gives the names that skipped a declaration and signed again.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dropped():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who dropped out?

        `dropped(before, after)` gives the names that signed the declaration in `before` but not the one in `after`: the names of `before` that are missing from `after`. `before` and `after` are sets of names, such as `C.BLETCHLEY` and `C.PARIS`. Replace the `...` with an expression that gives that set.

        The check calls `dropped(C.BLETCHLEY, C.PARIS)`, which should give `{"Israel", "Philippines", "Saudi Arabia", "Türkiye", "United Arab Emirates", "United Kingdom", "United States"}`. Then `dropped(C.BLETCHLEY, C.SEOUL)`, which should give `{"Brazil", "China", "Ireland"}`. Then more cases, with New Delhi, a declaration compared with itself, and small sets of a few countries among them.
        """),
        L.task("Make `dropped` give the names in `before` that are missing from `after`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dropped():
    box_dropped = L.code_box("dropped", lines=3)
    box_dropped
    return (box_dropped,)


@app.cell(hide_code=True)
def check_dropped(box_dropped):
    result_dropped = L.check("dropped", box_dropped.value)
    result_dropped
    return (result_dropped,)


@app.cell(hide_code=True)
def hints_dropped():
    L.hints(
        "dropped",
        [
            "`before` and `after` are sets, and the table of new words has a sign that takes the items of one set away from another. Which of the three signs keeps the items of the first set that the second set lacks?",
            "Check by hand with `dropped(C.BLETCHLEY, C.SEOUL)`: Brazil, China and Ireland signed at Bletchley and are not on the list of the ministers in Seoul, and every other name of Bletchley is. So the check expects `{\"Brazil\", \"China\", \"Ireland\"}`.",
            "`    return before ___ after`",
        ],
        why="`before - after` keeps the names of `before` that are not in `after`; turned around, it would give the newcomers. Both cases that the check shows first start from Bletchley, so a function that only gets those right goes wrong in the other cases, such as `dropped(C.PARIS, C.NEW_DELHI)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_everywhere():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who signed every time?

        `everywhere(declarations)` gives the names that signed every declaration in the list `declarations`. `common` starts as `set(declarations[0])`, a new set with the names of the first declaration. The `for` loop then goes through the other declarations, one `declaration` at a time, and in each round, `common` should keep only its names that are in `declaration` too. The last line gives `common` back. Replace the `...` with what `common` holds after each round.

        The check calls `everywhere([C.SEOUL_LEADERS, C.PARIS])`, which should give `{"Australia", "Canada", "European Union", "France", "Germany", "Italy", "Japan", "Singapore", "South Korea"}`. Then `everywhere([C.SEOUL_LEADERS])`, which should give all 11 names of `C.SEOUL_LEADERS`. Then more cases, with all four summits and with three declarations among them.
        """),
        L.task("Make `common` keep, in each round, only the names that are in `declaration` too."),
    ])
    return


@app.cell(hide_code=True)
def exercise_everywhere():
    box_everywhere = L.code_box("everywhere", lines=6)
    box_everywhere
    return (box_everywhere,)


@app.cell(hide_code=True)
def check_everywhere(box_everywhere):
    result_everywhere = L.check("everywhere", box_everywhere.value)
    result_everywhere
    return (result_everywhere,)


@app.cell(hide_code=True)
def hints_everywhere():
    L.hints(
        "everywhere",
        [
            "In each round, `common` holds the names that signed every declaration so far, and `declaration` is the next one. Which sign from the table of new words keeps only the names in both sets?",
            "Check by hand with `everywhere([C.SEOUL_LEADERS, C.PARIS])`: of the 11 names of the leaders in Seoul, the United States and the United Kingdom did not sign in Paris, and the other 9 did. So the check expects the 9 names `{\"Australia\", \"Canada\", \"European Union\", \"France\", \"Germany\", \"Italy\", \"Japan\", \"Singapore\", \"South Korea\"}`.",
            "`        common = common ___ declaration`",
        ],
        why="`common & declaration` keeps the names of `common` that are in `declaration` too, so after the last round, only the names in every declaration are left. The check first shows cases with one and two declarations, where `set(declarations[0]) & declaration` gives the same, so a function that forgets what `common` kept only goes wrong in the other cases, such as all four summits.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_came_back():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who came back?

        `came_back(first, middle, last)` gives the names that signed `first`, skipped `middle` and signed `last` again: the names of `first` that are missing from `middle`, and of those, the ones in `last`. Replace the `...` with an expression that gives that set; parentheses decide what Python works out first.

        The check calls `came_back(C.BLETCHLEY, C.SEOUL, C.PARIS)`, which should give `{"Brazil", "China", "Ireland"}`. Then `came_back(C.SEOUL_LEADERS, C.PARIS, C.NEW_DELHI)`, which should give `{"United Kingdom", "United States"}`. Then more cases, with Bletchley, Paris and New Delhi among them.
        """),
        L.task("Make `came_back` give the names of `first` that are missing from `middle` and are in `last`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_came_back():
    box_came_back = L.code_box("came_back", lines=3)
    box_came_back
    return (box_came_back,)


@app.cell(hide_code=True)
def check_came_back(box_came_back):
    result_came_back = L.check("came_back", box_came_back.value)
    result_came_back
    return (result_came_back,)


@app.cell(hide_code=True)
def hints_came_back():
    L.hints(
        "came_back",
        [
            "Two steps: first the names of `first` that are missing from `middle`, with one sign, then the names of that set that are in `last`, with another. Put the first step between parentheses, so that Python works it out first.",
            "Check by hand with `came_back(C.SEOUL_LEADERS, C.PARIS, C.NEW_DELHI)`: of the leaders in Seoul, only the United States and the United Kingdom did not sign in Paris, and both endorsed the declaration of New Delhi. So the check expects `{\"United Kingdom\", \"United States\"}`.",
            "`    return (first ___ middle) ___ last`",
        ],
        why="`(first - middle) & last` takes the names that skipped `middle`, and keeps the ones in `last`. The check first shows cases in which every name that skipped the middle declaration came back, so a function that leaves out `last` only goes wrong in the other cases, such as `came_back(C.BLETCHLEY, C.PARIS, C.NEW_DELHI)`, where Türkiye stays away.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_redline():
    mo.md(r"""
    ### Exercise 4. A red line or a limit?

    In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), `respond` said `"stop"` for a risk with a score at the limit or above it. The scientists of IDAIS drew a red line: no AI system should copy or improve itself without explicit human approval.
    """)
    return


@app.cell(hide_code=True)
def choice_redline_cell():
    choice_redline = L.choice(
        "redline",
        question="How does that red line differ from the stop of `respond`?",
        options={
            "same": "It is the same kind of limit, set by each company itself",
            "after": "It only applies once an incident has happened",
            "right": "It forbids a behavior outright, whatever the score or the benefit",
            "lower": "It is a lower appetite, so that more risks get treated and fewer get accepted by the company",
        },
        correct="right",
        why={
            "right": "Right: `respond` weighs each risk with a score, and its stop lasts until the risk is managed; a red line weighs nothing, and holds for every developer. What would make it hold in every country?",
            "same": "A company sets its own appetite and limit, and another company can choose others. Who wants to draw red lines, and for whom?",
            "after": "A red line is drawn in advance, so that the behavior never happens. What decides whether a red line applies?",
            "lower": "An appetite still weighs risks against benefits, only more strictly. Does a red line weigh anything?",
        },
    )
    choice_redline
    return (choice_redline,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), one organization set its own appetite and limit; in [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en), a set kept each value once. Here, sets hold who signed what. By your `dropped`, seven names of Bletchley skipped Paris, the United States and the United Kingdom among them, and only Nigeria and Türkiye are missing in New Delhi. By your `everywhere`, 18 names signed every declaration from Bletchley to New Delhi. By your `came_back`, six of the seven names that skipped Paris signed again in New Delhi. The declarations bind no one, and red lines are still a call, not an agreement. In *Who governs AI worldwide? A regime complex*, you see which international bodies work on AI, and how their work overlaps.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_redline, result_came_back, result_dropped, result_everywhere):
    L.wrap_up(result_dropped, result_everywhere, result_came_back, choice_redline)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
