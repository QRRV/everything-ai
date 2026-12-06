# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson decide-price-of-health. Route: course/route/lessen/onzekerheid.yaml. Checks and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("decide-price-of-health", "en")
    C = L.checks   # the six made-up treatments, the reference values, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_eu():
    quick_eu = L.choice(
        "quick-eu",
        question="The chance of rain is 0.2. Without an umbrella, rain has a utility of 50 for you and a dry day 100. What is the expected utility of going without one?",
        options={
            "right": "90",
            "mean": "75",
            "dry": "80",
            "swapped": "60, because rain is the worse outcome and so it weighs the most",
        },
        correct="right",
        why={
            "right": "0.2 × 50 + 0.8 × 100 = 10 + 80 = 90. In this lesson a public body weighs in the same way, with years of health in place of umbrellas.",
            "mean": "75 is the plain average of 50 and 100, as if rain were as likely as a dry day. How likely is rain here? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
            "dry": "0.8 × 100 = 80 counts the dry days only. What do the rainy days add? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
            "swapped": "Each utility is weighed by the probability of its own outcome: 50 by the chance of rain. Which probability goes with 100? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
        },
    )
    quick_eu
    return (quick_eu,)


@app.cell(hide_code=True)
def quick_check_line():
    quick_line = L.choice(
        "quick-line",
        question="Moving a real mail to the spam folder costs 3, and keeping a spam in the inbox costs 1. From which probability of spam should the filter move a mail?",
        options={
            "right": "From 0.75",
            "half": "From 0.5",
            "quarter": "From 0.25",
            "third": "From 0.33, because 1 against 3 is the ratio of the two costs",
        },
        correct="right",
        why={
            "right": "The line lies at `lost` / (`lost` + `missed`) = 3 / (3 + 1) = 0.75. A cost decided the threshold there; in this lesson a cost per year of health decides what a health system pays for.",
            "half": "0.5 is the line when both mistakes cost the same. Which mistake costs more here? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
            "quarter": "1 / (3 + 1) = 0.25 puts the cost of a missed spam on top. Which cost goes on top of the fraction? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
            "third": "1 / 3 compares the costs with each other. Where are moving and keeping worth the same on average? See [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en).",
        },
    )
    quick_line
    return (quick_line,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A health system has a fixed budget: money spent on one treatment cannot go to another. In the Netherlands the Zorginstituut advises the minister on what the basic health insurance, the basispakket, pays for. To compare a new cancer drug with a hip operation or a treatment for depression, it needs one number that fits all of them. Utilities made that possible for an umbrella; here a public body gives a number to a year of health, and to a life on the road.

    **An everyday example.** One bike costs 300 euros, another 500, and the dearer one lasts two years longer. The question is not whether 500 euros is a lot, but what the extra 200 buys: two extra years, so 100 euros per extra year.
    """)
    return


@app.cell(hide_code=True)
def predict_half_year():
    guess_half_year = L.guess(
        "half-year",
        question="A new treatment costs 50,000 euros more than the usual one and gives patients, on average, half a year more in full health. What does one extra year in full health cost with it?",
        options={
            "right": "100,000 euros",
            "same": "50,000 euros",
            "quarter": "25,000 euros",
            "never": "It cannot be said: health has no price, so money cannot be divided by it",
        },
        reveal="**100,000 euros.** 50,000 euros for half a year is 50,000 / 0.5 = 100,000 euros for a whole one. That number, the cost per year of health, is what this lesson is about; at that price the Zorginstituut finds a treatment too dear even for the heaviest diseases.",
    )
    guess_half_year
    return (guess_half_year,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A year of health as a number.** A **QALY** counts a year in full health as 1, and a year in worse health as its quality, a number from 0 to 1: a year at a quality of 0.5 counts as half a QALY. The qualities come from surveys in which many people weigh health states against each other. The QALYs of a treatment are its years times their quality, added up: two years at 0.9 and then three at 0.5 give 1.8 + 1.5 = 3.3 QALYs, against 5 for five years in full health.

        **The cost per QALY.** A new treatment is compared with the usual one: what does it cost more, and how many QALYs does it add? The extra cost divided by the extra QALYs is the cost per QALY. 40,000 euros more for 0.5 QALY more is 80,000 euros per QALY.

        **Reference values.** The Zorginstituut compares that cost with a reference value that grows with the burden of disease: the share of health a patient loses to the disease without the new treatment, from 0 for nothing to 1 for everything. Up to a burden of 0.4 a treatment may cost 20,000 euros per QALY, up to 0.7 50,000, and above that 80,000. Below 0.1 the Zorginstituut gives no reference value. A heavier disease may cost more per QALY, because help for the sickest counts for more.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **A guide, not a hard limit.** The Zorginstituut weighs four criteria together: is the care necessary, does it work, is it worth its cost, and can it be done. The reference value belongs to the third, and the minister decides. In the picture, D costs less per QALY than B and still falls outside, because D treats a lighter disease.

        **A life on the road.** Road safety weighs measures with the value of a statistical life: what a society is willing to pay to prevent one death of someone nobody can name in advance. In the Netherlands the KiM, the government's institute for transport policy, uses 6.3 million euros, in prices of 2020; in the United States the Department of Transportation uses 14.2 million dollars, for 2025. A measure that prevents 0.5 deaths a year on average is worth 0.5 × 6.3 = 3.15 million euros a year. For small risks there is the **micromort**, a chance of one in a million of dying: at 6.3 million euros per statistical life, one micromort is worth about 6.30 euros.
        """),
        L.watch_out("These numbers are averages over many people, and they leave things out: how rare a disease is, who gets the care, and the pull of one person in front of you over a statistical one. A cost per QALY helps to compare; the decision stays a human one."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### New words and symbols

    | Word | What it means | Example |
    |---|---|---|
    | **QALY** | a year in full health; a year in worse health counts as its quality, from 0 to 1 | 2 years at 0.9 and 3 at 0.5: 3.3 QALYs |
    | **micromort** | a chance of one in a million of dying | about 6.30 euros at 6.3 million euros per statistical life |
    | `return None` | gives back `None`, the value Python uses for nothing | no reference value below a burden of 0.1 |
    | `burden <= 0.4` | `True` when `burden` is at most 0.4, the edge included | `0.4 <= 0.4` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    This is how you weigh a new treatment against the usual one:

    1. Compute the QALYs of both: the years of every phase times their quality, added up.
    2. Subtract: what the new one costs more, and the QALYs it adds.
    3. Divide the extra cost by the extra QALYs: the cost per QALY.
    4. Compare it with the reference value for the burden of the disease: at most that value is within.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 to 3 for a new treatment of 52,000 euros against a usual one of 12,000. Run the cell.
    """)
    return


@app.cell
def example_treatment():
    usual = 2 * 0.8 + 3 * 0.6   # two years at 0.8, then three at 0.6
    new = 2 * 0.9 + 3 * 0.8
    extra = new - usual
    print(round(usual, 2), round(new, 2), round(extra, 2))
    per_qaly = (52000 - 12000) / extra
    print(round(per_qaly))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The usual treatment gives 1.6 + 1.8 = 3.4 QALYs, and the new one 1.8 + 2.4 = 4.2. The new one adds 0.8 QALY for 40,000 euros more: 40,000 / 0.8 = 50,000 euros per QALY. For a disease with a burden of 0.5 that is exactly the reference value, so it is within; for a disease with a burden of 0.3 it costs two and a half times as much as the reference value.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_qalys():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. QALYs

        `qalys(years, quality)` takes the years of every phase of a life and the quality in each phase, in the same order, and gives the QALYs. `total` starts at 0, and `for i in range(len(years))` goes through the phases. Replace the `...`: `total` plus the years of phase `i` times their quality.

        The check calls `qalys([2, 3], [0.9, 0.5])`: two years at 0.9 and then three at 0.5, and 3.3 must come back. Then five more, among them one long phase in full health and no phases at all.
        """),
        L.task("Add up the years of every phase times their quality."),
    ])
    return


