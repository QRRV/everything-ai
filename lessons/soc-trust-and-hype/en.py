# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-trust-and-hype. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-trust-and-hype", "en")
    C = L.checks   # gap, label and doubted, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_welfare():
    quick_welfare = L.choice(
        "quick-welfare",
        question="A system like MiDAS sends a bill of `owed + owed * 4` by itself when the records do not match and no answer came. What does `automatic(700, True, False)` give?",
        options={
            "true": "`2800`: 4 times 700",
            "right": "`3500`: 700 plus 4 times 700",
            "rest": "`0`",
            "large": "`700`, as the system asks the person to pay back only what was paid out, and leaves the penalty to an official who looks at the case",
        },
        correct="right",
        why={
            "right": "Right: the repayment of 700 plus a penalty of 400 percent, without anyone looking at the case. What if the questionnaire never reached the person?",
            "true": "`2800` is the penalty alone. What does the system add to it? See [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en).",
            "rest": "`0` would hold if the records matched or an answer came. Which of the two holds here? See [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en).",
            "large": "MiDAS billed the repayment plus the penalty by itself, without an official. What is 700 plus 4 times 700? See [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en).",
        },
    )
    quick_welfare
    return (quick_welfare,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="`df` holds four days: two sunny days of 20 and 24 degrees, and two rainy days of 14 and 16. What does `df.groupby(\"sky\")[\"temp\"].mean()` give?",
        options={
            "one": "`18.5`: the mean of the four days",
            "count": "`2` for rainy and `2` for sunny",
            "right": "`15.0` for rainy and `22.0` for sunny",
            "rows": "The rows of the two sunny days and of the two rainy days, as `groupby` splits the table and `.mean()` keeps every row of each part",
        },
        correct="right",
        why={
            "right": "Right: `groupby(\"sky\")` splits the days by their sky, and `.mean()` gives one mean per group, (14 + 16) / 2 and (20 + 24) / 2. What would `.mean()` give per group for a column of `True` and `False`?",
            "one": "Without `groupby`, `df[\"temp\"].mean()` gives one number for all days. How many numbers do you get with a group per kind of sky? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "count": "Counting the days of each group is `.count()`; `.mean()` takes the mean of the temperatures in each group. What is it for the rainy days? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "rows": "`.mean()` after a column gives one number per group, not rows. Which number for the sunny days? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en), you saw what changes when a system decides about benefits, and in [One number per group: groupby](/course/open/data-groupby?lang=en), how to work out one number for each group of a table. This lesson asks how the public sees AI: how many people use it, how many trust it, and why the two differ between countries and groups. Then: what hype and fear do to what people expect, and why the aim is trust that fits what a tool really does. You work it out yourself: the gap between use and trust in each country of a survey, a label for an expectation that lies too high or too low, and the share of the headlines that claim too much that readers doubted.

    **An everyday example.** A weather app says rain at three. If it was right most days, you take an umbrella; if it was wrong all week, you look at the sky first. Your trust follows how the app did. What if an advertisement told you the app is never wrong?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_trust = L.guess(
        "trust",
        question="In a survey of 48,340 people in 47 countries, from November 2024 to mid-January 2025, two thirds (66%) said they use AI on purpose on a regular basis. What share said they are willing to trust AI systems? Answer before you read on.",
        options={
            "share": "About two thirds, as many as use it",
            "right": "Less than half",
            "few": "About a tenth",
            "none": "More than four in five, as people who use AI tools on a regular basis come to trust them by using them, and many who do not use them trust them too",
        },
        reveal="**Less than half: 46%.** The report of the University of Melbourne and KPMG says: \"Only 46 percent are willing to trust AI systems.\" People use AI more than they trust it. Below, you see how much trust differs between countries and groups, what hype does to what people expect, and why the aim is not more trust, but trust that fits.",
    )
    guess_trust
    return (guess_trust,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Use and trust.** Researchers of the University of Melbourne, with KPMG, ran an online survey in which "48,340 people completed the survey across 47 countries and jurisdictions", between November 2024 and mid-January 2025. "Two thirds of people (66%) report intentionally using AI on a regular basis", while less than half, 46%, are willing to trust AI systems. Many people accept AI without trusting it: "While most people feel both optimistic and worried about AI, 72% accept its use." And the two run apart over time: "AI adoption has increased markedly since 2022, but trust in AI has declined and worry has increased". Four in five people are concerned about negative outcomes of AI, 70% think AI needs regulation, and only two in five think the laws of their country are enough.

        **Large differences.** Trust and use differ between countries: "People in advanced economies are less trusting (39% vs. 57%) and accepting (65% vs. 84%) compared to emerging economies." In emerging economies, 80% use AI regularly or now and then, against 58% in advanced economies. The Netherlands came last of the 47 countries on use, with "the lowest usage reported in the Netherlands (43%)", while India and Nigeria reported 92%. Groups differ as well: "People that are younger, university-educated, higher-income earners and AI-trained report more trust, use and AI literacy." And experts differ from the public. Pew Research Center surveyed 5,410 adults in the United States in August 2024, and 1,013 AI experts there from August to October 2024: 56% of the experts and 17% of the public expect AI to have a very or somewhat positive impact over the next 20 years. "47% of experts surveyed say they are more excited than concerned about the increased use of AI in daily life", while "that share drops to 11% among the public." Yet the two groups share doubts: on companies that develop and use AI responsibly, "59% of the public and 55% of surveyed experts have not too much or no confidence", and "66% of adults overall and 70% of experts are highly concerned about people getting inaccurate information from AI."

        **Hype and fear.** What people expect of AI comes for a large part from the news. A study of the Reuters Institute in Oxford looked at eight months of reporting on AI in six mainstream news outlets in the United Kingdom. "Nearly 60% of articles were focused on new industry products, announcements and initiatives that include AI", and "One third (33%) of articles were based on industry sources", "six times as many as those from government and nearly twice as many as those from academia." The study warns: "Coverage frequently amplifies self-interested assertions of AI’s value and potential." Hype lifts what people expect above what a tool can do, and in the history of AI, disappointment has followed such hype more than once. Fear can pull the other way: people then skip a tool that works well for them. Both pull expectations away from what a test of the tool shows.

        **Knowing more, trusting better?** Few people learned about AI: "Only two in five (39%) report some form of AI training", and "almost half (48%) report limited knowledge about AI". In the study of Melbourne and KPMG, training "is associated with greater use, trust, acceptance, and critical engagement", though such links "do not infer causality". A study of 2025 in the Journal of Marketing, by Tully, Longoni and Appel, found a different pattern for adopting AI tools; the American Marketing Association sums it up: "Consumers with lower AI literacy are more likely to adopt AI tools because they view AI as magical and awe-inspiring.", "even though these users often perceive AI as less capable or ethical than those with greater AI literacy." A reanalysis of one of its studies, posted in June 2026, concludes that "the evidence does not support a simple claim that lower AI literacy predicts greater receptivity to AI in general." Knowing more about AI does not simply mean trusting it more, or less. **Public trust in AI** is how willing the people of a country or a group are to rely on AI systems, as surveys measure it. A high number is not good by itself: trust helps when it fits what the systems do, the *calibrated trust* of an earlier lesson.

        **What it means.** A survey number answers one question, asked of certain people, in a certain way, at one time: an online survey reaches people who are online, and a question about AI in general says little about one tool. A headline about AI often rests on what a company says about its own product. Expectations can lie too high, through hype, or too low, through fear, and both cost something: people rely on a tool that fails, or skip one that works. The aim is not more trust, but trust that fits: high where a tool has shown that it works, and low where it has not. Four questions help: who asked whom, and what; who makes a claim, and what do they gain if you believe it; what did a test measure, against what was promised; and does your own trust follow what the tool did?

        **From data to code.** `gap(survey)` gives, for each country of a table of answers, the share of people who use AI on a regular basis minus the share who are willing to trust it. `label(expected, measured, margin)` gives `"over"` when what people expect lies too high, `"under"` when it lies too low, and `"fair"` when it lies close enough to what a test measured. `doubted(answers)` gives, for each group of readers, the share of the headlines that claim too much that the readers doubted.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, use, trust and acceptance of AI in 47 countries. Below it, trust and use in advanced and emerging economies. Then what AI experts and the public in the United States expect. At the bottom, what the news about AI in the United Kingdom was about, and whom it relied on.

        **The data in code.** `C.SURVEY` is a made-up table of 40 people in four made-up countries, `"A"` to `"D"`, with the columns `country`, `uses` and `trusts`: `uses` is `True` when the person uses AI on a regular basis, and `trusts` when the person is willing to trust it. `C.TASKS` holds six made-up tasks of an AI tool, each as a list of how often people expect the tool to be right and how often a test found it right, in percent, such as `[90, 70]`, and `C.MARGIN` the margin, `10`. `C.ANSWERS` is a made-up table of 20 answers of readers to headlines about AI, with the columns `group`, `overclaim` and `doubted`. `C.gap`, `C.label` and `C.doubted` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **public trust in AI** | PUB-lik TRUST in AY-EYE | how willing the people of a country or a group are to rely on AI systems, as surveys measure it | `C.gap` |
        """),
        L.watch_out("Use is not trust: in 47 countries, 66% use AI on a regular basis, and 46% are willing to trust it."),
        L.watch_out("A survey answers one question, asked of certain people at one time: an online survey reaches people online, and a question about AI in general says little about one tool."),
        L.watch_out("A headline that rests on what a company says about its own product is a claim, not a test: ask what was measured, and by whom."),
        L.watch_out("More trust is not the goal: trust helps when it fits what a tool does, and harms when it does not."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To read a number or a claim about trust in AI:

        1. Find out who was asked, how and when, and what exactly the question was.
        2. Tell use, trust and acceptance apart: people can use a tool they do not trust.
        3. Compare groups: countries, ages, training, experts and the public can differ a lot.
        4. Ask who makes a claim about AI, and what they gain if you believe it.
        5. Compare what is promised with what a test measured, and call an expectation too high, too low or fair.
        6. Aim for trust that fits each tool, and check it again when the tool or the evidence changes.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is the gap between use and trust in country C of the made-up survey? What label does an expectation of 90 get when a test measured 70, with a margin of 10? And what share of the headlines that claim too much did the trained readers doubt? The cell shows `C.gap(C.SURVEY)["C"]`, `C.label(90, 70, 10)` and `C.doubted(C.ANSWERS)["trained"]`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.gap(C.SURVEY)["C"])
    print(C.label(90, 70, 10))
    print(C.doubted(C.ANSWERS)["trained"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.3`: in country C, half of the people use AI and a fifth trust it. `over`: 90 lies more than 10 above 70, an expectation that hype could explain. `0.8`: the trained readers doubted 4 of the 5 headlines that claim too much. In Exercise 1, you write `gap`; in Exercise 2, `label`; and in Exercise 3, `doubted`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Use against trust

        `gap(survey)` gives, for each country, the share of people who use AI on a regular basis minus the share who are willing to trust it. `survey` is a table with a row for each person and the columns `country`, `uses` and `trusts`, each `True` or `False`. `by_country` holds the rows, grouped by `country` with `groupby`, and `use` the share of `True` in `uses` for each country: `True` counts as 1 and `False` as 0, so the mean, `.mean()`, gives the share of `True`. Replace the `...` with the share of `True` in `trusts` for each country, the same way, so that `trust` holds it. The last line subtracts, rounds to two decimals with `.round(2)`, and makes a `dict` with a number for each country.

        The check calls `gap(C.SURVEY)`, which should give `{"A": 0.2, "B": 0.2, "C": 0.3, "D": 0.1}`. Then more tables, with countries of other sizes such as `gap(C.SMALL_SURVEY)` among them.
        """),
        L.task("Make `trust` the share of people who trust AI in each country."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=6)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`trust` is built the way `use` is: take a column from `by_country` between square brackets, then `.mean()`. Which column says whether a person trusts AI?",
            "Check by hand: in country A, 7 of the 10 people trust AI, so `trust` should hold 0.7 for A, and the gap is 0.9 minus 0.7, `0.2`. A hidden case is `gap(C.SMALL_SURVEY)`, with a country of four people: a mean works for any size.",
            "`    trust = by_country[___].mean()`",
        ],
        why="`by_country[\"trusts\"].mean()` gives, for each country, the mean of `True` and `False` in `trusts`: the share of people who are willing to trust AI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Too high, too low, or fair?

        `label(expected, measured, margin)` gives a label for what people expect of an AI tool. `expected` is how often people expect the tool to be right, in percent, `measured` how often a test found it right, and `margin` how far apart the two may lie and still count as fair. The first test gives `"over"` when the expectation lies more than `margin` above the test, as hype makes it. Replace the `...` with the test for `"under"`: the expectation lies more than `margin` below the test. Otherwise, the function gives `"fair"`.

        The check calls `label(90, 70, 10)`, which should give `"over"`, then `label(55, 85, 10)`, which should give `"under"`, and `label(75, 80, 10)`, which should give `"fair"`. Then more cases, with an expectation right at the edge of the margin such as `label(70, 80, 10)` among them.
        """),
        L.task("Make the second test hold when the expectation lies more than `margin` below the test."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=7)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "The first test asks whether `expected` lies above `measured` plus `margin`. Turn it around: when does `expected` lie below `measured` minus `margin`?",
            "Check by hand: in `label(55, 85, 10)`, 85 minus 10 is 75, and 55 lies below it, so it should give `\"under\"`. A hidden case is `label(70, 80, 10)`: 70 is exactly 80 minus 10, not below it, so `\"fair\"`.",
            "`    if expected < measured - ___:`",
        ],
        why="`expected < measured - margin` holds when the expectation lies more than the margin below the test: people expect less of the tool than it does.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_doubted():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who doubts the hype?

        `doubted(answers)` gives, for each group of readers, the share of the headlines that claim too much that the readers doubted. `answers` is a table with a row for each answer of a reader to a headline about AI, and the columns `group`, `overclaim` and `doubted`: `overclaim` is `True` when the headline claims more than the study behind it shows, and `doubted` is `True` when the reader doubted the headline. Replace the `...` with the rows of `answers` whose headline claims too much: a mask between square brackets keeps rows, as in `df[df["rain"] > 0]`, and a column of `True` and `False` is a mask as it is. Then `hyped.groupby("group")` splits those rows by group, `per_group` holds the share of doubted answers in each group with `.mean()`, and the last line rounds with `.round(2)` and makes a `dict`.

        The check calls `doubted(C.ANSWERS)`, which should give `{"trained": 0.8, "untrained": 0.2}`. Then more tables, with a table without a headline that claims too much such as `doubted(C.ANSWERS.tail(5))` among them.
        """),
        L.task("Make `hyped` the rows of `answers` whose headline claims too much."),
    ])
    return


