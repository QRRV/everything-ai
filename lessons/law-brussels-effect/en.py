# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-brussels-effect. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-brussels-effect", "en")
    C = L.checks   # extra, one_version and missing, the users of the translation app, the costs, the firms A to E, the rules and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_window():
    quick_window = L.choice(
        "quick-window",
        question="In the course's made-up technology without a sandbox, enough was known from year 5. Why could no law change the technology in time?",
        options={
            "never": "Enough was never known",
            "right": "By year 5, a change cost more than the budget",
            "sandbox": "The AI Act allowed no rules before a sandbox",
            "cheap": "A change got cheaper every year, so the lawmaker could wait as long as it took and still change the technology",
        },
        correct="right",
        why={
            "right": "Right: by year 5, when enough is known, a change costs 7 million euros, more than the budget of 5; in year 4, too little is known. Once a rule exists, how far can it reach?",
            "never": "From year 5, 0.8 of the needed evidence is in, so enough is known. What stood in the way then? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
            "sandbox": "The AI Act sets up sandboxes; it does not forbid rules before them. What stood in the way in year 5? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
            "cheap": "A change got more expensive as the technology spread, from 0.1 million euros in year 0 to 7 million in year 5. What did that mean in year 5? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
        },
    )
    quick_window
    return (quick_window,)


