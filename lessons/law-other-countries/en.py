# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-other-countries. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-other-countries", "en")
    C = L.checks   # regulators, needs_representative and share_done, the course's sectors, made-up systems, companies and report, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [AI law in the United States](/course/open/law-united-states?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_startup():
    quick_startup = L.choice(
        "quick-startup",
        question="By the course's simplified rule for California's SB 53, is a developer whose largest training run used `2 * 10**26` operations, with revenues of 300 million dollars a year, a large frontier developer?",
        options={
            "yes": "Yes, since it trained a frontier model",
            "right": "No: it is a frontier developer, but its revenues are too low",
            "none": "No, since it trained no frontier model",
            "revenue": "Yes: under SB 53, every developer with revenues above 100 million dollars a year counts as large, whatever its models",
        },
        correct="right",
        why={
            "right": "Right: more than `10**26` operations makes it a frontier developer, and only revenues above 500 million dollars a year make it large. Do other countries use such thresholds as well?",
            "yes": "It trained a frontier model, but a large frontier developer needs revenues above 500 million dollars a year as well. Are its revenues that high? See [AI law in the United States](/course/open/law-united-states?lang=en).",
            "none": "`2 * 10**26` is more than `10**26`, so it did train a frontier model. What else does a large frontier developer need? See [AI law in the United States](/course/open/law-united-states?lang=en).",
            "revenue": "SB 53 asks for a frontier model and for revenues above 500 million dollars a year, both. Does this developer have both? See [AI law in the United States](/course/open/law-united-states?lang=en).",
        },
    )
    quick_startup
    return (quick_startup,)


