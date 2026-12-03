# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-corporate-governance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-corporate-governance", "en")
    C = L.checks   # independent, majority and catastrophic, the board, trust and concerns of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_lines():
    quick_lines = L.choice(
        "quick-lines",
        question="In the three lines model of the IIA (2020), what is the role of the governing body?",
        options={
            "first": "It leads the daily work, as the first line",
            "right": "It accepts accountability to stakeholders for oversight of the organization",
            "audit": "It audits management, as the third line",
            "signs": "Nothing on its own: it signs what management proposes, while internal audit carries all of the oversight and answers to nobody",
        },
        correct="right",
        why={
            "right": "Right: the governing body \"Accepts accountability to stakeholders for oversight of the organization.\" In a company, that body is the board of directors. Who chooses the board, and what can it do when the CEO does not tell it everything?",
            "first": "The first line leads the work and manages its risks. What does the body above the lines do? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "audit": "Internal audit is the third line, and answers to the governing body. What does the governing body itself do? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "signs": "In the model, internal audit answers to the governing body, and the governing body carries the accountability. What does the governing body do? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_lines
    return (quick_lines,)


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="`shadow(usage, inventory)` gave the AI tools in use that are not in the inventory. What does `shadow([(\"HR\", \"ChatPal\"), (\"IT\", \"CodeMate\"), (\"sales\", \"ChatPal\")], {\"CodeMate\"})` give?",
        options={
            "codemate": "`{\"CodeMate\"}`",
            "right": "`{\"ChatPal\"}`, the tool missing from the inventory",
            "empty": "`set()`",
            "both": "`{\"ChatPal\", \"CodeMate\"}`, since every tool in use ends up in the set, whether the inventory lists it or not",
        },
        correct="right",
        why={
            "right": "Right: HR and sales use ChatPal, and only CodeMate is in the inventory. Such a list helps a board oversee the AI of a company; who makes sure the board hears the truth about it?",
            "codemate": "CodeMate is in the inventory, so nobody uses it in the shadow. Which tool is in use and missing from the list? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "empty": "ChatPal is in use, by two teams, and the inventory does not list it. Which tool is in use and missing from the list? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "both": "`used - inventory` takes away the tools the inventory lists. Which tool is in use and missing from the list? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Laws, regulators and buyers press on an AI company from outside. Inside, its structure decides who has the last word: who can stop a launch, who can fire the CEO, and who can change the rules of the company itself. In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization gave its AI owners and three lines under a governing body. In a company, that governing body is the board of directors, and the owners elect it. Some well-known AI developers chose unusual structures, with a nonprofit or a trust above the company, because they see the stakes of their work as unusually high. And when the people at the top do not act, the people who see a risk first, the staff, need a safe way to speak up. You find the independent directors of a made-up board, the year in which a trust gets a majority of a board, and the concerns of staff that a law of California counts as catastrophic risks.

    **An everyday example.** In a sports club, the members elect a board, and the board hires a manager. If the manager hides problems from the board, the board can replace the manager. If a member of staff sees that the stands are unsafe, it should be safe to say so, to the board or to the city, without losing the job.
    """)
    return


@app.cell(hide_code=True)
def predict_board():
    guess_board = L.guess(
        "board",
        question="On 17 November 2023, the board of OpenAI's nonprofit removed its CEO, Sam Altman. After that, the board consisted of four people: Ilya Sutskever, Adam D'Angelo, Tasha McCauley and Helen Toner. On 29 November 2023, OpenAI announced that Sam Altman was back as CEO, with a new initial board. How many of the four were on it? Answer before you read on.",
        options={
            "right": "One: Adam D'Angelo",
            "none": "None of them",
            "two": "Two of them",
            "all": "All four: a board elects its own members, so the four who removed the CEO chose the new board, and kept their seats",
        },
        reveal="**One: Adam D'Angelo.** On 17 November, the board said it had concluded that the CEO was \"not consistently candid in\" communications with the board, and named Mira Murati interim CEO. Twelve days later, OpenAI announced the new initial board: \"Bret Taylor (Chair), Larry Summers, and Adam D'Angelo.\" It would include \"a non-voting observer for Microsoft.\", and an independent committee of the board would oversee a review of the events. A few directors could remove the CEO of OpenAI in one announcement; within two weeks, the CEO was back and three of the four had left the board. In Exercise 1, you look at who on a board is independent.",
    )
    guess_board
    return (guess_board,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **The board of directors.** A company is owned by its stockholders and run day to day by its executives, led by the CEO. Between them sits the board of directors: a small group that the owners elect, that oversees the executives, and that can hire and fire the CEO. In the three lines model, it is the governing body that "Accepts accountability to stakeholders for oversight of the organization." A board sees the executives more clearly from outside, so many boards have independent directors: directors with no job at the company and no large stake in it. In November 2023, OpenAI wrote: "The majority of the board is independent, and the independent directors do not hold equity in OpenAI." The rules for who counts as independent differ by country and stock exchange; the made-up company of the exercises has a simple rule of its own.

        **The structure.** Who elects the board decides who controls the company. At OpenAI, a nonprofit was "the 501(c)(3) that acts as the overall governing body for all OpenAI activities.", with a for-profit company under it; the board of the nonprofit, not the investors, could remove the CEO. On 28 October 2025, after "nearly a year of engaging in constructive dialogue with the offices of the Attorneys General of California and Delaware.", OpenAI changed its structure: the nonprofit is "now called the OpenAI Foundation.", and the for-profit is "now a public benefit corporation, called OpenAI Group PBC." In Exercise 4, you find out who appoints its board.

        **Public benefit corporation.** A public benefit corporation, or PBC, is a for-profit company whose charter names a public benefit, and whose board must weigh that benefit too. Under the law of Delaware, it is "intended to produce a public benefit or public benefits and to operate in a responsible and sustainable manner." Its board balances the money interests of the stockholders, the interests of the people its conduct affects, and its public benefit, and at least every two years it reports to its stockholders on how it promotes that benefit. Anthropic is one too: "Anthropic is a Delaware Public Benefit Corporation, or PBC.", with as its public benefit "the responsible development and maintenance of advanced AI for the long-term benefit of humanity." In 2023, Anthropic added a Long-Term Benefit Trust, "an independent body of five financially disinterested members with an authority to select and remove a portion of our Board". As the lawyers of Anthropic described it in October 2023, the trust starts by electing one of five directors, and that number increases "to two and eventually three"; "in any event, the Trust will elect a majority of the board within 4 years." Large enough supermajorities of the stockholders can still change the arrangement without the trustees.

        **Whistleblower protection.** The people who see a risk first are often the staff. Whistleblower protection is legal protection against firing and other punishment for people who report wrongdoing or a danger at their work. In the EU, Article 87 of the AI Act says: "Directive (EU) 2019/1937 shall apply to the reporting of infringements of this Regulation", the directive that protects people who report breaches of EU law; according to the website artificialintelligenceact.eu, the article applies from 2 August 2026. In California, SB 53, signed on 29 September 2025 and in force since 1 January 2026, protects the employees of frontier developers who are "responsible for assessing, managing, or addressing risk." A frontier developer may not stop them from reporting, or punish them for it, when they disclose that its activities "pose a specific and substantial danger to public health or safety resulting from catastrophic risk, or violate the Act." In short, a catastrophic risk is a foreseeable and material risk that a frontier model contributes to the death of or serious injury to more than 50 people, or to more than one billion dollars in damage, in a single incident. A large frontier developer must also offer a way to report such concerns anonymously inside the company, with monthly updates to the person who reported.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Control goes from the top down. The owners, stockholders, a foundation or a trust, alone or together, elect the board of directors. The board oversees the executives, and hires and fires the CEO; the CEO and the other executives run the company and lead the staff. At the bottom, a report goes another way: a member of staff who sees a risk can report it to an authority, such as a regulator. Whistleblower protection keeps such a report from costing the job.

        **The data in code.** `C.BOARD` is a dict with the seven directors of a made-up AI company, Lumen AI: for each name, a dict with the job at the company, `"none"` for no job, and the share of the company the director owns, in percent, such as `"Novak": {"job": "CTO", "shares": 0.5}`. By the rule of Lumen AI, a director is independent with no job at the company and less than 1 percent of the shares. `C.TRUST` is a list of four years, each a tuple of the year, the seats the trust of the company elects and the seats on the board, such as `(2024, 1, 5)`; the board grows from five seats to seven. `C.CONCERNS` is a list of six concerns that staff of a made-up frontier developer raised about a model, each a tuple of a name, the people who could die or be seriously injured and the damage in millions of dollars, both for a single incident, such as `("C-1", 0, 300)`. `C.PEOPLE` is `50` and `C.MILLIONS` is `1000`, the two thresholds of SB 53: 1000 million dollars is one billion. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **public benefit corporation** | PUB-lik BEN-uh-fit kor-puh-RAY-shun | a for-profit company whose charter names a public benefit, and whose board must weigh that benefit beside the money interests of its stockholders | `C.BOARD` |
        | **whistleblower protection** | WIS-ul-bloh-er pro-TEK-shun | legal protection against firing and other punishment for people who report wrongdoing or a danger at their work | `C.CONCERNS` |
        | `a or b` | | `True` when `a`, `b` or both are `True` | `False or True` gives `True` |
        | `a and b` | | `True` when `a` and `b` are both `True` | `True and False` gives `False` |
        """),
        L.watch_out("This lesson is not legal advice. The rules for independent directors differ by country and stock exchange; SB 53 is simplified here, since it also protects reports of violations of the law itself and has definitions of its own, and other laws protect other reports. The sources are summarized here as the course read them on 3 December 2026."),
        L.watch_out("A public benefit corporation is still a company that makes a profit for its owners. Anthropic wrote that the form \"makes it legally permissible for directors to balance public interests with the maximization of stockholder value\", and that it does not make the directors directly accountable to other stakeholders."),
        L.watch_out("The course describes the structures of real companies as the companies and their lawyers describe them, and does not judge which structure works best. A structure on paper says who may decide; November 2023 showed how fast the people who decide can change."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find out who controls an AI company:

    1. Look up its legal form: an ordinary company, a public benefit corporation, or a nonprofit with a company under it.
    2. Find out who elects the board of directors: the stockholders, a foundation, a trust, or a mix, and how that changes over time.
    3. Count the independent directors, with no job at the company and no large stake, and check whether they hold a majority of the seats.
    4. Find out who can change the structure itself, and with which majority.
    5. Look up how staff can report a risk: a channel inside the company, and the law that protects them when they go to an authority.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows each director with the job and the shares, the third year of the trust taken apart into three names with the seats the trust does not elect, and the third concern with the two thresholds. Run the cell.
    """)
    return


@app.cell
def example_board():
    for name, entry in C.BOARD.items():
        print(name, entry["job"], entry["shares"])
    year, trust, seats = C.TRUST[2]
    print(year, trust, seats, seats - trust)
    print(C.CONCERNS[2], C.PEOPLE, C.MILLIONS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.BOARD.items()` gives each director with the entry, and `entry["job"]` and `entry["shares"]` look up the job and the shares. Rivera is the CEO, with 6 percent, and Novak the CTO, with 0.5 percent; Chen and Lind have no job and no shares, and Haddad has no job and 0.2 percent; Okafor and Sato have no job, with 12 and 2 percent. `year, trust, seats = C.TRUST[2]` takes the third year apart into three names: in 2026 the trust elects 3 of the 7 seats, and others elect the other 4. `C.CONCERNS[2]` is C-3: 10 people in danger, and a damage of 1500 million dollars, more than the 1000 of `C.MILLIONS`. In Exercise 1, `independent` finds the independent directors; in Exercise 2, `majority` finds the year in which the trust elects a majority; in Exercise 3, `catastrophic` finds the concerns that cross a threshold.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_independent():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Independent directors

        `independent(board)` gives the names of the directors in `board` with no job at the company and less than 1 percent of the shares. `board` is a dict like `C.BOARD`. `found` starts as an empty list, and the loop goes through `board.items()`, with the name of each director in `name` and the dict with the job and the shares in `entry`; when the condition after `if` holds, `found.append(name)` adds the name. Replace the `...` with a condition: `entry["job"]` is `"none"`, and `entry["shares"]` is less than 1.

        The check calls `independent(C.BOARD)`, which should give `["Chen", "Haddad", "Lind"]`. Then `independent({"Ito": {"job": "none", "shares": 0.4}, "Moss": {"job": "CFO", "shares": 0}, "Park": {"job": "none", "shares": 3}})`, which should give `["Ito"]`. Then more cases, with a director who owns exactly 1 percent, an empty board, and a board with only independent directors among them.
        """),
        L.task("Make the condition hold for a director with no job and less than 1 percent of the shares."),
    ])
    return