@app.cell(hide_code=True)
def quick_check_precaution():
    quick_precaution = L.choice(
        "quick-precaution",
        question="What does the precautionary principle allow a lawmaker to do?",
        options={
            "ban": "Ban every new technology",
            "wait": "Wait until a harm is proven",
            "right": "Act before the evidence about a harm is complete",
            "sandbox": "Skip the evidence by letting firms test their products in a sandbox, where no rules apply at all",
        },
        correct="right",
        why={
            "right": "Right: when an activity may cause serious harm, a lack of full scientific certainty should not be a reason to postpone protective measures. Can a strict rule made in one place protect people elsewhere?",
            "ban": "The principle asks for protective measures where serious harm may come, not a ban on everything new. What does it allow? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
            "wait": "Waiting for proof is what the principle argues against. What does it allow instead? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
            "sandbox": "A sandbox runs under the supervision of a regulator, with safeguards, and the precautionary principle is about acting on incomplete evidence. What does it allow? See [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en).",
        },
    )
    quick_precaution
    return (quick_precaution,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    The EU makes rules for its own market, yet people in Brazil, the US or Japan often get products that follow them. A firm that sells everywhere may find it cheaper to follow the strictest rules everywhere than to make a version for each market, and then a rule made in Brussels reaches people who never voted for it. For AI, this matters twice: it decides whether the AI Act shapes AI systems far outside the EU, and it shows how a lawmaker in one place can steer what firms do across the world. Once you can compute when one version is cheaper, you can see when a strict rule spreads and when it stops at the border.

    **An everyday example.** Think of a bakery that sells bread in two towns, one of which bans a certain additive. Baking two kinds of bread, one with the additive and one without, takes two recipes, two sets of labels and care that the loaves never get mixed up. Often it is simpler to bake one bread without the additive for both towns. The customers in the other town then get bread that follows the stricter town's rule, though their own town never asked for it.
    """)
    return


@app.cell(hide_code=True)
def predict_microsoft():
    guess_microsoft = L.guess(
        "microsoft",
        question="The GDPR took effect in the EU on 25 May 2018. It gives people rights such as the right to see, correct and delete the data that a firm holds about them. Days before, Microsoft announced what it would do with those rights. What? Answer before you read on.",
        options={
            "eu": "Give them only to users in the EU",
            "right": "Give them to its consumer customers worldwide",
            "leave": "Stop selling some products in the EU",
            "court": "Take the GDPR to court, so that users outside the EU would keep the old rules for as long as possible",
        },
        reveal="**Worldwide.** On 21 May 2018, Julie Brill, Microsoft's chief privacy officer, wrote: \"we will extend the rights that are at the heart of GDPR to all of our consumer customers worldwide.\" These rights \"include the right to know what data we collect about you, to correct that data, to delete it and even to take it somewhere else.\" The GDPR protects people in the EU; outside the EU, Microsoft chose to give the same rights. In Exercise 1, you compute what a choice like that costs.",
    )
    guess_microsoft
    return (guess_microsoft,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **One market, rules for the world.** In an article of 2012, the lawyer Anu Bradford pointed to "Europe’s unilateral power to regulate global markets." The EU makes rules only for its own market, of 452 million people on 1 January 2026 by the estimate of Eurostat, and yet those rules often end up governing products everywhere: "This phenomenon—the 'Brussels Effect'—is the focus of this Article." The **Brussels effect** is the way EU rules spread worldwide, because companies find it easier to follow the strictest market's rules everywhere and other countries copy them; a term from Anu Bradford. A much-cited case is the GDPR, the EU's law on data about people and their privacy. In the course's made-up translation app, 40 of 120 million users live in the EU, and following the EU rules costs 0.2 euros a year for each user. In Exercise 1, `extra(users, per_user)` gives what following the EU rules costs the app outside the EU.
        """),
        mo.md(r"""
        **One version or two.** Why would a firm follow EU rules where nobody asks for them? Bradford: "This is the case in particular when the firms’ conduct or production is nondivisible, meaning that it is not legally or technically feasible, or economically viable, for the firm to maintain different standards in different markets." A firm that sells one version everywhere pays to follow the EU rules in its other markets as well; a firm with two versions pays to build and keep up a second version, in the app 20 million euros a year. When one version costs no more, the firm keeps it, and in Bradford's words this "converts the EU rule into a global rule": the de facto Brussels effect. Firms that changed their products may then press their own governments to adopt the same rules, so that firms at home face them as well: the de jure Brussels effect. By the OECD, Brazil's law on personal data "is largely compatible with the European standards set forth in the GDPR framework", and UNCTAD counts 137 of 194 countries with laws to protect data and privacy, not all of them like the GDPR. In Exercise 2, `one_version(extra, second)` gives the firms for which one version costs no more than a second version.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Five conditions.** A large market is not enough. Bradford: "the following conditions are necessary for a jurisdiction to dictate rules for global commerce: the jurisdiction must have a large domestic market, significant regulatory capacity, and the propensity to enforce strict rules over inelastic targets (e.g., consumer markets) as opposed to elastic targets (e.g., capital)." An inelastic target is something that cannot move away from the rules, like the buyers in a market; money can move to another country, so a rule on money spreads less easily. With non-divisibility, the reason to keep one version, that makes five conditions, which Bradford's book of 2020 sets out one by one. In the course, `True` means that a condition holds, `False` that it does not, and `None` that nobody knows yet. In Exercise 3, `missing(conditions)` gives the conditions that are not known to hold.
        """),
        mo.md(r"""
        **And the AI Act?** The AI Act reaches beyond the EU's own firms: by Article 2(1)(a), it applies to providers that place AI systems or general-purpose AI models on the EU market, "irrespective of whether those providers are established or located within the Union or in a third country". Whether it also changes AI elsewhere is open. In 2022, Charlotte Siegmann and Markus Anderljung wrote: "we tentatively conclude that both de facto and de jure Brussels effects are likely for parts of the EU regulatory regime." A firm has a third way out, though: leaving the EU out. In July 2024, Meta said: "We will release a multimodal Llama model over the coming months, but not in the EU due to the unpredictable nature of the European regulatory environment". Leaving out a market of 452 million people costs a firm something too, and which choice wins differs from product to product.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Brussels effect** | BRUS-ulz ih-FEKT | the way EU rules spread worldwide, because companies find it easier to follow the strictest market's rules everywhere and other countries copy them; a term from Anu Bradford | `one_version(extra, second)` |
        """),
        L.watch_out("The Brussels effect is not a rule of the EU. The GDPR and the AI Act govern what is sold or used in the EU; firms choose to follow them elsewhere, and other countries choose to copy them. A law that resembles the GDPR can still differ in its details, so read the text of each law."),
        L.watch_out("This lesson is not legal advice. It follows the texts as they stood on 1 December 2026, with the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI. The translation app, its users and costs, the firms A to E and the made-up rules are made up by the course; real firms weigh much more than two costs, such as how sure they are about the rules and how much their products differ between markets."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To see whether a strict rule of one market is likely to spread through a firm's products:

    1. Find what following the strict rule would cost in the firm's other markets.
    2. Compare that with what a second version would cost to build and keep up. When following the rule everywhere costs no more, the firm is likely to keep one version, and the rule spreads.
    3. Check Bradford's other conditions: a large market, the capacity to make and enforce rules, strict rules, and targets that cannot move away. A condition that nobody knows about yet does not count as holding.
    4. Keep the third way out in mind: a firm can leave the strict market instead, as Meta did with a model in 2024.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.USERS` holds the millions of users of the made-up translation app in each market: the EU, the US, Brazil, India and Japan. `C.PER_USER` is what following the EU rules costs for each user, in euros a year, and `C.SECOND` what a second version costs to build and keep up, in millions of euros a year. Run the cell.
    """)
    return


@app.cell
def example_users():
    print(C.USERS)
    print(C.PER_USER, C.SECOND)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Outside the EU, the app has 40 + 10 + 25 + 5 = 80 million users. At 0.2 euros each, following the EU rules there costs 16 million euros a year, less than the 20 million of a second version. So one version that follows the EU rules everywhere is cheaper, and 80 million people outside the EU get the EU rules. At 0.3 euros per user, the same rules would cost 24 million outside the EU, and two versions would be cheaper. The two cost the same at 20 divided by 80, 0.25 euros per user. In Exercise 1, you compute the cost outside the EU, in Exercise 2, you find the firms that keep one version, and in Exercise 3, you check Bradford's conditions.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_extra():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The cost outside the EU

        `extra(users, per_user)` gives what following the EU rules costs a firm outside the EU, in millions of euros a year. `users` is a dictionary with the millions of users in each market, like `C.USERS`, and `per_user` is what following the EU rules costs for each user, in euros a year, like `C.PER_USER`. The loop goes through the markets with `for market in users:`, and `users[market]` is the number of users in one market. `if market != "EU":` skips the EU, where the firm must follow the rules anyway; `!=` means "is not equal to". `total = total + ...` adds the cost in one market to `total`, which starts at 0. Millions of users times euros per user gives millions of euros. Replace the `...` with the cost in one market.

        The check calls `extra({"EU": 4, "US": 3}, 1)`, which should give `3`. Then `extra({"EU": 2, "US": 1, "JP": 5}, 1)`, which should give `6`, and `extra({"EU": 7}, 1)`, which should give `0`. Then more cases, with the translation app and costs per user that are not 1 among them.
        """),
        L.task("Add what following the EU rules costs in each market outside the EU."),
    ])
    return


@app.cell(hide_code=True)
def exercise_extra():
    box_extra = L.code_box("extra", lines=7)
    box_extra
    return (box_extra,)


@app.cell(hide_code=True)
def check_extra(box_extra):
    result_extra = L.check("extra", box_extra.value)
    result_extra
    return (result_extra,)


@app.cell(hide_code=True)
def hints_extra():
    L.hints(
        "extra",
        [
            "`users[market]` is the number of users in one market, in millions, and `per_user` what following the EU rules costs for each user. `total` adds up the cost of every market outside the EU. How do you get what all users of one market cost?",
            "Check by hand with `extra({\"EU\": 10, \"US\": 10}, 0.5)`: the EU is skipped, and 10 million users in the US at 0.5 euros each cost 5 million euros a year. So the check expects `5.0`.",
            "`            total = total + ___ * ___[___]`",
        ],
        why="`per_user * users[market]` gives what the users of one market cost together. In the cases that the check shows first, a user costs 1 euro, so `users[market]` alone only shows up as wrong in the other cases, such as the translation app, where a user costs 0.2 euros.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_one_version():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One version or two

        `one_version(extra, second)` gives the firms for which one version that follows the EU rules everywhere costs no more than two versions. `extra` is a dictionary with what following the EU rules would cost each firm outside the EU, in millions of euros a year, like `C.FIRMS`, and `second` is what a second version costs, like `C.SECOND`. The loop goes through the firms with `for firm in extra:`, `extra[firm]` is the extra cost of one firm, and `firms.append(firm)` adds the firm to the list `firms`. A firm keeps one version when its extra cost is at most the cost of a second version; at the same cost, one version is less work, so the firm keeps it. `<=` means "at most". Replace the `...` with that condition.

        The check calls `one_version({"A": 5, "B": 30}, 20)`, which should give `["A"]`. Then `one_version({"A": 25, "B": 10, "C": 3}, 20)`, which should give `["B", "C"]`, and `one_version({"A": 40}, 20)`, which should give `[]`. Then more cases, with the firms A to E of the course and an extra cost that equals `second` among them.
        """),
        L.task("Keep a firm when one version costs it no more than a second version."),
    ])
    return


@app.cell(hide_code=True)
def exercise_one_version():
    box_one_version = L.code_box("one_version", lines=7)
    box_one_version
    return (box_one_version,)


@app.cell(hide_code=True)
def check_one_version(box_one_version):
    result_one_version = L.check("one_version", box_one_version.value)
    result_one_version
    return (result_one_version,)


@app.cell(hide_code=True)
def hints_one_version():
    L.hints(
        "one_version",
        [
            "`extra[firm]` is what following the EU rules outside the EU would cost one firm, and `second` what a second version costs. Which of the two may be at most the other, for one version to cost no more?",
            "Check by hand with `one_version({\"X\": 20}, 20)`: one version costs firm X 20 million euros a year outside the EU, and a second version costs 20 million as well. At the same cost, the firm keeps one version. So the check expects `[\"X\"]`.",
            "`        if ___[___] <= ___:`",
        ],
        why="`extra[firm] <= second` keeps a firm when one version costs no more than a second version. In the cases that the check shows first, no extra cost equals `second`, so `<` only shows up as wrong in the other cases, such as firm D of the course, whose extra cost is exactly 20 million euros.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Bradford's conditions

        `missing(conditions)` gives the conditions of Bradford that are not known to hold. `conditions` is a dictionary with the name of each condition and its value: `True` when it holds, `False` when it does not, and `None` when nobody knows yet. The names are `"market"` for a large market, `"capacity"` for the capacity to make and enforce rules, `"strict"` for strict rules, `"inelastic"` for targets that cannot move away, and `"indivisible"` for conduct that firms keep the same in every market. The loop goes through the names with `for name in conditions:`, `conditions[name]` is the value of one condition, and `names.append(name)` adds the name to the list `names`. A condition is missing unless its value is `True`: a `None` counts as missing too, since a condition that might not hold cannot carry a rule across the world. Replace the `...` with a condition: the value of `name` is not `True`.

        The check calls `missing({"market": True, "strict": False})`, which should give `["strict"]`. Then `missing({"market": True, "capacity": True})`, which should give `[]`, and `missing({"strict": False, "inelastic": False, "market": True})`, which should give `["strict", "inelastic"]`. Then more cases, with the three rules of the picture and values of `None` among them.
        """),
        L.task("Keep every condition whose value is not True."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=7)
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
            "`conditions[name]` is `True`, `False` or `None` for one condition, and `!=` means \"is not equal to\". Which value means that a condition holds, and how do you keep every other value?",
            "Check by hand with `missing({\"market\": None, \"strict\": False})`: nobody knows yet whether the market condition holds, and the strict condition does not hold, so neither is known to hold. So the check expects `[\"market\", \"strict\"]`.",
            "`        if ___[___] != ___:`",
        ],
        why="`conditions[name] != True` keeps every condition that is not known to hold, `False` and `None` alike. In the cases that the check shows first, every value is `True` or `False`, so `conditions[name] == False` only shows up as wrong in the other cases, such as the made-up rule for AI models, for which nobody knows yet whether firms keep one version.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leave():
    mo.md(r"""
    ### Exercise 4. Leaving the EU out

    Use the pictures of your `extra`, `one_version` and `missing`.
    """)
    return


