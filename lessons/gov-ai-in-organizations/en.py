# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-in-organizations. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-in-organizations", "en")
    C = L.checks   # shadow, users and conflicts, the tools, teams and roles, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en) and [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en). This lesson builds on [From idea to retirement: the life cycle of an AI system](/course/open/sys-lifecycle?lang=en) and [Principles and guidelines](/course/open/rai-principles?lang=en) as well.
    """)
    return


@app.cell(hide_code=True)
def quick_check_above():
    quick_above = L.choice(
        "quick-above",
        question="What did `above(C.REGISTER, C.APPETITE)` give for the register of PickCV?",
        options={
            "before": "Eight risks: every risk with a score above 6 before the measures",
            "right": "bias and overtrust: the only risks with a score above 6 after the measures",
            "all": "All ten risks of the register",
            "count": "The number 2: how many risks keep a score after the measures that is higher than the appetite of the company",
        },
        correct="right",
        why={
            "right": "Right: after the measures, bias scores 2 × 4 = 8 and overtrust 3 × 3 = 9, both above the appetite of 6. In an organization with many AI systems, who keeps such a register for each of them?",
            "before": "The scores before the measures are higher, but `above` multiplied `likelihood_after` by `impact_after`. Which scores stay above 6 after the measures? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "all": "Most risks drop to 6 or lower after the measures. Which two stay above the appetite? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
            "count": "`above` kept rows of the register and gave their risks, without counting them. Which risks did it keep? See [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en).",
        },
    )
    quick_above
    return (quick_above,)


@app.cell(hide_code=True)
def quick_check_unique():
    quick_unique = L.choice(
        "quick-unique",
        question="`words` is `[\"sun\", \"rain\", \"sun\", \"fog\", \"rain\"]`. What does `sorted(set(words))` give?",
        options={
            "set": "`{\"sun\", \"rain\", \"fog\"}`, a set",
            "right": "`[\"fog\", \"rain\", \"sun\"]`: each word once, from A to Z",
            "count": "`3`",
            "all": "`[\"fog\", \"rain\", \"rain\", \"sun\", \"sun\"]`: all five words from A to Z, since `sorted` keeps every word it gets",
        },
        correct="right",
        why={
            "right": "Right: `set` keeps each word once, and `sorted` puts them in a list from A to Z. How would a set help to list the tools of an organization, however many teams use each one?",
            "set": "`set(words)` is a set, but `sorted` makes a list of it. In what order? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
            "count": "That is `len(set(words))`, the number of different words. What does `sorted` give back? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
            "all": "`sorted` gets the set, not the list, and a set holds each word once. How many words does the set hold? See [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en).",
        },
    )
    quick_unique
    return (quick_unique,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), one register held the risks of one AI system, and in [From idea to retirement: the life cycle of an AI system](/course/open/sys-lifecycle?lang=en), one system went from an idea to its retirement. A real organization has many AI systems at once, bought or built, and used by many teams. The [Principles and guidelines](/course/open/rai-principles?lang=en) it signs up to say what it wants, but not who does what. Governing AI in an organization comes down to three questions: who is responsible, what is in use, and who checks? In this lesson, you find the AI tools in use that are missing from the list, see which teams use a tool, and spot a team that would check its own work. The sets of [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en) do the work.

    **An everyday example.** In a restaurant, the cooks make the food and keep their own station clean. A food safety lead sets the rules of the kitchen and checks the fridges every day. Once a year, an auditor sent by the owners, not by the chef, looks at everything, the checks of the lead included. The three lines model sorts the roles of an organization in the same way: the people who do the work, the people who watch the risks, and someone independent.
    """)
    return