@app.cell(hide_code=True)
def exercise_independent():
    box_independent = L.code_box("independent", lines=7)
    box_independent
    return (box_independent,)


@app.cell(hide_code=True)
def check_independent(box_independent):
    result_independent = L.check("independent", box_independent.value)
    result_independent
    return (result_independent,)


@app.cell(hide_code=True)
def hints_independent():
    L.hints(
        "independent",
        [
            "`entry[\"job\"] == \"none\"` asks whether the director has no job at the company, and `entry[\"shares\"] < 1` whether the director owns less than 1 percent. Which word joins the two, so that both must hold?",
            "Check by hand with `independent(C.BOARD)`: Chen and Lind have no job and 0 percent, and Haddad has no job and 0.2 percent. Rivera and Novak work at the company, as CEO and CTO; Okafor and Sato have no job, with 12 and 2 percent. So the check expects `[\"Chen\", \"Haddad\", \"Lind\"]`.",
            "`        if entry[\"job\"] == \"none\" ___ entry[\"shares\"] < 1:`",
        ],
        why="`entry[\"job\"] == \"none\" and entry[\"shares\"] < 1` keeps a director with no job and less than 1 percent of the shares. The check first shows cases in which no director owns exactly 1 percent, so a function with `entry[\"shares\"] <= 1` only goes wrong in the other cases, such as `independent({\"Reyes\": {\"job\": \"none\", \"shares\": 1}, \"Ford\": {\"job\": \"none\", \"shares\": 0.9}})`, where Reyes owns exactly 1 percent.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_majority():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A trust takes control

        `majority(schedule)` gives the first year in which the trust elects more than half of the seats on the board, or `0` when that never happens. `schedule` is a list like `C.TRUST`. The loop goes through `schedule`, with each tuple taken apart into `year`, `trust` and `seats`; when the condition holds, `return year` gives the year at once. After the loop comes `return 0`. Replace the `...` with a condition: twice `trust` is more than `seats`, so the trust elects more than half of the board.

        The check calls `majority(C.TRUST)`, which should give `2027`. Then `majority([(2030, 1, 3), (2031, 2, 3)])`, which should give `2031`. Then more cases, with a trust that holds exactly half of a board of four, a trust that never gets a majority, and an empty list among them.
        """),
        L.task("Make the condition hold when the trust elects more than half of the seats."),
    ])
    return


@app.cell(hide_code=True)
def exercise_majority():
    box_majority = L.code_box("majority", lines=6)
    box_majority
    return (box_majority,)


@app.cell(hide_code=True)
def check_majority(box_majority):
    result_majority = L.check("majority", box_majority.value)
    result_majority
    return (result_majority,)


@app.cell(hide_code=True)
def hints_majority():
    L.hints(
        "majority",
        [
            "`trust * 2` is twice the seats of the trust, and `seats` holds the seats on the whole board. Which comparison asks whether twice the seats of the trust is more than the whole board?",
            "Check by hand with `majority(C.TRUST)`: in 2024 the trust elects 1 of 5 seats, in 2025 2 of 5, and in 2026 3 of 7; each time, twice its seats is not more than the board. In 2027 it elects 4 of 7, and 8 is more than 7. So the check expects `2027`.",
            "`        if trust * 2 ___ seats:`",
        ],
        why="`trust * 2 > seats` holds when the trust elects more than half of the seats. The check first shows cases in which the trust never holds exactly half of the seats, so a function with `>=` only goes wrong in the other cases, such as `majority([(2030, 2, 4), (2031, 3, 4)])`, where the trust elects 2 of 4 seats in 2030: exactly half, and no majority.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_catastrophic():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A catastrophic risk

        SB 53 protects staff who report a catastrophic risk, and the made-up developer wants to know which concerns of its staff cross a threshold. `catastrophic(concerns)` gives the names of the concerns in `concerns` with more than 50 people who could die or be seriously injured, or more than 1000 million dollars in damage. `concerns` is a list like `C.CONCERNS`. `found` starts as an empty list, and the loop goes through `concerns`, with each tuple taken apart into `name`, `harmed` and `damage`; when the condition holds, `found.append(name)` adds the name. Replace the `...` with a condition: `harmed` is more than 50, or `damage` is more than 1000.

        The check calls `catastrophic(C.CONCERNS)`, which should give `["C-2", "C-3", "C-6"]`. Then `catastrophic([("D-1", 51, 0), ("D-2", 49, 999)])`, which should give `["D-1"]`. Then more cases, with one concern right on each threshold, an empty list, and two concerns past a threshold among them.
        """),
        L.task("Make the condition hold when `harmed` is more than 50 or `damage` is more than 1000."),
    ])
    return


