# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-algorithm-register. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-algorithm-register", "en")
    C = L.checks   # share, top and missing, the register, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_high_risk():
    quick_high_risk = L.choice(
        "quick-high-risk",
        question="A municipality uses an AI system that assesses whether people who apply for a welfare benefit are entitled to it. Under the AI Act, is the system high-risk?",
        options={
            "toys": "No: only products such as toys are",
            "right": "Yes: benefits are an area of Annex III",
            "government": "No: the AI Act leaves governments out",
            "harm": "Only once it has decided wrongly about someone, since the AI Act calls a system high-risk by what it did",
        },
        correct="right",
        why={
            "right": "Right: essential public services and benefits are one of the eight areas of Annex III, and judging who may get a benefit is such a use. In which category of the Dutch register would such a system go?",
            "toys": "Products such as toys are the route of Annex I; Annex III adds uses in eight areas, and public benefits are one of them. Which route applies here? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "government": "Annex III names public authorities itself, such as for public benefits and services. Is judging who may get a benefit one of its areas? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "harm": "High-risk is about the use a system is meant for, before any harm, so that its requirements can prevent the harm. Which area of Annex III is this use? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
        },
    )
    quick_high_risk
    return (quick_high_risk,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="A table `df` has a column `\"kind\"`. What does `df.groupby(\"kind\").size()` give?",
        options={
            "kinds": "The number of different kinds",
            "right": "For each kind, how many rows have it",
            "rows": "The number of rows of the table",
            "letters": "For each row, how many letters its kind has, since size measures the text in a cell",
        },
        correct="right",
        why={
            "right": "Right: `.size()` after `groupby` counts the rows of each group, the same numbers as `value_counts`, sorted by name. How would you turn such a count into a share of all rows?",
            "kinds": "That is one number for the whole table; `.size()` after `groupby` gives one number per group. Which number? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "rows": "That is what `len(df)` gives, one number for the whole table; `.size()` after `groupby` gives one number per group. Which number? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "letters": "`.size()` counts rows, not letters; after `groupby`, it counts the rows of each group. Which number does each group get? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Dutch municipalities, ministries and agencies use algorithms to decide who gets a benefit, which tax return gets a second look, or which permit is checked. In [More algorithms that judged people](/course/open/rai-case-dutch-algorithms?lang=en), you saw that the people affected often could not see what counted, and that government bodies can describe their algorithms in the Algorithm Register. A list like that is only as useful as what is in it. Its data is open, so anyone can download it and count. In this lesson, you read the register's own download of 2 December 2026, and write functions that give the share of each group, the organizations of one kind with the most descriptions, and how often a field is left empty.

    **An everyday example.** A menu that lists the allergens of each dish helps, as long as the kitchen fills it in. A dish without a note can still hold nuts: an empty spot only says that nobody wrote anything there.
    """)
    return


@app.cell(hide_code=True)
def predict_high_risk():
    guess_high_risk = L.guess(
        "high-risk",
        question="On 2 December 2026, the Algorithm Register held 1,683 descriptions of algorithms. How many of them did the organizations file as high-risk AI systems? Answer before you read on.",
        options={
            "right": "45",
            "hundreds": "About 400",
            "half": "About 900",
            "most": "About 1,500: most algorithms of a government decide about people",
        },
        reveal="**45**, or 2.7%. The organizations filed 733 descriptions as impactful algorithms and 905 as other algorithms. Each organization chooses the category itself, by its own reading of the AI Act, and the rules of the AI Act for the systems of Annex III apply from 2 December 2027. In Exercise 1, you work out these shares, and in Exercise 3, how often a high-risk AI system leaves a field empty.",
    )
    guess_high_risk
    return (guess_high_risk,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The Algorithm Register.** In December 2022, State Secretary Van Huffelen launched the first version of the Algorithm Register, at algoritmes.overheid.nl; since then, every Dutch government organization can publish its algorithms in it. The Ministry of the Interior (BZK) leads it. Its guide, the Handreiking Algoritmeregister of May 2025, starts from "publish, unless": when in doubt, publish. What organizations submit is open data under CC0, so anyone may download and reuse it.

        **What goes in.** The guide sorts algorithms into four categories, as the picture shows. A: high-risk AI systems as the AI Act defines them, which must be placed in the register in any case; the motion of Dekker-Abdulaziz, adopted on 13 June 2023, asks the central government to register all new ones. B: impactful algorithms, used in a process with direct consequences for people or organizations, with a significant effect on the outcome, such as a risk scan or the choice of whom to check. C: algorithms published for other reasons, such as public debate, or questions that come often. D: exceptions, such as investigation, enforcement, defense and intelligence, which may be published partly or not at all.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The fields.** The Publication Standard of June 2024 sets the fields of a description: its name, organization, status and publication category, and fields such as the goal, the lawful basis, the impact assessments, such as a DPIA, human intervention, risk management, the data and the provider. The register publishes a description only when a few basic fields are filled in, such as the name, the organization, the status and the category. No field is required by law yet: the guide says that no legal obligation exists (yet), and in the end, registering itself is to become mandatory by law. The website shows that some empty fields were not filled in, and hides others: an empty lawful basis does not show at all. The download holds every field, filled or not.
        """),
        mo.md(r"""
        **The download as a table.** `C.REGISTER` holds the course's extract of the download of 2 December 2026: one row per description, 1,683 rows from 359 organizations, with the columns `"id"`, `"name"`, `"organization"`, `"org_id"`, `"kind"`, `"category"`, `"status"` and `"published"`, and six fields. `"kind"` is the course's reading of the register's code for each organization: `"municipality"`, `"province"`, `"water board"`, `"joint body"` for an organization that governments run together, such as an environmental service, `"ministry"`, `"independent body"` for an independent administrative body such as UWV, and `"other"`, such as the tax office and the police. `"category"` is `"high-risk AI"`, `"impactful"` or `"other"`, and `"status"` is `"in use"`, `"in development"` or `"out of use"`. The six fields, `"lawful_basis"`, `"impact_assessment"`, `"risks"`, `"human_oversight"`, `"data_sources"` and `"provider"`, hold `1` when the organization wrote anything there and `0` when the field is empty. The mean of such a column is the share of 1s, the filled fields, so 1 minus the mean is the share of empty ones.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **high-impact algorithm** | HY-IM-pakt AL-guh-rith-um | an algorithm used in a process with direct consequences for people or organizations, with a significant effect on the outcome, such as a risk scan or the choice of whom to check; the Dutch guide counts the high-risk AI systems among them, and asks that all of them go in the register | `"impactful"` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the guide of May 2025, the Publication Standard of June 2024 and the download of 2 December 2026, as the course read them. The register changes every day, and the rules about what must go in it can change too."),
        L.watch_out("A filled field is not a good field, and an empty field is not proof that nothing was done. The course counts any text as filled, even \"n.v.t.\", Dutch for not applicable; an assessment can have been done and not written down, or not have been needed. Each organization chooses its category itself. And what is not in the register at all, the download cannot show."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To read a description in the register, as the course simplifies it:

    1. Which organization wrote it, and what kind of government body is that?
    2. Which category did the organization choose: high-risk AI, impactful or other?
    3. Is the algorithm in use, in development or out of use?
    4. Which fields are filled in: the lawful basis, the impact assessments, the risks, human oversight, the data, the provider?
    5. What does an empty field mean here: not done, not written down, or not needed?
    6. Which algorithms of this organization are not in the register at all?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.REGISTER` holds the 1,683 descriptions, with the columns `"organization"`, `"category"`, `"status"` and `"risks"` among them. The cell shows four columns of the first three rows, then the number of rows, the number of descriptions per category, and the mean of `"risks"`. Run the cell.
    """)
    return


@app.cell
def example_register():
    print(C.REGISTER[["organization", "category", "status", "risks"]].head(3))
    print(len(C.REGISTER))
    print(C.REGISTER["category"].value_counts())
    print(C.REGISTER["risks"].mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first three rows are descriptions of the ABG-organisatie, a joint body, and all three say something about their risks. `len(C.REGISTER)` counts `1683` rows. `value_counts` gives `905` descriptions in the category other, `733` impactful and `45` high-risk AI, the most frequent first. `C.REGISTER["risks"].mean()` gives about `0.92`: in 92 of every 100 descriptions, the field about risks holds some text, so in about 8 it is empty. In Exercise 1, `share` gives the share of each group in percent; in Exercise 2, `top` gives the organizations of one kind with the most descriptions; in Exercise 3, `missing` gives per group how often a field is empty.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What share does each group have?

        `share(register, by)` gives, per group of the column `by`, the share of the descriptions in percent: the number of rows of the group, divided by the number of rows of `register`, times 100. `register` is a table like `C.REGISTER`, and `by` is the name of a column, such as `"category"`. Replace the `...` with an expression that gives a Series with a percentage for each group.

        The check calls `share(C.REGISTER, "category")`, which should give `{"high-risk AI": 2.67, "impactful": 43.55, "other": 53.77}`, as the check writes a Series, rounded. Then `share(C.REGISTER, "status")`, which should give `{"in development": 4.99, "in use": 90.79, "out of use": 4.22}`. Then more cases, with the column `"kind"` and the first 300 rows of `C.REGISTER` among them.
        """),
        L.task("Make `share` give, per group of `by`, the percentage of the rows of `register`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=3)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`groupby` splits the rows of `register` into groups by the column in `by`, and `.size()` counts the rows of each group. `len` gives the number of rows of a whole table. What do you multiply a share by to get a percentage?",
            "Check by hand with `C.REGISTER`: it has 1,683 rows, and 45 of them are high-risk AI systems, so their share is `100 * 45 / 1683`, about `2.67`. So the check expects `{\"high-risk AI\": 2.67, \"impactful\": 43.55, \"other\": 53.77}`.",
            "`    return 100 * register.groupby(___).___() / ___(register)`",
        ],
        why="`100 * register.groupby(by).size() / len(register)` counts the rows per group, divides by all rows, and multiplies by 100. In the cases that the check shows first, the table is the whole register, of 1,683 rows, so dividing by 1683 only shows up as wrong in the other cases, such as the first 300 rows.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_top():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which organizations describe the most?

        `top(register, kind, n)` gives the `n` organizations of the kind `kind` with the most descriptions, with their number of descriptions: first keep the rows of `register` whose `"kind"` is `kind`, then count how often each value of `"organization"` appears, the most frequent first, and keep the first `n`. `.head(n)` keeps the first `n` values of a Series. Replace the `...` with an expression that does all three.

        The check calls `top(C.REGISTER, "municipality", 5)`, which should give `{"Gemeente Amsterdam": 72, "Gemeente Den Haag": 55, "Gemeente Utrecht": 45, "Gemeente Rotterdam": 30, "Gemeente Almere": 18}`. Then more cases, with the provinces, the ministries and the independent bodies among them.
        """),
        L.task("Make `top` give the `n` organizations of the kind `kind` with the most descriptions, and their counts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top():
    box_top = L.code_box("top", lines=3)
    box_top
    return (box_top,)


@app.cell(hide_code=True)
def check_top(box_top):
    result_top = L.check("top", box_top.value)
    result_top
    return (result_top,)


@app.cell(hide_code=True)
def hints_top():
    L.hints(
        "top",
        [
            "A comparison such as `register[\"kind\"] == kind` gives `True` or `False` for each row, and `register[...]` with it keeps the rows where it is `True`. From those rows, pick the column `\"organization\"`: `value_counts` counts each value, the most frequent first, and `.head(n)` keeps the first `n`.",
            "Check by hand with `C.REGISTER`: among the rows of the municipalities, Amsterdam appears 72 times, Den Haag 55 times, Utrecht 45 times, Rotterdam 30 times and Almere 18 times, and the next is Oss, with 17. So the check expects `{\"Gemeente Amsterdam\": 72, \"Gemeente Den Haag\": 55, \"Gemeente Utrecht\": 45, \"Gemeente Rotterdam\": 30, \"Gemeente Almere\": 18}`.",
            "`    return register[register[___] == ___][___].___().head(___)`",
        ],
        why="`register[register[\"kind\"] == kind][\"organization\"].value_counts().head(n)` keeps the rows of the kind, counts each organization, and keeps the first `n`. In the case that the check shows first, `n` is 5, so a fixed `.head(5)` only shows up as wrong in the other cases, such as the three provinces.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How often is a field empty?

        `missing(register, by, field)` gives, per group of the column `by`, the share of the descriptions in which the field `field` is empty, in percent. `register` is a table like `C.REGISTER`, `by` is the name of a column such as `"category"`, and `field` is the name of one of the six fields, such as `"risks"`. A field holds `1` when it is filled in and `0` when it is empty. Replace the `...` with an expression that gives a Series with a percentage for each group.

        The check calls `missing(C.REGISTER, "category", "risks")`, which should give `{"high-risk AI": 15.56, "impactful": 6.41, "other": 8.62}`. Then `missing(C.REGISTER, "category", "impact_assessment")`, which should give `{"high-risk AI": 53.33, "impactful": 48.57, "other": 64.31}`. Then more cases, with the columns `"kind"` and `"status"` among them.
        """),
        L.task("Make `missing` give, per group of `by`, the percentage of the rows of `register` with a 0 in `field`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=3)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`groupby` splits the rows of `register` into groups by the column in `by`; pick the column in `field`, and `.mean()` of a column of 0s and 1s gives the share of 1s, the filled fields. What do you take that share away from to get the empty share, and what do you multiply by to get a percentage?",
            "Check by hand with `C.REGISTER`: of the 45 high-risk AI systems, 7 say nothing about their risks, and `100 * 7 / 45` is about `15.56`. So the check expects `{\"high-risk AI\": 15.56, \"impactful\": 6.41, \"other\": 8.62}`.",
            "`    return 100 * (1 - register.groupby(___)[___].___())`",
        ],
        why="`100 * (1 - register.groupby(by)[field].mean())` takes per group the share of filled fields, takes it away from 1, and multiplies by 100. In the cases that the check shows first, the groups are the publication categories, so a fixed `\"category\"` only shows up as wrong in the other cases, such as the kinds of organization.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. An empty field

    In the download, 24 of the 45 high-risk AI systems name no impact assessment at all, not even in the list of assessments.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="What does an empty field in the register tell you, by the guide and the Publication Standard?",
        options={
            "broke": "That the organization broke the law",
            "right": "Only that nothing was written there: no field is required by law yet",
            "none": "That no assessment was ever done",
            "deleted": "That BZK deleted the text when it checked the description, since every new description is checked by hand before the register publishes it",
        },
        correct="right",
        why={
            "right": "Right: the guide says that no field is mandatory yet, since no legal obligation exists (yet), and the Publication Standard has a field to explain why an assessment was not done, since one may not have been needed. What would you ask the organization?",
            "broke": "No law requires these fields yet, as the guide says. What does an empty field show, then?",
            "none": "An assessment can have been done and not written down, or not have been needed: the Publication Standard has a field to explain why an assessment was not done. What does an empty field show for sure?",
            "deleted": "The register checks new descriptions by hand, but BZK and ICTU never change a description without explicit permission, and the organization stays responsible for it. Who left the field empty?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en), you saw which AI systems the AI Act calls high-risk; in [More algorithms that judged people](/course/open/rai-case-dutch-algorithms?lang=en), you saw why people need to see the algorithms that judge them; and in [One number per group: groupby](/course/open/data-groupby?lang=en), you counted per group. Here, by your `share`, 2.7% of the 1,683 descriptions are high-risk AI systems, and almost two in three come from municipalities. By your `top`, Amsterdam has the most descriptions, 72. By your `missing`, an impact assessment is missing from 53.3% of the high-risk AI systems, and a lawful basis from 26.7%. The register shows what organizations chose to write down, not everything they use. In *Dutch AI policy and the public debate*, you see how the Dutch government steers AI, and who shapes the debate about it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_missing, result_share, result_top):
    L.wrap_up(result_share, result_top, result_missing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