@app.cell(hide_code=True)
def predict_byoai():
    guess_byoai = L.guess(
        "byoai",
        question="In May 2024, Microsoft and LinkedIn published a survey of 31,000 people in 31 countries: 75% of the knowledge workers used AI at work. How many of those AI users do you think brought their own AI tools? Answer before you read on.",
        options={
            "right": "About 78%: more than three in four",
            "half": "About half",
            "tenth": "About 10%",
            "none": "Almost none: people use the AI tools their company gives them, and companies block the others",
        },
        reveal="**About 78%.** In the 2024 Work Trend Index of Microsoft and LinkedIn, \"based on a survey of 31,000 people across 31 countries\", \"78% of AI users are bringing their own tools to work — Bring Your Own AI (BYOAI)\". Of the leaders, \"60% say their company lacks a vision and plan to implement it.\" A tool that people bring along themselves may be missing from every list of the organization. In Exercise 1, you find such tools.",
    )
    guess_byoai
    return (guess_byoai,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who is responsible.** Governing AI starts with roles. On 3 April 2025, the US Office of Management and Budget (OMB) issued memorandum M-25-21 to the federal agencies. Within 60 days, "the head of each agency must retain or designate a Chief AI Officer (CAIO)", to "promote AI innovation, adoption, and governance, in coordination with appropriate agency officials." Within 90 days, each of the large agencies under the CFO Act had to convene an AI governance board, chaired at the level of the Deputy Secretary, with the CAIO as vice-chair. A company can set up similar roles: a lead for AI, a committee for questions of ethics. Such a body needs a clear task and support. On 26 March 2019, Google announced an "Advanced Technology External Advisory Council (ATEAC)" with eight members, "holding four meetings starting in April". Nine days later, Google wrote: "It's become clear that in the current environment, ATEAC can't function as we wanted." and "So we're ending the council and going back to the drawing board."

        **What is in use.** An AI inventory is a list of the AI systems an organization uses or builds, with for each one at least its owner and its purpose. M-25-21 says that each agency "must inventory its AI use cases at least annually", and post "a public version on the agency's website". The inventory is where the rest starts: a system that is not on the list gets no risk register, no owner and no checks. A policy on acceptable use says which tools people may use, and for what; M-25-21 asks that "agencies should develop a policy that sets the terms for acceptable use of generative AI", within 270 days.

        **Shadow AI.** Shadow AI is AI that people use for their work without the organization knowing about it or approving it, such as a chatbot in a personal account. In the survey of Microsoft and LinkedIn, 78% of the AI users brought their own tools. That brings risks along: on 2 May 2023, The Register reported a temporary ban on generative AI tools such as ChatGPT at one of the biggest divisions of Samsung. Korean media had reported, without confirmation, that staff "had entered corporate secrets into the chatbot in an attempt to iron out bugs". The memo of Samsung named "growing concerns about security risks presented by generative AI." A ban does not take away the need for the tool; in the view of the course, an inventory and an approved tool for the same task do more.

        **Three lines.** In July 2020, the Institute of Internal Auditors (IIA) published the three lines model, an update of its Three Lines of Defense. The model sorts roles, not departments. The governing body, such as a board of directors, "Accepts accountability to stakeholders for oversight of the organization." Management has roles in the first line, which "Leads and directs actions (including managing risk) and application of resources", and roles in the second line, which "Provides complementary expertise, support, monitoring, and challenge related to the management of risk". Internal audit is the third line: it "Maintains primary accountability to the governing body and independence from the responsibilities of management." It gives independent assurance and advice on all of it, the first and the second line included.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Blended, but not everywhere.** In the words of the IIA, "First and second line roles may be blended or separated.": in a small company, the person who builds a model may check its risks as well. The third line is different. Its independence is what makes its assurance worth something, so a team that audits work it does itself loses it. Even so, "independence does not imply isolation": internal audit and management coordinate. The numbers do not set an order either: "The numbering (first, second, third) should not be taken to imply sequential operations." and "Instead, all roles operate concurrently."

        **The organization in code.** The organization of the exercises is made up by the course. `C.INVENTORY` is a set with the four AI tools it approved: ChatPal, CodeMate, NoteTaker and TransLite. `C.USAGE` is a list of twelve pairs, one for each team that uses a tool, such as `("sales", "ChatPal")`: a tuple with the team first and the tool second. `C.TEAMS` holds its seven teams, and `C.TOOLS` the seven tools in use or in the inventory, from A to Z. `C.ROLES` is a dict with five teams that have a part in the governance of AI, each with a set of the lines it works in: `{"product team": {1}, "data science": {1, 2}, "risk office": {2}, "AI policy team": {2, 3}, "internal audit": {3}}`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI inventory** | AY-eye IN-vun-tor-ee | a list of the AI systems an organization uses or builds, with for each one at least its owner and its purpose | `C.INVENTORY` |
        | **shadow AI** | SHAD-oh AY-eye | AI that people use for their work without the organization knowing about it or approving it | what `shadow` gives |
        | **three lines model** | THREE LYNES MOD-ul | a model of the IIA that sorts roles: a governing body, management with a first and a second line, and internal audit as an independent third line | `C.ROLES` |
        | `{...}` with values | | a set written out, such as `{"HR"}`; `set()` is an empty set, since `{}` is an empty dict | `{2, 3}` |
        | `.add` | | `s.add(x)` puts `x` in the set `s`, once | `used.add("ChatPal")` |
        | `-`, `&`, <code>&#124;</code> on sets | | `a - b` is the set of the items in `a` but not in `b`, `a & b` of the items in both, <code>a &#124; b</code> of the items in at least one | `{"ChatPal", "PixelDraw"} - {"ChatPal"}` gives `{"PixelDraw"}` |
        """),
        L.watch_out("This lesson is not legal advice. M-25-21 applies to US federal agencies, as the course read it on 3 December 2026; a company chooses its own roles, unless a law asks for certain ones."),
        L.watch_out("The three lines are roles, not departments: one team can have roles in the first and the second line. Only the independence of the third line is not up for mixing."),
        L.watch_out("Shadow AI is not the same as forbidden AI: it is AI the organization does not know about. A tool can be a fine choice and still be shadow AI, until someone puts it in the inventory."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To set up the governance of AI in an organization:

    1. Name who is responsible: a governing body for oversight, and a lead for AI in management, such as a CAIO.
    2. Make an AI inventory: every AI system in use or in development, with its owner and its purpose.
    3. Ask the teams which AI tools they use, and compare their answers with the inventory: what is in use but not on the list is shadow AI.
    4. Write a policy on acceptable use, so people know which tools they may use, and for what.
    5. Give each role its line: the first for the work and its risk, the second for expertise and challenge, the third for independent assurance. Check that no team in the third line works in another line as well.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.USAGE`, `C.INVENTORY` and `C.ROLES`? The cell shows the first three pairs of `C.USAGE` and how many pairs there are, the inventory from A to Z, what `-`, `&` and <code>&#124;</code> give for two small sets `a` and `b`, and the lines of the AI policy team. Run the cell.
    """)
    return