@app.cell(hide_code=True)
def exercise_catastrophic():
    box_catastrophic = L.code_box("catastrophic", lines=7)
    box_catastrophic
    return (box_catastrophic,)


@app.cell(hide_code=True)
def check_catastrophic(box_catastrophic):
    result_catastrophic = L.check("catastrophic", box_catastrophic.value)
    result_catastrophic
    return (result_catastrophic,)


@app.cell(hide_code=True)
def hints_catastrophic():
    L.hints(
        "catastrophic",
        [
            "`harmed > 50` asks whether more than 50 people are in danger, and `damage > 1000` whether the damage is more than 1000 million dollars. Which word joins the two, so that one of them is enough?",
            "Check by hand with `catastrophic(C.CONCERNS)`: C-2 puts 120 people in danger, C-3 a damage of 1500 million, and C-6 both 60 people and 2000 million. C-1, C-4 and C-5 stay at 50 people or less and 1000 million or less. So the check expects `[\"C-2\", \"C-3\", \"C-6\"]`.",
            "`        if harmed > 50 ___ damage > 1000:`",
        ],
        why="`harmed > 50 or damage > 1000` keeps a concern that crosses at least one threshold. The check first shows cases in which no concern lies right on a threshold, so a function with `>=` only goes wrong in the other cases, such as `catastrophic([(\"E-1\", 50, 0), (\"E-2\", 0, 1000)])`, where E-1 has exactly 50 people and E-2 exactly 1000 million.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_foundation():
    mo.md(r"""
    ### Exercise 4. A case from practice

    On 28 October 2025, OpenAI finished a change of its structure. The nonprofit that had governed OpenAI became the OpenAI Foundation, and the for-profit company under it became OpenAI Group PBC, a public benefit corporation. According to OpenAI, the Foundation holds 26 percent of OpenAI Group, Microsoft roughly 27 percent, and current and former employees and investors the remaining 47 percent.
    """)
    return


@app.cell(hide_code=True)
def choice_foundation_cell():
    choice_foundation = L.choice(
        "foundation",
        question="Who appoints the members of the board of directors of OpenAI Group PBC?",
        options={
            "microsoft": "Microsoft, as the largest stockholder with roughly 27 percent",
            "right": "The OpenAI Foundation, the nonprofit, appoints all of them",
            "owners": "The stockholders together, each by the size of the stake",
            "states": "The Attorneys General of California and Delaware, who appoint the board of every public benefit corporation in their states",
        },
        correct="right",
        why={
            "right": "Right: \"the OpenAI Foundation appoints all members of the board of directors of OpenAI Group.\" With 26 percent, the Foundation owns less than Microsoft, and still \"The OpenAI Foundation controls the for-profit business.\" Control comes from who elects the board, not only from who owns the most. Which of your three functions looks at who elects the seats?",
            "microsoft": "Microsoft holds the most shares, but shares are not the only road to control. Who elects the board of OpenAI Group?",
            "owners": "In an ordinary company, that would be the usual answer. Who elects the board of OpenAI Group?",
            "states": "The Attorneys General of California and Delaware talked with OpenAI for nearly a year before the change, but they do not appoint boards. Who elects the board of OpenAI Group?",
        },
    )
    choice_foundation
    return (choice_foundation,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), a governing body accepted the accountability for oversight; here, you looked at who sits on that body in an AI company, who elects it, and who can speak up from below. By your `independent`, three of the seven directors of Lumen AI are independent: Chen, Haddad and Lind, not a majority. By your `majority`, the trust elects a majority of the board in 2027, a year later than it would have with the old board of five. By your `catastrophic`, three of the six concerns cross a threshold of SB 53: C-2, C-3 and C-6. The OpenAI Foundation controls OpenAI Group with fewer shares than Microsoft, because it appoints the board. Next on the route of this domain comes *Impact assessments: IAMA, FRIA and DPIA*: from who decides in an AI company to how an organization weighs the effects of an AI system before it uses it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_foundation, result_catastrophic, result_independent, result_majority):
    L.wrap_up(result_independent, result_majority, result_catastrophic, choice_foundation)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