@app.cell(hide_code=True)
def exercise_doubted():
    box_doubted = L.code_box("doubted", lines=5)
    box_doubted
    return (box_doubted,)


@app.cell(hide_code=True)
def check_doubted(box_doubted):
    result_doubted = L.check("doubted", box_doubted.value)
    result_doubted
    return (result_doubted,)


@app.cell(hide_code=True)
def hints_doubted():
    L.hints(
        "doubted",
        [
            "`hyped` should keep only the rows of `answers` where `overclaim` is `True`. How do you keep rows with a mask, as in `df[df[\"rain\"] > 0]`?",
            "Check by hand: the trained readers read 5 headlines that claim too much and doubted 4 of them, so `0.8`; the untrained readers doubted 1 of their 5, so `0.2`. A hidden case is `doubted(C.ANSWERS.tail(5))`: five sound headlines and none that claims too much, so `{}`.",
            "`    hyped = answers[answers[___]]`",
        ],
        why="`answers[answers[\"overclaim\"]]` keeps the rows where `overclaim` is `True`: the headlines that claim too much, and only those count in the share that each group doubted.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. Closing the gap

    A ministry reads a survey of its own country: 58 of every 100 people use AI tools now and then, and 39 are willing to trust them. A minister wants the gap closed within a year.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What should the ministry aim for?",
        options={
            "tests": "A campaign that tells people AI tools are safe, until trust is as high as use",
            "right": "Help people check claims and outputs, so that their trust follows what each tool really does",
            "approve": "A rule that allows only the tools that most people already trust",
            "tool": "A yearly score of trust in AI, published as a headline with a goal of 58 of every 100, so that trust and use meet and every year shows how far the country has come",
        },
        correct="right",
        why={
            "right": "Right: the aim is trust that fits, more for a tool that works and less for one that fails. Who checks the claims that people are asked to trust?",
            "tests": "A campaign raises trust in every tool, including the ones that fail: trust then follows the message, not the tool. What happens when people trust a tool that is often wrong?",
            "approve": "Trust measures what people feel, not what a tool does: a popular tool can fail, and a good one can be new. What would a test of the tool itself show?",
            "tool": "A score as a goal makes more trust the target, and a target can be met with hype as well as with better tools. Should trust be higher, or should it fit the tool?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [The digital welfare state](/course/open/soc-digital-welfare-state?lang=en), you saw systems that decide about benefits by themselves, and in [One number per group: groupby](/course/open/data-groupby?lang=en), how to work out one number for each group of a table. Here, you saw that people use AI more than they trust it, with large differences between countries and groups, and that hype and fear both pull expectations away from what a tool does. Your `gap` showed more use than trust in four made-up countries, from 0.1 to 0.3. Your `label` showed two expectations too high, one too low and three close enough. And your `doubted` showed that the trained readers doubted 4 of 5 headlines that claim too much, and the others 1 of 5. Next on the route of this domain comes *Deciding together: citizens' assemblies, Polis and the Habermas machine*: how citizens can take part in decisions about AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_doubted, result_gap, result_label):
    L.wrap_up(result_gap, result_label, result_doubted, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