@app.cell
def example_usage():
    print(C.USAGE[:3])
    print(len(C.USAGE))
    print(sorted(C.INVENTORY))
    a = {"ChatPal", "PixelDraw"}
    b = {"ChatPal", "NoteTaker"}
    print(sorted(a - b), sorted(a & b), sorted(a | b))
    print(C.ROLES["AI policy team"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The first three pairs are `[('sales', 'ChatPal'), ('support', 'ChatPal'), ('legal', 'TransLite')]`, and there are `12`. The inventory holds `['ChatPal', 'CodeMate', 'NoteTaker', 'TransLite']`. For the two small sets, `a - b` keeps `['PixelDraw']`, `a & b` keeps `['ChatPal']`, and <code>a &#124; b</code> holds all three names: `['ChatPal', 'NoteTaker', 'PixelDraw']`. The AI policy team works in the lines `{2, 3}`. In Exercise 1, `shadow` gives the tools in use that are not in the inventory; in Exercise 2, `users` gives the teams that use one tool; in Exercise 3, `conflicts` gives the teams whose work mixes the third line with another line.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shadow():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Tools nobody approved

        `shadow(usage, inventory)` gives the AI tools that are in use but not in the inventory. `usage` is a list of pairs like `C.USAGE`, and `inventory` a set of tools like `C.INVENTORY`. `used` starts as an empty `set()`, and the loop goes through `usage`, one `team` and `tool` at a time; `used.add(tool)` puts each tool in the set, once. Replace the `...` with the tools in `used` that are not in `inventory`.

        The check calls `shadow(C.USAGE, C.INVENTORY)`, which should give `{"CVSorter", "PixelDraw", "SlideGen"}`. Then `shadow([("HR", "CVSorter"), ("IT", "CodeMate")], {"CodeMate"})`, which should give `{"CVSorter"}`. Then more cases, with a tool in the inventory that nobody uses, an empty list, and an empty inventory among them.
        """),
        L.task("Give back the tools in `used` that are not in `inventory`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shadow():
    box_shadow = L.code_box("shadow", lines=6)
    box_shadow
    return (box_shadow,)


@app.cell(hide_code=True)
def check_shadow(box_shadow):
    result_shadow = L.check("shadow", box_shadow.value)
    result_shadow
    return (result_shadow,)


@app.cell(hide_code=True)
def hints_shadow():
    L.hints(
        "shadow",
        [
            "`used` holds every tool in use, and `inventory` the approved ones. Which sign on sets keeps the items of the first set that are not in the second, as with `a` and `b` in the worked example?",
            "Check by hand with `shadow(C.USAGE, C.INVENTORY)`: seven tools are in use, and four of them are in the inventory; CVSorter, PixelDraw and SlideGen are not. So the check expects `{\"CVSorter\", \"PixelDraw\", \"SlideGen\"}`.",
            "`    return used ___ inventory`",
        ],
        why="`used - inventory` keeps the tools in use that the inventory misses. The check first shows cases in which every tool of the inventory is in use, so a function with `^`, which keeps the items in one of the two sets but not in both, only goes wrong in the other cases, such as `shadow([(\"HR\", \"CVSorter\")], {\"ChatPal\"})`, where ChatPal is in the inventory without being in use.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_users():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who uses it

        `users(usage, tool)` gives the teams that use one tool. `usage` is a list of pairs like `C.USAGE`, and `tool` the name of a tool, such as `"ChatPal"`. `teams` starts as an empty `set()`, and the loop goes through `usage`, one `team` and `name` at a time; when `name` is the tool, `teams` should grow by `team`. Replace the `...` with `teams` joined with a set that holds only `team`.

        The check calls `users(C.USAGE, "CVSorter")`, which should give `{"HR"}`. Then `users(C.USAGE, "PixelDraw")`, which should give `{"marketing"}`. Then more cases, with SlideGen and ChatPal, a tool that nobody uses, and an empty list among them.
        """),
        L.task("Make `teams` grow by `team`, as a set."),
    ])
    return