@app.cell(hide_code=True)
def exercise_qalys():
    box_qalys = L.code_box("qalys", lines=5)
    box_qalys
    return (box_qalys,)


@app.cell(hide_code=True)
def check_qalys(box_qalys):
    result_qalys = L.check("qalys", box_qalys.value)
    result_qalys
    return (result_qalys,)


@app.cell(hide_code=True)
def hints_qalys():
    L.hints(
        "qalys",
        [
            "In the worked example, `usual` was `2 * 0.8 + 3 * 0.6`: the years of every phase times its quality, added up.",
            "`years[i]` is the length of phase `i`, and `quality[i]` its quality. Every round adds their product to what `total` already holds.",
            "`        total = total + ___ * quality[i]`",
        ],
        why="`total = total + years[i] * quality[i]` adds the years of every phase times their quality to the running total: 2 × 0.9 + 3 × 0.5 = 3.3 QALYs.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost_per_qaly():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The cost per QALY

        `cost_per_qaly(cost_new, cost_old, qalys_new, qalys_old)` takes what the new and the usual treatment cost, and the QALYs each one gives. It gives the cost per QALY: steps 2 and 3 of the recipe. Replace the two `...`: `extra_cost`, what the new treatment costs more than the usual one, and `extra_qalys`, the QALYs it adds. The last line, `return extra_cost / extra_qalys`, divides.

        The check calls `cost_per_qaly(60000, 20000, 4.5, 4.0)`: 40,000 euros more for 0.5 QALY more, and `80000.0` must come back. Then five more, among them a treatment that costs less than the usual one.
        """),
        L.task("Divide what the new treatment costs more by the QALYs it adds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost_per_qaly():
    box_cost_per_qaly = L.code_box("cost_per_qaly", lines=4)
    box_cost_per_qaly
    return (box_cost_per_qaly,)


@app.cell(hide_code=True)
def check_cost_per_qaly(box_cost_per_qaly):
    result_cost_per_qaly = L.check("cost_per_qaly", box_cost_per_qaly.value)
    result_cost_per_qaly
    return (result_cost_per_qaly,)


@app.cell(hide_code=True)
def hints_cost_per_qaly():
    L.hints(
        "cost_per_qaly",
        [
            "In the worked example, `extra` was `new - usual`, and the cost per QALY `(52000 - 12000) / extra`.",
            "What the new treatment costs more is its own cost minus the cost of the usual one. The QALYs it adds work the same way.",
            "`    extra_cost = cost_new - ___` and `    extra_qalys = ___ - qalys_old`",
        ],
        why="`extra_cost = cost_new - cost_old` is what the new treatment costs more, and `extra_qalys = qalys_new - qalys_old` the QALYs it adds: 40,000 / 0.5 = 80,000 euros per QALY.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reference_value():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The reference value

        `reference_value(burden)` takes the burden of a disease, from 0 to 1, and gives the reference value of the Zorginstituut in euros per QALY. The first `if` already gives back `None` below 0.1, and the second `if` catches the burdens up to 0.4. Replace the three `...`: the value up to a burden of 0.4, the condition for a burden up to 0.7, and the value above it.

        The check calls `reference_value(0.85)`: a heavy disease, and `80000` must come back. Then seven more, among them the edges 0.4 and 0.7 and a burden below 0.1.
        """),
        L.task("Give every band of the burden of disease its own reference value."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reference_value():
    box_reference_value = L.code_box("reference_value", lines=8)
    box_reference_value
    return (box_reference_value,)


@app.cell(hide_code=True)
def check_reference_value(box_reference_value):
    result_reference_value = L.check("reference_value", box_reference_value.value)
    result_reference_value
    return (result_reference_value,)


@app.cell(hide_code=True)
def hints_reference_value():
    L.hints(
        "reference_value",
        [
            "The function stops at the first `return` it reaches: a burden of 0.3 passes the first `if`, and stops at the second.",
            "A burden of exactly 0.4 still gets `20000`, and one of exactly 0.7 still gets `50000`. `<=` takes the edge in.",
            "`        return 20000`, then `    if burden <= ___:` and `    return ___`",
        ],
        why="Each `if` catches one band, from light to heavy, and the last `return 80000` catches every burden above 0.7: 0.85 is a heavy disease and gets 80,000 euros per QALY.",
    )
    return


@app.cell(hide_code=True)
def text_within():
    mo.md(r"""
    Your `reference_value` gives the line for every burden. The picture under your check draws it over all burdens from 0 to 1.

    ### Exercise 4. Within the reference value?
    """)
    return


@app.cell(hide_code=True)
def choice_within_cell():
    choice_within = L.choice(
        "within",
        question="Treatment B costs 75,000 euros per QALY, for a disease with a burden of 0.85. Treatment D costs 40,000 euros per QALY, for a disease with a burden of 0.35. Which is within its reference value?",
        options={
            "right": "Only B",
            "cheap": "Only D",
            "both": "Both",
            "neither": "Neither, because both cost more than 20,000 euros per QALY, the lowest reference value",
        },
        correct="right",
        why={
            "right": "At a burden of 0.85, B may cost 80,000 euros per QALY, and costs 75,000: within. At 0.35, D may cost 20,000, and costs 40,000: twice as much. The cheaper treatment falls outside, because its disease is lighter.",
            "cheap": "D is cheaper per QALY, but what may D cost at a burden of 0.35?",
            "both": "B is within. Which reference value goes with a burden of 0.35?",
            "neither": "20,000 is the value for the lighter diseases only. Which value goes with a burden of 0.85?",
        },
    )
    choice_within
    return (choice_within,)


@app.cell(hide_code=True)
def text_road():
    mo.md(r"""
    Your `cost_per_qaly` and `reference_value` together decide what the basic insurance pays for. Roads use another number: the value of a statistical life, 6.3 million euros.

    ### Exercise 5. A safer crossing
    """)
    return


@app.cell(hide_code=True)
def choice_road_cell():
    choice_road = L.choice(
        "road",
        question="A roundabout at a dangerous crossing costs 2 million euros a year and prevents 0.5 deaths a year on average. With a value of a statistical life of 6.3 million euros, is it worth its cost?",
        options={
            "right": "Yes: it is worth 3.15 million euros a year",
            "half": "No: 0.5 deaths is less than one life",
            "sure": "No: it costs 2 million euros and saves nobody for sure",
            "whole": "Only if it prevents at least one whole death a year, because half a life cannot be saved",
        },
        correct="right",
        why={
            "right": "0.5 × 6.3 million is 3.15 million euros a year, more than the 2 million it costs. A speed camera of 1 million euros a year that prevents 0.1 deaths would be worth 0.63 million: not worth its cost.",
            "half": "A statistical life adds up small chances over many people. What is 0.5 times 6.3 million euros?",
            "sure": "Nobody knows in advance whom it saves, and the value of a statistical life is made for exactly that. What are 0.5 deaths a year worth?",
            "whole": "0.5 fewer deaths a year is one fewer death every two years. What is that worth a year, at 6.3 million euros per life?",
        },
    )
    choice_road
    return (choice_road,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Six treatments, one budget

    The six made-up treatments of the picture come back, now each with its number of patients a year. Pick a rule and see what it pays for, what that costs in a year and how many QALYs it buys. Once your `cost_per_qaly` and `reference_value` pass their checks, the picture uses your own functions.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_rule = mo.ui.dropdown(options=C.RULE_NAMES["en"], value="by burden of disease (20,000 to 80,000)", label="Rule")
    explore_rule
    return (explore_rule,)


@app.cell(hide_code=True)
def explore_picture(box_cost_per_qaly, box_reference_value, explore_rule):
    mo.Html(C.explore_html(explore_rule.value, L.lang, C.learner_fn("cost_per_qaly", box_cost_per_qaly.value),
                           C.learner_fn("reference_value", box_reference_value.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    With the reference values by burden of disease, the six treatments cost 14.7 million euros a year and buy 648 QALYs. A flat 50,000 euros for every disease pays for A, D and F: 10.6 million euros for 640 QALYs, 4.1 million less for almost the same health. But then the patients of B and E, with the heaviest diseases, get nothing, and D, for a light disease, is paid for. The reference values choose to spend more per QALY on the sickest: a judgment about what matters, written down as a number.

    ### Where this idea comes from

    In 1968 the economist Thomas Schelling wrote the essay *The Life You Save May Be Your Own*. Asking what one named life is worth has no good answer, Schelling argued; asking what people will pay for a small drop in the risk of death, spread over many people, does. That is the value of a statistical life. In 1980 the decision analyst Ronald Howard proposed the micromort to talk about small risks. QALYs came into use in health economics in the 1970s and 1980s, and today agencies such as the Zorginstituut in the Netherlands and NICE in England use them to advise on what public health insurance pays for.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** [Take the umbrella? Expected utility](/course/open/decide-expected-utility?lang=en) gave every outcome a utility and chose the highest expected utility; here a public body gave a number to a year of health and to a statistical life, and used those numbers to compare treatments and road measures. The next lesson, *Seeing, doing, imagining: the ladder of causation*, asks another question about such numbers: does a treatment really cause the health it seems to bring?
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_road, choice_within, result_cost_per_qaly, result_qalys, result_reference_value):
    L.wrap_up(result_qalys, result_cost_per_qaly, result_reference_value, choice_within, choice_road)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