@app.cell(hide_code=True)
def quick_check_override():
    quick_override = L.choice(
        "quick-override",
        question="On 2 December 2026, what overrides a state AI law in the US, such as California's SB 53?",
        options={
            "order": "Executive Order 14365",
            "right": "Nothing yet: no federal law overrides state AI laws",
            "plan": "America's AI Action Plan",
            "take": "The TAKE IT DOWN Act, which sets one federal rule for every use of AI in every state",
        },
        correct="right",
        why={
            "right": "Right: the Senate stripped a freeze on state AI laws from a bill, and Congress has not adopted the framework of the White House. How do other countries make their AI rules?",
            "order": "Executive Order 14365 asks for a federal law that overrides state laws, but the order itself overrides none. What overrides a state law, then? See [AI law in the United States](/course/open/law-united-states?lang=en).",
            "plan": "A plan tells agencies what to do, but it is not a law, and it overrides no state law. What overrides a state law, then? See [AI law in the United States](/course/open/law-united-states?lang=en).",
            "take": "The TAKE IT DOWN Act is about intimate images shared without consent, not about every use of AI. What overrides a state law, then? See [AI law in the United States](/course/open/law-united-states?lang=en).",
        },
    )
    quick_override
    return (quick_override,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    AI crosses borders: a model made in one country is used in many others, and a company that offers it abroad must follow the rules there. In [AI law in the United States](/course/open/law-united-states?lang=en), you saw how the US makes its AI rules. This lesson looks at five more countries, each with a mix of its own: the UK leaves AI to the regulators it already has, Canada's AI bill died in parliament, Japan passed a law that promotes AI, South Korea a broad law with duties and fines, and Singapore offers a toolkit to test AI systems. In this lesson, you write a function that finds the UK regulators of an AI system, a function that decides whether a foreign company must appoint a representative in Korea, and a function that works out a score in a report of AI Verify.

    **An everyday example.** Think of five schools, each with its own way to handle phones. At the first school, no phone rule exists at all, and each teacher decides for their own class. The second drafted a rule, but the vote was put off, and the draft was dropped. The third sends a letter that encourages good use, without any punishment. The fourth sets a strict rule with detention, but gives everyone a term to get used to it. The fifth hands out a checklist that pupils can fill in, to show that they use their phones well.
    """)
    return


@app.cell(hide_code=True)
def predict_fine():
    guess_fine = L.guess(
        "fine",
        question="Japan's AI Promotion Act took full effect on 1 September 2025. What is the highest fine it sets for a company that breaks it? Answer before you read on.",
        options={
            "right": "It sets no fines at all",
            "yen": "30 million yen",
            "share": "7 percent of a company's revenue worldwide",
            "license": "It takes away a company's license to offer AI in Japan, after one written warning",
        },
        reveal="**It sets no fines at all**: the act asks businesses only to endeavor to cooperate with the government's measures, and it contains no penalties. The government can gather information, look into cases in which AI harms people's rights, and give guidance or advice. Japan chose a law that promotes AI first; South Korea, by contrast, set fines up to 30 million won. In Exercise 2, you work out which companies fall under one duty of the Korean act.",
    )
    guess_fine
    return (guess_fine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The United Kingdom.** The UK has no dedicated AI law. In a white paper of 29 March 2023, the government set five principles: safety, security and robustness; appropriate transparency and explainability; fairness; accountability and governance; and contestability and redress, a way to challenge a decision and to have it put right. No law stands behind the principles: the regulators that already exist apply them, each in its own sector, such as the ICO for personal data, the FCA for financial services, the MHRA for medicines and medical devices, Ofcom for online safety and broadcasting, and the CMA for competition and consumers. On 14 February 2025, the AI Safety Institute became the AI Security Institute, which looks at serious risks for security, such as cyberattacks and fraud, and not at bias or freedom of speech. The King's Speech of 13 May 2026, in which the government sets out the laws it plans, had no AI bill. The picture shows the five countries.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Canada.** On 16 June 2022, the Canadian government introduced Bill C-27, with the Artificial Intelligence and Data Act (AIDA) as its third part: duties for companies that build or use AI systems with a high impact. A committee of the House of Commons studied the bill from September 2023 until the spring of 2024. On 6 January 2025, Parliament was prorogued: the session ended, and every bill that had not yet passed died, AIDA among them. In June 2026, Canada presented a national AI strategy, AI for All, under Evan Solomon, the Minister of Artificial Intelligence and Digital Innovation: plans and money, such as 50 million Canadian dollars for the Canadian AI Safety Institute, and new laws only on selected issues, not one broad AI law. Some provinces have rules of their own, such as Quebec's privacy law, Law 25, and two laws of Ontario on AI in the public sector and in hiring.
        """),
        mo.md(r"""
        **Japan.** Japan's parliament, the Diet, passed the AI Promotion Act on 28 May 2025; it took full effect on 1 September 2025. Its goal is to promote the research, development and use of AI. It set up an AI Strategic Headquarters, led by the Prime Minister, with all ministers, and the government approved an AI Basic Plan on 23 December 2025. Businesses must only endeavor to cooperate with the government's measures, and the act sets no penalties. The government can gather information, look into cases in which AI harms people's rights, and give guidance or advice.
        """),
        mo.md(r"""
        **South Korea.** South Korea's National Assembly passed the AI Basic Act on 26 December 2024; with its Enforcement Decree, it took effect on 22 January 2026. It sets duties for high-impact AI: AI that can significantly affect human life, safety or fundamental rights, in sectors such as health care, energy, transport, hiring and biometric analysis. A company that offers it must manage its risks, explain its results, protect users, let people oversee it and keep records. A company must tell users in advance that a product uses generative or high-impact AI, and label output that is hard to tell apart from real sound, images or video. A model trained with `10**26` floating-point operations or more needs a plan to manage its risks. A foreign company without an address or office in Korea must appoint a domestic representative when it had revenues above 1 trillion won in the year before, revenues from AI services above 10 billion won, or more than 1 million daily users in Korea, on average over the last three months of the year. Fines go up to 30 million won, about 21,000 dollars, for instance for not telling users about AI or not appointing a representative, but in 2026, the government holds off on fines for a year or more, except in cases of serious harm to society. The Ministry of Science and ICT enforces the act.
        """),
        mo.md(r"""
        **Singapore.** Singapore has no broad AI law either. On 25 May 2022, two of its government bodies, the IMDA and the PDPC, launched AI Verify: a framework and a toolkit that a company can use of its own accord to test an AI system against 11 principles, such as transparency, explainability, safety, fairness and accountability. For some principles, the toolkit runs technical tests on the model, and for each principle, the company goes through process checks, backed by documents. AI Verify became open source on 7 June 2023, and got an update for generative AI on 29 May 2025. Side by side with the EU, the US and China: South Korea, like the EU, has one broad law with duties and fines; Japan has a broad law without fines; the UK and Canada, like the US at the federal level, have no broad AI law and lean on the laws and regulators they already had.
        """),
        mo.md(r"""
        **The data.** `C.REGULATORS` is a dict with eleven sectors that the course chose, each with the UK regulator that oversees it, such as `"banking"` with `"FCA"`. `C.SYSTEMS` holds eight AI systems that the course made up, each with a list of the sectors where it is used. `C.COMPANIES` holds eight companies that the course made up, each a dict with `"office"`, `True` when the company has an office in Korea, its `"revenue"` in the year before and its `"ai_revenue"` from AI services, both in billions of won, and its average number of daily `"users"` in Korea; 1 trillion won is 1,000 billion won. `C.REPORT` is a report of AI Verify that the course made up: for each of the 11 principles, a list of the answers to its process checks, each `"yes"`, `"no"` or `"n/a"`, for not applicable.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI Verify** | AY-eye VER-ih-fy | Singapore's framework and toolkit to test an AI system against 11 principles, with technical tests and process checks; a company uses it of its own accord | `share_done(answers)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as the course read them on 2 December 2026, and the AI rules of these countries change fast: the UK and Canada may still pass AI laws, and the details of the Korean act are still being worked out."),
        L.watch_out("The systems, companies and report in this lesson are made up, and the functions simplify: in the UK, more regulators can be involved than the course's table shows, the Korean thresholds have details that a table leaves out, and a real report of AI Verify holds more than answers to process checks."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find which AI rules apply in another country:

    1. Is there a broad AI law, and is it in force on the day you look?
    2. If not, which regulators already oversee the sectors where the system is used?
    3. Which duties does a law set, and for which systems: high-impact, generative, or the largest models?
    4. Does it cover a foreign company, and must that company appoint someone in the country?
    5. Can a fine follow, and is there a grace period?
    6. Which voluntary tools, such as AI Verify, help to show that a system meets the principles?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell looks up two sectors in `C.REGULATORS`, and asks with `in` and `not in` whether two regulators are in a list. It shows whether the local bank in `C.COMPANIES` has an office in Korea, with and without `not`, and works out two lines with `and` and `or`, without and with parentheses. Then it takes the answers of robustness from `C.REPORT`, and counts the answers `"yes"` with `count` and all answers with `len`. Run the cell.
    """)
    return