@app.cell(hide_code=True)
def exercise_users():
    box_users = L.code_box("users", lines=7)
    box_users
    return (box_users,)


@app.cell(hide_code=True)
def check_users(box_users):
    result_users = L.check("users", box_users.value)
    result_users
    return (result_users,)


@app.cell(hide_code=True)
def hints_users():
    L.hints(
        "users",
        [
            "`teams` is a set, and `team` a piece of text; `{team}` is a set with only `team` in it. Which sign on sets joins two sets into one?",
            "Check by hand with `users(C.USAGE, \"SlideGen\")`: sales and marketing both use SlideGen, so `teams` grows from `set()` to `{\"sales\"}`, and then to `{\"marketing\", \"sales\"}`. So the check expects `{\"marketing\", \"sales\"}`.",
            "`            teams = teams ___ {team}`",
        ],
        why="`teams | {team}` keeps the teams found so far and adds `team`. The check first shows cases in which one team uses the tool, so a function that makes `teams` just `{team}` only goes wrong in the other cases, such as `users(C.USAGE, \"SlideGen\")`, where only the last team would be left.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_conflicts():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Checking your own work

        `conflicts(roles)` gives the teams whose work mixes the third line with another line. `roles` is a dict like `C.ROLES`, with a team as key and the set of its lines as value. `found` starts as an empty `set()`, and the loop goes through `roles.items()`, one `team` and `lines` at a time; when the condition after `if` holds, `found.add(team)` puts the team in the set. The condition starts with `3 in lines`: the team works in the third line. Replace the `...` with the rest: `lines` holds more than one line.

        The check calls `conflicts(C.ROLES)`, which should give `{"AI policy team"}`. Then `conflicts({"lab": {2, 3}, "audit": {3}, "ops": {1}})`, which should give `{"lab"}`. Then more cases, with a team in the first and the third line, an empty dict, and a team in all three lines among them.
        """),
        L.task("Make the condition hold when `lines` holds more than one line."),
    ])
    return


@app.cell(hide_code=True)
def exercise_conflicts():
    box_conflicts = L.code_box("conflicts", lines=7)
    box_conflicts
    return (box_conflicts,)


@app.cell(hide_code=True)
def check_conflicts(box_conflicts):
    result_conflicts = L.check("conflicts", box_conflicts.value)
    result_conflicts
    return (result_conflicts,)


@app.cell(hide_code=True)
def hints_conflicts():
    L.hints(
        "conflicts",
        [
            "`len(lines)` counts the lines in the set `lines`. Which comparison asks whether that number is more than 1?",
            "Check by hand with `conflicts(C.ROLES)`: two teams work in the third line. Internal audit works only there, so `len(lines)` is 1; the AI policy team works in the lines 2 and 3, so `len(lines)` is 2. So the check expects `{\"AI policy team\"}`.",
            "`        if 3 in lines and len(lines) ___ 1:`",
        ],
        why="`len(lines) > 1` holds for a team in the third line with at least one other line. The check first shows cases in which each team that mixes the third line with another line works in the second line, so a function with `2 in lines` only goes wrong in the other cases, such as `conflicts({\"lab\": {1, 3}, \"audit\": {3}})`, where the lab works in the first and the third line.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rename():
    mo.md(r"""
    ### Exercise 4. From defense to lines

    Until 2020, the model of the IIA was called the Three Lines of Defense. The update of July 2020 dropped the word defense from the name.
    """)
    return


@app.cell(hide_code=True)
def choice_rename_cell():
    choice_rename = L.choice(
        "rename",
        question="Why did the IIA drop the word defense in 2020?",
        options={
            "four": "The model has four lines of defense now, not three",
            "right": "Risk management is as much about seizing opportunities as about defense",
            "audit": "Internal audit no longer needs to be independent",
            "law": "A law in the United States forbade the word defense in models of governance and risk management for companies",
        },
        correct="right",
        why={
            "right": "Right: the IIA says that risk-based decision-making \"is as much about seizing opportunities as it is about defensive moves\", and in the words of its president Richard F. Chambers, \"Risk management goes beyond mere defense.\" What could an organization miss if it used no AI at all, just to stay safe?",
            "four": "The update still has three lines, and calls them roles. What did the IIA say about risk-based decision-making?",
            "audit": "Independence still defines the third line. What did the IIA say about risk-based decision-making?",
            "law": "No law did that; the IIA chose the new name itself. What did it say about risk-based decision-making?",
        },
    )
    choice_rename
    return (choice_rename,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Managing AI risk: frameworks, appetite and residual risk](/course/open/gov-risk-management?lang=en), one register held the risks of one system; an AI inventory says which systems need such a register at all. In [From idea to retirement: the life cycle of an AI system](/course/open/sys-lifecycle?lang=en), one system went from idea to retirement, and the inventory follows each system on that way. [Principles and guidelines](/course/open/rai-principles?lang=en) say what an organization wants; roles and lines say who makes sure of it. The sets of [Tuples, sets and sorting](/course/open/py-tuples-sets?lang=en) did the counting. By your `shadow`, three tools of the made-up organization are shadow AI: CVSorter, PixelDraw and SlideGen. By your `users`, ChatPal is in use in four teams, and the three shadow tools in HR, marketing and sales. By your `conflicts`, only the AI policy team mixes the third line with another line, so it would audit work it helps to shape. An organization that knows what it uses, and who checks whom, can govern its AI. Next on the route of this domain comes *Who builds it: diversity in AI teams*: the people in those teams shape what an AI system does as well.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_rename, result_conflicts, result_shadow, result_users):
    L.wrap_up(result_shadow, result_users, result_conflicts, choice_rename)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
