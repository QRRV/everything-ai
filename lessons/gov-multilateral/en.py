# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-multilateral. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-multilateral", "en")
    C = L.checks   # in_none, how_many and spread, the member states of the UN, the seven efforts, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Summits and red lines](/course/open/gov-ai-summits?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sets():
    quick_sets = L.choice(
        "quick-sets",
        question="What did `dropped(before, after)`, with `before - after`, give?",
        options={
            "both": "The names in both sets",
            "right": "The names in `before` that are missing from `after`",
            "newcomers": "The names in `after` that are missing from `before`",
            "either": "Every name in at least one of the two sets, each name once, from A to Z",
        },
        correct="right",
        why={
            "right": "Right: seven names of Bletchley were missing from Paris, the United States and the United Kingdom among them. How would you find the countries that are missing from every list?",
            "both": "The names in both sets come from `before & after`. Which names does `-` keep? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
            "newcomers": "That is `after - before`, with the sets turned around. From which set does `before - after` take its names? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
            "either": "Every name in at least one set comes from <code>before &#124; after</code>. What does `-` take away? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
        },
    )
    quick_sets
    return (quick_sets,)


@app.cell(hide_code=True)
def quick_check_declarations():
    quick_declarations = L.choice(
        "quick-declarations",
        question="What holds for the declarations of the four AI summits, from Bletchley Park to New Delhi?",
        options={
            "council": "Only the members of the UN Security Council may sign them",
            "right": "None of them binds the countries that sign it",
            "us": "The United States signed all four",
            "law": "Each one is a treaty, so a country that signs it has to change its own laws to match",
        },
        correct="right",
        why={
            "right": "Right: a signature is a promise to cooperate, not a law. If no declaration binds anyone, who makes rules for AI between countries?",
            "council": "Dozens of countries signed each declaration, from Kenya to Chile. Who could sign? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
            "us": "The United States and the United Kingdom did not sign in Paris. Which declaration did the United States skip? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
            "law": "None of the declarations is a treaty. What does a signature under a declaration promise? See [Summits and red lines](/course/open/gov-ai-summits?lang=en).",
        },
    )
    quick_declarations
    return (quick_declarations,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Who makes the rules for AI in the whole world? No single body does. In [Summits and red lines](/course/open/gov-ai-summits?lang=en), a different group of countries signed at each summit. Next to the summits, the OECD has principles, the G7 a code of conduct, UNESCO a recommendation, the African Union a strategy, and the UN a scientific panel and a dialogue. Their work overlaps, no body stands above the others, and many countries take part in none of them. In this lesson, you work with the lists of who takes part where, as a dict of sets, and count which countries are left out.

    **An everyday example.** A child in a town plays football at a club, swims at the pool and sings in a choir. The club, the pool and the choir each have their own rules, and some overlap, such as on safety. Nobody makes rules for all three, and a child who joins none of them has a say in none of those rules.
    """)
    return


@app.cell(hide_code=True)
def predict_none():
    guess_none = L.guess(
        "none",
        question="In September 2024, an advisory body of the UN looked at seven international efforts on AI outside the UN, such as the OECD AI Principles and the Bletchley Declaration. Of the 193 member states of the UN, how many took part in none of the seven? Answer before you read on.",
        options={
            "right": "About 120",
            "ten": "About 10",
            "fifty": "About 50",
            "all": "None: every country takes part in at least one, since AI concerns all of them",
        },
        reveal="**About 120: 118.** The report *Governing AI for Humanity* counts 118 countries in none of the seven, most of them in the Global South, and 7 in all seven: Canada, France, Germany, Italy, Japan, the United Kingdom and the United States, the countries of the G7. In Exercise 1, you count it again with the lists of today.",
    )
    guess_none
    return (guess_none,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Many bodies.** The OECD adopted its AI Principles in May 2019 and updated them in May 2024. On 3 December 2026, 47 adhere to them: the 38 members of the OECD, 8 other countries such as Brazil, Egypt and Singapore, and the European Union. The G20 drew its AI Principles of June 2019 from them. GPAI, the Global Partnership on AI, started in June 2020 with 15 founding members and joined forces with the OECD in July 2024; its list holds 47 countries and the EU. The G7 launched the Hiroshima AI Process in May 2023, and on 30 October 2023 its leaders welcomed guiding principles and a code of conduct for organizations that develop advanced AI systems. The Friends Group of that process, "a voluntary framework of countries supporting the spirit of the Hiroshima AI Process", had 69 countries and the EU in August 2026. On 25 November 2021, the 193 member states of UNESCO adopted the Recommendation on the Ethics of Artificial Intelligence, which bans the use of AI for social scoring and mass surveillance; the United States announced on 22 July 2025 that it would leave UNESCO again, from December 2026.

        **The United Nations.** In September 2024, the advisory body of the UN on AI wrote in its report *Governing AI for Humanity*: "There is, today, a global governance deficit with respect to AI." It took seven efforts outside the UN and counted: 7 countries took part in all of them, and 118 in none. According to the report, that leaves gaps in representation, coordination and implementation. Its first two recommendations were a scientific panel and a dialogue. The General Assembly adopted the Global Digital Compact on 22 September 2024, as part of the Pact for the Future, and on 26 August 2025, by consensus, it created both: an Independent International Scientific Panel on AI, 40 experts for three years with one report a year, and a Global Dialogue on AI Governance, launched on 25 September 2025, with a first session in Geneva on 6 and 7 July 2026 and the next in New York in 2027. On 12 February 2026, the General Assembly appointed the 40 experts by 117 votes to 2, the United States and Paraguay; Yoshua Bengio and Maria Ressa chair the panel.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **A regime complex.** No body stands above the others. Emma Klein and Stewart Patrick of the Carnegie Endowment (March 2024) call such a whole a regime complex: "A regime complex is a collage of overlapping multilateral arrangements involving different actors, functions, and principles". They add that regime complexes are "nonhierarchical and modular": no part holds authority over another. Climate change, global health and cyberspace have one as well. One body can move ahead when another is stuck, and the price is rules that differ, work done twice, and gaps.

        **The Global Majority.** Aubra Anthony, Lakshmee Sharma and Elina Noor of the Carnegie Endowment (April 2024) use the term Global Majority for "the demographic majority of the world's population", and speak of the Global South for countries. They write that the Global South is often treated "as a market of users and consumers rather than as an equal partner" in making and governing AI. Its countries ask for a voice in several places. The African Union, with 55 member states, became a permanent member of the G20 in September 2023, and in July 2024 its Executive Council, meeting in Accra, endorsed a Continental AI Strategy, "an Africa-centric, development-focused approach to AI". The Global Digital Compact calls for "a balanced, inclusive and risk-based approach to the governance of artificial intelligence", and the UN panel has two co-chairs, one from a developed and one from a developing country.

        **The lists in code.** `C.CLUBS` is a dict with seven efforts outside the UN, close to the sample of the UN report: `"G7"`, `"G20"`, `"OECD principles"` (the adherents to the OECD AI Principles), `"GPAI"`, `"Bletchley"`, `"Seoul"` (the statement of the ministers) and `"Hiroshima friends"` (the Friends Group), in that order. Each value is a frozenset with the names that take part, such as `"Kenya"`, `"European Union"` and `"African Union"`. `C.UN` holds the 193 member states of the UN, with short names such as `"South Korea"` and `"Vietnam"`. Where the UN report counted the group that drafted the AI convention of the Council of Europe, the course counts the Friends Group of Hiroshima.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **regime complex** | reh-ZHEEM KOM-pleks | a whole of bodies and agreements on one issue that overlap, without one body above the others, such as the efforts on AI | `C.CLUBS` |
        | **Global Majority** | GLOH-bul muh-JOR-ih-tee | the demographic majority of the world's population; for countries, people often speak of the Global South | |
        | `.values()` | VAL-yooz | gives the values of a dict, one by one, such as the set of each effort | `for members in C.CLUBS.values():` |
        """),
        L.watch_out("This lesson is not legal advice. Adhering to principles or joining a group binds no one: none of these efforts is a treaty. The course read the lists as they stood on 3 December 2026, and lists change: the United States leaves UNESCO in December 2026, and the pages of GPAI give 46 or 47 countries; the course follows the list."),
        L.watch_out("Adhering to the OECD AI Principles is not the same as being a member of the OECD: 8 countries adhere without being members. The UN report did not count a country as taking part through the EU or the African Union alone; in `C.CLUBS`, `\"European Union\"` and `\"African Union\"` are names of their own, outside `C.UN`."),
        L.watch_out("118 is the count of the UN report, with its own seven efforts and its own dates. With the lists of the course, your count comes out a little different."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find who takes part where, with a dict of sets:

    1. Put the members of each effort in a set, and the sets in a dict, under the name of the effort.
    2. Go through the sets with `for members in clubs.values():`.
    3. Gather every member of every effort in one set with <code>&#124;</code>, starting from an empty `set()`.
    4. A country in none: in your list of countries, and not in that gathered set.
    5. To count per country: start at 0, and add 1 for each set that holds the country.
    6. To count how often each count comes by: use the count as a key, as when you count words.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.CLUBS`? The cell shows the number of member states of the UN and of efforts, the names of the efforts in order, the size of GPAI and whether Senegal is in it, and the members of the G20 that do not adhere to the OECD principles, from A to Z. Run the cell.
    """)
    return


@app.cell
def example_clubs():
    print(len(C.UN), len(C.CLUBS))
    print(list(C.CLUBS))
    print(len(C.CLUBS["GPAI"]), "Senegal" in C.CLUBS["GPAI"])
    print(sorted(C.CLUBS["G20"] - C.CLUBS["OECD principles"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `list(C.CLUBS)` gives the keys in their order: `['G7', 'G20', 'OECD principles', 'GPAI', 'Bletchley', 'Seoul', 'Hiroshima friends']`. `C.CLUBS["GPAI"]` holds `48` names, 47 countries and the European Union, and `"Senegal"` is one of them: `True`. `C.CLUBS["G20"] - C.CLUBS["OECD principles"]` gives `['African Union', 'China', 'India', 'Indonesia', 'Russia', 'Saudi Arabia', 'South Africa']`: the six countries that the OECD names itself, and the African Union. In Exercise 1, `in_none` gives the countries in none of the efforts; in Exercise 2, `how_many` counts for each country in how many efforts it takes part; in Exercise 3, `spread` counts how many countries take part in 0, 1, 2 or more efforts.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_in_none():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who takes part in none?

        `in_none(countries, clubs)` gives the countries in `countries` that take part in none of the efforts in `clubs`. `countries` is a set of names, such as `C.UN`, and `clubs` a dict of sets, such as `C.CLUBS`. `inside` starts as an empty `set()`, and the loop goes through `clubs.values()`, the sets of `clubs`, one `members` at a time, and adds their names to `inside`. Replace the `...` with an expression that gives the countries of `countries` that are missing from `inside`.

        The check calls `in_none({"Bolivia", "Kenya", "Morocco", "Nepal"}, C.CLUBS)`, which should give `{"Bolivia", "Nepal"}`. Then `in_none({"Cuba", "India", "Vietnam"}, C.CLUBS)`, which should give `{"Cuba"}`. Then more cases, with all of `C.UN`, a dict without efforts, and small dicts of a few countries among them.
        """),
        L.task("Make `in_none` give the countries of `countries` that are missing from `inside`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_none():
    box_in_none = L.code_box("in_none", lines=6)
    box_in_none
    return (box_in_none,)


@app.cell(hide_code=True)
def check_in_none(box_in_none):
    result_in_none = L.check("in_none", box_in_none.value)
    result_in_none
    return (result_in_none,)


@app.cell(hide_code=True)
def hints_in_none():
    L.hints(
        "in_none",
        [
            "After the loop, `inside` holds every name in at least one effort, and `countries` the countries to look at. Which sign takes the names of one set away from another?",
            "Check by hand with `in_none({\"Cuba\", \"India\", \"Vietnam\"}, C.CLUBS)`: India takes part in five efforts and Vietnam in the Friends Group of Hiroshima, and Cuba in none. So the check expects `{\"Cuba\"}`.",
            "`    return countries ___ inside`",
        ],
        why="`countries - inside` keeps the countries that are in no set of `clubs`. The check first shows cases in which every country in an effort is in the Friends Group of Hiroshima, the last set of `C.CLUBS`, so a function that takes away `members`, which still holds that last set after the loop, only goes wrong in the other cases, such as `in_none(C.UN, C.CLUBS)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_how_many():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. In how many?

        `how_many(countries, clubs)` gives a dict with a count for each country in `countries`: in how many efforts of `clubs` it takes part. For each `country`, `counts[country]` starts at 0, and the inner loop goes through `clubs.values()`, one `members` at a time; when the condition after `if` holds, the count goes up by 1. Replace the `...` with that condition: `country` is one of the names in `members`.

        The check calls `how_many({"Nepal", "Thailand"}, C.CLUBS)`, which should give `{"Nepal": 0, "Thailand": 1}`. Then `how_many({"Haiti", "Kazakhstan", "Uzbekistan"}, C.CLUBS)`, which should give `{"Haiti": 0, "Kazakhstan": 1, "Uzbekistan": 1}`. Then more cases, with all of `C.UN`, China and India, and the EU and the African Union among them.
        """),
        L.task("Make the condition hold when `country` is one of the names in `members`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_how_many():
    box_how_many = L.code_box("how_many", lines=9)
    box_how_many
    return (box_how_many,)


@app.cell(hide_code=True)
def check_how_many(box_how_many):
    result_how_many = L.check("how_many", box_how_many.value)
    result_how_many
    return (result_how_many,)


@app.cell(hide_code=True)
def hints_how_many():
    L.hints(
        "how_many",
        [
            "The condition asks whether `country` is one of the names in the set `members`. Which keyword asks whether a value is in a set, as with `\"Senegal\"` and GPAI in the worked example?",
            "Check by hand with `how_many({\"Nepal\", \"Thailand\"}, C.CLUBS)`: Thailand only takes part in the Friends Group of Hiroshima, and Nepal in none of the seven efforts. So the check expects `{\"Nepal\": 0, \"Thailand\": 1}`.",
            "`            if country ___ members:`",
        ],
        why="`country in members` is `True` for each set that holds the country, and each time, the count goes up by 1. The check first shows cases with each country in one effort at most, so a function that sets the count to 1 instead of adding 1 only goes wrong in the other cases, such as `how_many({\"China\", \"India\"}, C.CLUBS)`, where India takes part in five.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spread():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The spread

        `spread(counts)` turns a dict of counts, such as the one `how_many` gives, into a dict of bars: for each number of efforts, how many countries have that number. `bars` starts empty, and the loop goes through `counts.values()`, one `number` at a time. If `number` is a key of `bars` already, its value should go up by 1; if not, it gets the value 1. Replace the `...` with the new value of `bars[number]`. `C.COUNTS` holds the counts of all 193 member states, as `how_many(C.UN, C.CLUBS)` gives them.

        The check calls `spread({"Bolivia": 0, "Cuba": 0, "India": 5})`, which should give `{0: 2, 5: 1}`. Then `spread({"Egypt": 3, "Kenya": 3, "Morocco": 1})`, which should give `{3: 2, 1: 1}`. Then more cases, with `C.COUNTS` and an empty dict among them.
        """),
        L.task("Make `bars[number]` go up by 1 when `number` comes by again."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread():
    box_spread = L.code_box("spread", lines=9)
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
            "`bars[number]` holds how many countries had this `number` so far. What should it hold after one more?",
            "Check by hand with `spread({\"Egypt\": 3, \"Kenya\": 3, \"Morocco\": 1})`: the number 3 comes by twice, and the number 1 once. So the check expects `{3: 2, 1: 1}`.",
            "`            bars[number] = bars[number] ___ 1`",
        ],
        why="`bars[number] + 1` counts one more country for this number, the same way as counting words in a dict. The check first shows cases in which a number comes by twice at most, so a function that writes 2 instead of adding 1 only goes wrong in the other cases, such as `spread(C.COUNTS)`, where 119 countries have 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_regime():
    mo.md(r"""
    ### Exercise 4. Who is in charge?

    The OECD, the G7, the African Union and the UN each work on rules for AI, and some countries take part in all of them.
    """)
    return


@app.cell(hide_code=True)
def choice_regime_cell():
    choice_regime = L.choice(
        "regime",
        question="Which of these bodies can overrule the others?",
        options={
            "un": "The UN, since all 193 member states are in it",
            "g7": "The G7, since the largest AI companies are based in its countries",
            "right": "None of them: each covers a part, and none has authority over another",
            "oecd": "The OECD, since its principles came first, in 2019, and the G20 drew its own principles from them",
        },
        correct="right",
        why={
            "right": "Right: that is what makes the whole a regime complex, nonhierarchical and modular. What does that mean for the 119 countries that take part in none of the seven?",
            "un": "The General Assembly can create a panel and a dialogue, and its resolutions on AI bind no member. Who would have to agree before a rule of the UN holds for AI?",
            "g7": "The G7 wrote a code of conduct, and organizations follow it of their own accord. Can 7 countries set rules for the other 186?",
            "oecd": "Coming first gives no authority: the G20 chose to draw on the OECD principles. Can an adherent leave them aside?",
        },
    )
    choice_regime
    return (choice_regime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Summits and red lines](/course/open/gov-ai-summits?lang=en), sets held who signed which declaration. Here, a dict of sets holds who takes part in which effort. By your `in_none`, 119 of the 193 member states of the UN take part in none of the seven efforts in `C.CLUBS`, close to the 118 of the UN report with its own seven. By your `how_many` and `spread`, 7 countries take part in all seven, the countries of the G7, and 27 in three. No body stands above the others, which makes AI governance a regime complex, and the countries of the Global Majority ask for a voice in it. In *Why training costs millions*, you work out what training a large model costs; after that, you see how countries try to govern AI through the chips it runs on.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_regime, result_how_many, result_in_none, result_spread):
    L.wrap_up(result_in_none, result_how_many, result_spread, choice_regime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