@app.cell
def example_rules():
    print(C.REGULATORS["insurance"], C.REGULATORS["banking"])
    print("FCA" in ["FCA", "ICO"], "CMA" not in ["FCA", "ICO"])
    office = C.COMPANIES["local bank"]["office"]
    print(office, not office)
    print(False and False or True, False and (False or True))
    answers = C.REPORT["Robustness"]
    print(answers, answers.count("yes"), len(answers))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Insurance and banking both give `FCA`: one regulator can oversee more than one sector. `"FCA" in ["FCA", "ICO"]` gives `True`, and `"CMA" not in ["FCA", "ICO"]` gives `True` as well: `not in` asks whether a value is missing from a list. The local bank has an office in Korea, so `office` is `True` and `not office` is `False`. `False and False or True` gives `True`: without parentheses, Python works out `and` before `or`, so it reads `(False and False) or True`. With the parentheses, `False and (False or True)` gives `False`. The answers of robustness are `['no', 'yes', 'n/a']`: one `"yes"`, among three answers. In Exercise 1, `regulators` gives the UK regulators of a system, each once; in Exercise 2, `needs_representative` decides whether a company must appoint a representative in Korea; in Exercise 3, `share_done` works out the share of the applicable process checks that a system passed.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_regulators():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which regulators?

        `regulators(sectors, table)` gives a list of the UK regulators that oversee an AI system, each once, in the order in which they come up. `sectors` is a list of the sectors where the system is used, such as `C.SYSTEMS["loan chatbot"]`, and `table` a dict like `C.REGULATORS`, with the regulator of each sector. Two sectors can share a regulator: the FCA oversees both banking and insurance. The start code goes through each `sector` of `sectors` with a for-loop, looks up its `regulator` in `table`, and adds `regulator` to the list `found` with `append` when the condition holds; after the for-loop, it gives back `found`. Replace the `...` with a condition that is `True` when `regulator` is not yet in `found`.

        The check calls `regulators(C.SYSTEMS["loan chatbot"], C.REGULATORS)`, which should give `["FCA", "ICO", "CMA"]`. Then `regulators(C.SYSTEMS["grid forecaster"], C.REGULATORS)`, which should give `["Ofgem"]`. Then more cases, with the claims checker and the pharmacy helper among them.
        """),
        L.task("Make `regulators` add each regulator to `found` only once."),
    ])
    return


@app.cell(hide_code=True)
def exercise_regulators():
    box_regulators = L.code_box("regulators", lines=8)
    box_regulators
    return (box_regulators,)


@app.cell(hide_code=True)
def check_regulators(box_regulators):
    result_regulators = L.check("regulators", box_regulators.value)
    result_regulators
    return (result_regulators,)


@app.cell(hide_code=True)
def hints_regulators():
    L.hints(
        "regulators",
        [
            "`regulator` is the regulator of the sector that the for-loop is at, and `found` the list of the regulators so far. `in` asks whether a value is in a list, such as `\"FCA\" in found`. You want to add `regulator` only when it is missing from `found`. How do you turn the question around?",
            "Check by hand with `regulators(C.SYSTEMS[\"claims checker\"], C.REGULATORS)`: the sectors are `\"insurance\"`, `\"personal data\"` and `\"banking\"`, with the regulators `\"FCA\"`, `\"ICO\"` and `\"FCA\"` again, and the second `\"FCA\"` is already in `found`. So the check expects `[\"FCA\", \"ICO\"]`.",
            "`        if regulator ___ found:`",
        ],
        why="`regulator not in found` is `True` only the first time that a regulator comes up. In the cases that the check shows first, no two sectors share a regulator, so a condition that adds every regulator only shows up as wrong in the other cases, such as the claims checker, with the FCA for both insurance and banking.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_needs_representative():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A representative in Korea?

        `needs_representative(company)` gives `True` when a foreign company must appoint a domestic representative under South Korea's AI Basic Act, by a rule that the course simplifies: it has no office in Korea, and it meets one or more of three thresholds. `company` is a dict like the ones in `C.COMPANIES`, with the keys `"office"`, `"revenue"`, `"ai_revenue"` and `"users"`. The start code works out the three thresholds: `big`, whether `company["revenue"]` is above 1,000 billion won; `ai`, whether `company["ai_revenue"]` is above 10 billion won; and `many`, whether `company["users"]` is above 1 million. Without parentheses, Python works out `and` before `or`, as in the worked example. Replace the `...` with a condition that is `True` when `company` has no office in Korea, and `big`, `ai` or `many` holds.

        The check calls `needs_representative(C.COMPANIES["photo app"])`, which should give `True`. Then `needs_representative(C.COMPANIES["small startup"])`, which should give `False`. Then more cases, with the local bank and the car maker among them.
        """),
        L.task("Make `needs_representative` give `True` for a company without an office in Korea that meets one or more of the three thresholds."),
    ])
    return