@app.cell(hide_code=True)
def choice_leave_cell():
    choice_leave = L.choice(
        "leave",
        question="In July 2024, Meta said that it would release a multimodal Llama model, but not in the EU. What does that choice mean for the Brussels effect?",
        options={
            "spread": "The EU rules spread anyway, through the model's users elsewhere",
            "right": "The EU rules do not spread through that model",
            "law": "Meta breaks EU law by keeping the model out of the EU",
            "copy": "Other countries must now copy the EU rules, since a model that is kept out of the EU has to change everywhere else",
        },
        correct="right",
        why={
            "right": "Right: instead of one version that follows the EU rules everywhere, Meta took a third way out and left the EU out, so users elsewhere get the model as Meta makes it for them. Which of Bradford's conditions does a choice like that call into question?",
            "spread": "Users outside the EU get the model as Meta makes it for them, not a version made for the EU rules. What spreads, then?",
            "law": "No EU law asks a firm to offer its products in the EU: a firm may stay out. What does staying out mean for the rules?",
            "copy": "Nothing makes other countries copy the EU rules: the de jure Brussels effect is a choice of each country. What does Meta's choice do to the rules?",
        },
    )
    choice_leave
    return (choice_leave,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Too early or too late: the Collingridge dilemma and sandboxes](/course/open/law-pacing-problem?lang=en), you saw why the timing of a law on a new technology is hard; here you saw how far a law made in one place can reach. By your `extra`, following the EU rules outside the EU costs the translation app 16 million euros a year, less than the 20 million of a second version. By your `one_version`, firms A, B and D keep one version, so 160 of the 320 million users outside the EU get the EU rules. By your `missing`, nothing is missing for the EU's privacy rules, and for a made-up rule for AI models, nobody knows yet whether firms keep one version. In *Code is law: four ways to steer behavior*, you see ways other than law to steer what people do.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_leave, result_extra, result_missing, result_one_version):
    L.wrap_up(result_extra, result_one_version, result_missing, choice_leave)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
