# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-origins. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-origins", "en")
    C = L.checks   # applies, postponed and next_part, the days of the six parts in 2024 and now, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_down():
    quick_down = L.choice(
        "quick-down",
        question="In responsive regulation, a regulator stands at the warning letter, and the firm starts to cooperate. What does the regulator do next?",
        options={
            "up": "It goes one step up, to a civil penalty",
            "right": "It goes one step down, back to persuasion",
            "stay": "It stays at the warning letter",
            "top": "It goes straight to the top, since a firm that broke a rule once has shown that persuasion does not work for it",
        },
        correct="right",
        why={
            "right": "Right: the pyramid is firm yet forgiving, so the regulator steps down once the firm cooperates. A law can move in steps too: which parts of the AI Act apply from which day?",
            "up": "A regulator goes up only while a firm keeps breaking the rule. What does it do when the firm cooperates? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
            "stay": "Standing still gives a firm that cooperates nothing for its effort. Which way does the pyramid move then? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
            "top": "That would make the pyramid firm, but not forgiving. Where does a regulator go when a firm cooperates? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
        },
    )
    quick_down
    return (quick_down,)


@app.cell(hide_code=True)
def quick_check_capture():
    quick_capture = L.choice(
        "quick-capture",
        question="What is regulatory capture?",
        options={
            "bribe": "A regulator that takes bribes",
            "right": "A regulator that ends up serving the firms it should supervise",
            "fine": "A firm that is fined",
            "market": "A private regulator that a government licenses and audits, with firms that buy their checks from it and may switch to another",
        },
        correct="right",
        why={
            "right": "Right: capture needs no bribe, since a regulator can come to care about what the firms care about. A regulator can only enforce rules that already apply; from which day does each rule of the AI Act apply?",
            "bribe": "A bribe can play a part, but capture needs none: lobbying can make a regulator care about different things. Whom does the regulator end up serving? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
            "fine": "A fine is a step of the pyramid, not capture. Whose interests does a captured regulator serve? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
            "market": "That describes regulatory markets, a proposal that has to guard against capture itself. What is capture? See [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en).",
        },
    )
    quick_capture
    return (quick_capture,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A law on AI does not appear in one day. The AI Act took years from a first strategy to a text in the Official Journal, and even then its rules did not all apply at once: some started half a year later, others years later, and in 2026, a new law moved some days again. A firm that builds or uses AI has to know which rules apply to it today, and which come next; a regulator can only enforce a rule from the day it applies. In this lesson, you follow how the law came about, and you write functions that say which parts apply on a day, which parts a later text postponed, and which part comes next.

    **An everyday example.** Think of a school that gets new rules for phones. The rules are announced in June: from September, no phones during lessons; from January, none during breaks either. In the fall, the school postpones the second rule to April, since the lockers are not ready. A student who wants to know what holds on a given day has to look at the day of each rule, and at the latest version of the rules.
    """)
    return


@app.cell(hide_code=True)
def predict_years():
    guess_years = L.guess(
        "years",
        question="The European Commission proposed the AI Act on 21 April 2021. How long did it take until every part of it applied? Answer before you read on.",
        options={
            "three": "About three years, until the law was published in 2024",
            "four": "About four years, until 2025",
            "right": "More than seven years, until 2 August 2028",
            "never": "It will never fully apply, since the Digital Omnibus postponed all of its rules without a new date, so no firm knows when",
        },
        reveal="**More than seven years.** The proposal is dated 21 April 2021. The regulation was published in the Official Journal on 12 July 2024 and entered into force on 1 August 2024, but its parts start to apply in steps. After the changes of 2026, the last rules, for high-risk systems in products, apply from 2 August 2028: 2660 days after the proposal. In Exercise 1, you write the function that says which parts apply on a day.",
    )
    guess_years
    return (guess_years,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A strategy and guidelines.** On 25 April 2018, the European Commission published the Communication "Artificial Intelligence for Europe". It "sets out a European initiative on AI", with three aims: to "Boost the EU's technological and industrial capacity and AI uptake across the economy", to prepare for the socio-economic changes that AI brings, and to "Ensure an appropriate ethical and legal framework, based on the Union's values". The Communication announced ethics guidelines for AI, and a High-Level Expert Group on AI wrote them. After a draft in December 2018 that drew more than 500 comments, the group presented its Ethics Guidelines for Trustworthy AI on 8 April 2019. AI should be "lawful - respecting all applicable laws and regulations", "ethical - respecting ethical principles and values", and robust, and "The Guidelines put forward a set of 7 key requirements that AI systems should meet in order to be deemed trustworthy", among them human agency and oversight, transparency and accountability. Guidelines bind no one. On 19 February 2020, the Commission followed with a White Paper on AI, a step toward rules that do.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A proposal and a law.** On 21 April 2021, the Commission proposed the Artificial Intelligence Act, and it named its place after the White Paper: "This proposal aims to implement the second objective for the development of an ecosystem of trust by proposing a legal framework for trustworthy AI." Its legal basis "is in the first place Article 114 of the Treaty on the Functioning of the European Union (TFEU)", the article on the internal market, so that the same rules hold in every EU country; for some specific rules, the proposal rests "on Article 16 of the TFEU", the article on personal data. And "it follows a risk-based approach and imposes regulatory burdens only when an AI system is likely to pose high risks". Over the next three years, the European Parliament and the Council of the EU negotiated the text. The result, Regulation (EU) 2024/1689 of 13 June 2024, was published in the Official Journal on 12 July 2024, and its Article 113 says: "This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union." That day was 1 August 2024.
        """),
        mo.md(r"""
        **In force, but not yet applying.** Entering into force makes the regulation part of EU law; its rules start to apply later, part by part. Article 113 goes on: "It shall apply from 2 August 2026." Then come the exceptions. Chapters I and II, with the general provisions and the prohibited practices, apply from 2 February 2025, and a set of other chapters, among them the rules for general-purpose AI models, the governance and the penalties, from 2 August 2025. In the text of 2024, the rules for high-risk systems listed in Annex III, such as AI for hiring or for credit, followed the general day, 2 August 2026. Those for high-risk systems that are part of products under other EU laws, listed in Annex I, came a year later: Article 6(1) and the obligations that go with it applied from 2 August 2027. In the course, `C.PARTS_2024` holds these days for six parts, grouped and named by the course, and in Exercise 1, `applies(parts, date)` gives the parts that apply on a day.
        """),
        mo.md(r"""
        **The Digital Omnibus.** On 19 November 2025, the Commission published a proposal for a Digital Omnibus on AI. **Digital Omnibus** is the name of a package of proposals from the European Commission (November 2025) to simplify EU digital rules; it delays some AI Act deadlines and changes parts of the GDPR, for example on using personal data to train AI. For the part on AI, the steps followed within months: Parliament's plenary approved the agreement on 16 June 2026, the regulation is dated 8 July 2026, and it entered into force on 27 July 2026, three days after its publication. It moved the rules for high-risk systems to "2 December 2027 for stand-alone high-risk AI systems, and 2 August 2028 for high-risk AI systems embedded in products." It also made Articles 102 to 110, which change other EU laws, apply from 27 July 2026, six days before their old day. In the course, `C.PARTS` holds the days as they read after these changes. In Exercise 2, `postponed(before, after)` gives the parts whose day moved later, and in Exercise 3, `next_part(parts, date)` gives the part that starts to apply soonest after a day.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Digital Omnibus** | DIJ-ih-tul OM-nih-bus | a package of proposals from the European Commission (November 2025) to simplify EU digital rules; it delays some AI Act deadlines and changes parts of the GDPR, for example on using personal data to train AI | `C.PARTS` |
        """),
        L.watch_out("Omnibus is Latin for \"for all\": an omnibus law changes many rules in one text. The name says nothing about what it changes; the Digital Omnibus on AI changes the AI Act and two other regulations."),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 2 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. The six parts and their names are the course's own grouping, and a real part can hold exceptions with days of their own: the obligation to mark content made by AI, one of the transparency rules, was delayed to 2 December 2026."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out which rules of a law apply on a day:

    1. Find the day the law entered into force, and the article that says from when it applies.
    2. List the parts that have a day of their own, and the general day for all the rest.
    3. Compare each day with the day you ask about: a part applies from its own day on, that day included.
    4. Look for later texts that moved a day, and read the latest consolidated version.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.PARTS_2024` holds the day from which each of six parts of the AI Act applies in the text of 2024, and `C.PARTS` the days after the changes of 2026. A day is a whole number: the year, then the month and the day with two digits each, so 2 February 2025 is `20250202`. Run the cell.
    """)
    return


@app.cell
def example_parts():
    print(C.PARTS_2024)
    print(C.PARTS)
    print(20250202 < 20260802)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The year comes first, then the month, then the day, so a later day is always a larger number: `20250202 < 20260802` gives `True`, and comparing two days is comparing two numbers. On 2 February 2025, the prohibited practices apply, since their day is not later than that day. The rules for high-risk systems of Annex III moved from `20260802` in `C.PARTS_2024` to `20271202` in `C.PARTS`, 16 months later. In Exercise 1, you find which parts apply on a day, in Exercise 2, which parts were postponed, and in Exercise 3, which part comes next.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which parts apply

        `applies(parts, date)` gives the parts of the AI Act that apply on the day `date`, as a list of names. `parts` is a dictionary with the name of each part as key and the day from which it applies as value, like `C.PARTS`, and `date` is a day written the same way. The loop goes through the parts with `for name in parts:`, `parts[name]` is the day from which part `name` applies, and `found.append(name)` adds the part to the list `found`. A part applies from its own day on, that day included. Replace the `...` with the condition for a part that applies on `date`.

        The check calls `applies({"bans": 20250202, "high-risk": 20260802}, 20250601)`, which should give `["bans"]`. Then `applies({"bans": 20250202, "high-risk": 20260802}, 20240101)`, which should give `[]`, and `applies({"codes": 20250502, "bans": 20250202, "high-risk": 20260802}, 20270101)`, which should give `["codes", "bans", "high-risk"]`. Then more cases, with the parts of the AI Act and the days on which a part starts among them.
        """),
        L.task("Give each part whose day is not later than `date`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_applies():
    box_applies = L.code_box("applies", lines=7)
    box_applies
    return (box_applies,)


@app.cell(hide_code=True)
def check_applies(box_applies):
    result_applies = L.check("applies", box_applies.value)
    result_applies
    return (result_applies,)


@app.cell(hide_code=True)
def hints_applies():
    L.hints(
        "applies",
        [
            "`parts[name]` is the day from which the part `name` applies, and `date` is the day you ask about; both are whole numbers, and a later day is a larger number. Which comparison of the two says that the part has started on `date`?",
            "Check by hand with `applies({\"bans\": 20250202, \"high-risk\": 20260802}, 20250202)`: the bans start on 20250202, the day itself, so they apply; the high-risk rules start later. So the check expects `[\"bans\"]`.",
            "`        if ___[___] <= ___:`",
        ],
        why="`parts[name] <= date` takes a part from its own day on, that day included. In the cases that the check shows first, no part starts on the day the check asks about, so `<` instead of `<=` only shows up as wrong in the other cases, such as the prohibited practices on 2 February 2025.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_postponed():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What the Digital Omnibus postponed

        `postponed(before, after)` gives the parts whose day a later text moved to a later day, as a list of names. `before` holds the day of each part in the old text, like `C.PARTS_2024`, and `after` the day of each part in the new text, like `C.PARTS`, with the same parts as keys. The loop goes through the parts with `for name in before:`, `before[name]` is the old day of part `name` and `after[name]` its new day, and `moved.append(name)` adds the part to the list `moved`. A part was postponed only when its new day comes later; a part whose day stays the same, or comes sooner, was not postponed. Replace the `...` with the condition for a part that was postponed.

        The check calls `postponed({"bans": 20250202, "high-risk": 20260802}, {"bans": 20250202, "high-risk": 20271202})`, which should give `["high-risk"]`. Then `postponed({"bans": 20250202, "codes": 20250502}, {"bans": 20250202, "codes": 20250502})`, which should give `[]`, and `postponed({"codes": 20250502, "high-risk": 20260802, "products": 20270802}, {"codes": 20250502, "high-risk": 20271202, "products": 20280802})`, which should give `["high-risk", "products"]`. Then more cases, with the parts of the AI Act before and after the Digital Omnibus among them.
        """),
        L.task("Give each part whose new day is later than its old day."),
    ])
    return


@app.cell(hide_code=True)
def exercise_postponed():
    box_postponed = L.code_box("postponed", lines=7)
    box_postponed
    return (box_postponed,)


@app.cell(hide_code=True)
def check_postponed(box_postponed):
    result_postponed = L.check("postponed", box_postponed.value)
    result_postponed
    return (result_postponed,)


@app.cell(hide_code=True)
def hints_postponed():
    L.hints(
        "postponed",
        [
            "`before[name]` is the day of the part `name` in the old text, and `after[name]` its day in the new text. Which comparison of the two says that the part now starts later?",
            "Check by hand with `postponed({\"rules\": 20260802}, {\"rules\": 20260727})`: the new day, 20260727, is smaller than the old one, 20260802, so the part starts sooner, not later. So the check expects `[]`.",
            "`        if ___[___] > ___[___]:`",
        ],
        why="`after[name] > before[name]` takes a part only when its new day comes later. In the cases that the check shows first, no day moves earlier, so `!=` instead of `>` only shows up as wrong in the other cases, such as the changes to other laws, which the Digital Omnibus moved six days earlier.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_next_part():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. What comes next

        `next_part(parts, date)` gives the part of the AI Act that starts to apply soonest after the day `date`, or `None` when every part already applies. `parts` is a dictionary of parts and their days, like `C.PARTS`. `best` is the best part found so far, and `soonest` its day; `soonest` starts at `99999999`, a day later than any real day, so that the first part after `date` always beats it. The loop goes through the parts with `for name in parts:`, and when part `name` is better, `best = name` and `soonest = parts[name]` keep it. A part is better when its day comes after `date`, not on it, and sooner than `soonest`. Replace the `...` with that condition.

        The check calls `next_part({"bans": 20250202, "high-risk": 20260802}, 20250601)`, which should give `"high-risk"`. Then `next_part({"high-risk": 20260802, "bans": 20250202, "codes": 20250502}, 20240101)`, which should give `"bans"`, and `next_part({"bans": 20250202, "high-risk": 20260802}, 20270101)`, which should give `None`. Then more cases, with the parts of the AI Act and the days on which a part starts among them.
        """),
        L.task("Keep the part whose day comes after `date` and sooner than every part so far."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next_part():
    box_next_part = L.code_box("next_part", lines=9)
    box_next_part
    return (box_next_part,)


@app.cell(hide_code=True)
def check_next_part(box_next_part):
    result_next_part = L.check("next_part", box_next_part.value)
    result_next_part
    return (result_next_part,)


@app.cell(hide_code=True)
def hints_next_part():
    L.hints(
        "next_part",
        [
            "`parts[name]` is the day of the part `name`, `date` the day you ask about, and `soonest` the day of the best part so far. Which two comparisons must both hold, joined with `and`, before a part becomes the new `best`?",
            "Check by hand with `next_part({\"bans\": 20250202, \"high-risk\": 20260802}, 20250202)`: the bans start on 20250202, the day itself, so they do not come after it; the high-risk rules do. So the check expects `\"high-risk\"`.",
            "`        if ___[___] > ___ and ___[___] < ___:`",
        ],
        why="`parts[name] > date and parts[name] < soonest` keeps the part with the earliest day after `date`. In the cases that the check shows first, no part starts on the day the check asks about, so `>=` instead of `>` only shows up as wrong in the other cases, such as 2 August 2025, the day the rules for general-purpose AI start.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. One law for the whole EU

    Use the pictures of your `applies`, `postponed` and `next_part`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="The Commission based the AI Act in the first place on Article 114 of the TFEU, the article on the internal market. What does that choice say about the law?",
        options={
            "own": "That AI got an article of its own in the treaty",
            "rights": "That it is mainly a law about personal data",
            "ethics": "That the ethics guidelines of the expert group became binding as they were, word for word, for every firm in every EU country",
            "right": "That it sets the same rules for AI on the market of every EU country",
        },
        correct="right",
        why={
            "right": "Right: a law for the internal market sets one set of rules in place of a different set in each country, so an AI system that meets it may be offered in every EU country, and each part starts on the same day everywhere. Who checks, in each country, that firms keep to it?",
            "own": "The treaty has no article for AI; the Commission used an existing one, about the internal market. What do the same rules for that market bring?",
            "rights": "Article 16, on personal data, is the basis only for some specific rules. Which article comes in the first place, and what is it about?",
            "ethics": "Guidelines bind no one, and the law is a text of its own, with a risk-based approach. What does a law for the internal market set for the whole EU?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Enforcement pyramids and captured regulators](/course/open/law-regulation-theory?lang=en), you saw how a regulator enforces a law; here you saw how the EU's law on AI came about, and from which day each of its parts can be enforced. By your `applies`, not one part applied on 1 August 2024, two parts applied on 2 August 2025, and all six apply from 2 August 2028. By your `postponed`, the Digital Omnibus postponed the high-risk rules of Annex III by 16 months and those of Annex I by 12 months. By your `next_part`, the next part after 2 August 2025 was the changes to other laws, on 27 July 2026. In *What the AI Act covers: definition, scope and exceptions*, you look at what counts as an AI system under the Act, and where the Act does not reach.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_applies, result_next_part, result_postponed):
    L.wrap_up(result_applies, result_postponed, result_next_part, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