@app.cell(hide_code=True)
def exercise_needs_representative():
    box_needs_representative = L.code_box("needs_representative", lines=6)
    box_needs_representative
    return (box_needs_representative,)


@app.cell(hide_code=True)
def check_needs_representative(box_needs_representative):
    result_needs_representative = L.check("needs_representative", box_needs_representative.value)
    result_needs_representative
    return (result_needs_representative,)


@app.cell(hide_code=True)
def hints_needs_representative():
    L.hints(
        "needs_representative",
        [
            "`company[\"office\"]` is `True` when the company has an office in Korea, and `not` turns `True` into `False`. `big`, `ai` and `many` are the three thresholds, and one of them is enough, so `or` joins them. No office and a threshold must both hold, so `and` joins those two parts. Where do the parentheses go, so that Python joins the three thresholds first?",
            "Check by hand with `needs_representative(C.COMPANIES[\"local bank\"])`: it meets all three thresholds, but it has an office in Korea, so it needs no representative. So the check expects `False`.",
            "`    return not company[___] and (___ or ___ or ___)`",
        ],
        why="`not company[\"office\"] and (big or ai or many)` asks for no office in Korea and one or more thresholds. In the cases that the check shows first, no company has an office in Korea, so a condition without the office only shows up as wrong in the other cases, such as the local bank, which meets all three thresholds but has an office in Korea.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_done():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A score of AI Verify

        `share_done(answers)` gives the share of the applicable process checks of one principle that a system passed: the number of answers `"yes"`, divided by the number of answers that are not `"n/a"`. `answers` is a list like the ones in `C.REPORT`, such as `C.REPORT["Robustness"]`. The start code counts the answers `"yes"` in `done` with `count`, then goes through each `answer` of `answers` with a for-loop, and adds 1 to `applicable` when the condition holds; at the end, it gives back `done / applicable`. Replace the `...` with a condition that is `True` when `answer` is not `"n/a"`.

        The check calls `share_done(["yes", "yes", "no", "yes"])`, which should give `0.75`. Then `share_done(["yes", "no"])`, which should give `0.5`. Then more cases, with answers `"n/a"` and `C.REPORT["Explainability"]` among them.
        """),
        L.task("Make `share_done` count in `applicable` only the answers that are not `\"n/a\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_done():
    box_share_done = L.code_box("share_done", lines=8)
    box_share_done
    return (box_share_done,)


@app.cell(hide_code=True)
def check_share_done(box_share_done):
    result_share_done = L.check("share_done", box_share_done.value)
    result_share_done
    return (result_share_done,)


@app.cell(hide_code=True)
def hints_share_done():
    L.hints(
        "share_done",
        [
            "`answer` is one answer of the list, `\"yes\"`, `\"no\"` or `\"n/a\"`, and `applicable` counts the answers that apply: `\"yes\"` and `\"no\"`. `==` asks whether two values are equal, and `!=` whether they differ. Which one is `True` for every answer that is not `\"n/a\"`?",
            "Check by hand with `share_done(C.REPORT[\"Explainability\"])`: the answers are `\"yes\"`, `\"n/a\"`, `\"no\"` and `\"no\"`, so one answer `\"yes\"` among three answers that apply. So the check expects `0.333`.",
            "`        if answer ___ \"n/a\":`",
        ],
        why="`answer != \"n/a\"` counts every answer that applies, `\"yes\"` or `\"no\"`. In the cases that the check shows first, no answer is `\"n/a\"`, so a condition that counts every answer only shows up as wrong in the other cases, such as `C.REPORT[\"Explainability\"]`: with four answers, the share would be one in four instead of one in three.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. Why did Canada's AI bill die?

    Canada's Artificial Intelligence and Data Act, AIDA, was the third part of Bill C-27, introduced on 16 June 2022. A committee of the House of Commons studied the bill until the spring of 2024. It never became law, without a vote against it and without a ruling of a court.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Why did AIDA never become law?",
        options={
            "court": "The Supreme Court struck it down",
            "right": "Parliament was prorogued on 6 January 2025, and every bill not yet passed died with the session",
            "vote": "The House of Commons voted it down",
            "eu": "Canada chose to follow the EU's AI Act instead, since that act already covers Canadian companies that sell AI in Europe",
        },
        correct="right",
        why={
            "right": "Right: a prorogation ends a session of Parliament, and every bill that has not yet passed dies with it, AIDA among them. What could Canada do instead of one broad AI law?",
            "court": "No court struck it down: it died before Parliament could vote on it. What ended the session?",
            "vote": "The House of Commons never held a final vote on it: the committee had paused its study. What ended the session?",
            "eu": "The EU's AI Act covers companies that offer AI in the EU, but Canada did not adopt it as its own law. What happened to the bill?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI law in the United States](/course/open/law-united-states?lang=en), you saw how the US makes its AI rules: laws it already had, executive orders and laws of the states. Here, five more countries chose a mix of their own. Your `regulators` found that the ICO oversees six of the eight systems in the UK, since six use personal data, and that no system answers to more than three regulators. By your `needs_representative`, four of the eight companies must appoint a representative in Korea. Your `share_done` found three principles with every applicable check done, and explainability lowest, at one in three. In *Project: classify your application under the AI Act*, you take the application of your project through the AI Act.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_needs_representative, result_regulators, result_share_done):
    L.wrap_up(result_regulators, result_needs_representative, result_share_done, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
