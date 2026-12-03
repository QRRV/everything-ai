# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-safety-culture. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-safety-culture", "en")
    C = L.checks   # normal, silent and decider, the systems, reports and crew of the lesson, and the pictures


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
        question="In the three lines model of the IIA, which role belongs to the third line?",
        options={
            "work": "Doing the work and owning its risks",
            "right": "Independent assurance, such as internal audit",
            "board": "Accepting accountability to stakeholders, as a board of directors does",
            "all": "Writing the AI policy, checking the second line and building models whenever the first line has too much work, as long as one team stays in charge of all of it",
        },
        correct="right",
        why={
            "right": "Right: the third line is worth something because it is independent. Lines and audits only catch what people tell them about: what happens to the problems nobody reports?",
            "work": "That is the first line, with management. Which line looks at all the others from outside? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "board": "That is the governing body, above the lines. Which line looks at all the others from outside? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "all": "A team that does all of that cannot check its own work. Which line looks at all the others from outside? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_lines
    return (quick_lines,)


@app.cell(hide_code=True)
def quick_check_conflicts():
    quick_conflicts = L.choice(
        "quick-conflicts",
        question="`conflicts(roles)` gave the teams whose work mixes the third line with another line. What does `conflicts({\"audit\": {3}, \"lab\": {1, 3}, \"ops\": {1, 2}})` give?",
        options={
            "audit": "`{\"audit\"}`",
            "right": "`{\"lab\"}`, the one team in the third line and another line",
            "ops": "`{\"lab\", \"ops\"}`",
            "none": "`set()`, since a team only counts when it works in all three lines, and none of these teams does",
        },
        correct="right",
        why={
            "right": "Right: the lab works in the first and the third line, and ops is not in the third line at all. Roles on paper are one thing; does anyone in such a team dare to say that something almost went wrong?",
            "audit": "Audit works in the third line only, so its independence holds. Which team mixes the third line with another one? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "ops": "Ops works in two lines, but not in the third. Which team mixes the third line with another one? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "none": "One other line is enough to mix. Which team mixes the third line with another one? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_conflicts
    return (quick_conflicts,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Policies, inventories and audits only see what reaches them. When a model almost leaks private data, or a test run almost goes live, the people who saw it decide whether anyone hears about it, and they decide by what happened the last time someone spoke up. In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an organization gave AI roles, policies and three lines. This lesson is about what makes those work in practice: why accidents in complex systems are, in a sense, normal, how some organizations still manage to fail very rarely, and what a safety culture asks of a team that builds AI. You find the systems where small failures can cascade, the teams that never report what almost went wrong, and the role that should decide when something unexpected happens.

    **An everyday example.** In a kitchen where the cook shouts at anyone who drops a plate, nobody mentions the wobbly shelf. In a kitchen where the cook asks what made the plate fall, someone points at the shelf, and it gets fixed before it falls on anyone.
    """)
    return


@app.cell(hide_code=True)
def predict_asrs():
    guess_asrs = L.guess(
        "asrs",
        question="Since 1976, pilots, air traffic controllers and others in aviation can report safety problems to the Aviation Safety Reporting System (ASRS), voluntarily and in confidence. How many reports has it collected so far? Answer before you read on.",
        options={
            "right": "Over 2 million",
            "few": "About 20,000",
            "some": "About 200,000",
            "rare": "About 2,000, since people in aviation rarely report a problem that did not end in an accident",
        },
        reveal="**Over 2 million.** NASA runs ASRS, and the US aviation authority, the FAA, pays for it. It calls itself \"a voluntary, confidential, non-punitive, safety reporting system\": \"All reports are held in strict confidence and de-identified by ASRS safety analysts.\", and the FAA offers people who report \"protections against certificate action and civil fine.\" Most reports are not about accidents, but about things that almost went wrong. Each of them is a lesson that cost nothing. In Exercise 2, you find the teams of a made-up AI company that report no near misses at all.",
    )
    guess_asrs
    return (guess_asrs,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Normal accidents.** In the book *Normal Accidents* (1984), the sociologist Charles Perrow argued that some accidents are built into a system. The book looks at two properties. Interactions are complex when "two or more discrete failures can interact in unexpected ways", in the words of a review of the book. Coupling is tight when one part reacts to another at once, without slack: "Tightly coupled systems respond more rapidly to perturbations, but the response may be disastrous." In a system with both, an "unexpected interaction of two or more failures (because of interactive complexity)" "causes a cascade of failures (because of tight coupling)". Perrow saw the accident at the nuclear plant at Three Mile Island in 1979 as such a normal accident: in a complex system, some faults cannot be avoided by planning. Loose coupling is the opposite: "Loosely coupled systems can accommodate shocks, failures, and pressures for change without destabilization."

        **High-reliability organizations.** And yet some organizations run dangerous work with very few accidents. Karl Weick and Kathleen Sutcliffe studied such high-reliability organizations, which "include aircraft carriers, nuclear power plants and firefighting crews.", and named five practices: "Preoccupation with failure.", "Reluctance to simplify interpretations.", "Sensitivity to operations.", "Commitment to resilience." and "Deference to expertise." The first means treating every small slip as a warning: "Encourage the reporting of errors and pay attention to any failures." A near miss, an event that could have caused harm and did not, is then a lesson to learn from, not a secret to keep. The last means that the person who knows a problem best decides, not the person who ranks highest: "Avoid using rank and status as the sole basis for determining who makes decisions when unexpected events occur."

        **Safety culture.** The shared attitudes and habits that make people take safety seriously, report problems without fear, and put safety above speed when the two clash, are called a safety culture. For AI, the AI Risk Management Framework of the US standards institute NIST (2023) asks for one: under GOVERN 4, "Organizational teams are committed to a culture that considers and communicates AI risk." GOVERN 4.1 asks for "a critical thinking and safety-first mindset", and GOVERN 4.3 for practices "to enable AI testing, identification of incidents, and information sharing."
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Perrow drew a chart with the interactions across, from linear to complex, and the coupling up, from loose to tight. According to a review of the book, the post office sits near the linear and loose corner, research and development firms near complex and loose, dams near linear and tight, and nuclear power plants near complex and tight. The course scored four AI systems on the same chart, from 0 to 10, by its own judgment. A spam filter does one thing at a time, and a person can always look in the spam folder. A chat assistant is complex, but a person reads each answer before acting on it. A trading bot and a coding agent that changes live servers on its own are complex and act at once: they sit in the shaded corner, with the nuclear plant.

        **The data in code.** `C.SYSTEMS` is a dict with a dict for each system, by name, with the keys `"complexity"` and `"coupling"`, each a score from 0 to 10. `C.LINE` is `5`. `C.TEAMS` is the set of the five teams of a made-up AI company, and `C.REPORTS` a list of the reports they filed in one quarter, each a tuple of a team and a kind, such as `("evals", "near miss")`. `C.CREW` is a dict with, for each role on call, a dict with its `"rank"` (5 is the highest) and its `"years"`: a dict with its years of experience with each kind of problem, `"outage"`, `"bias"` and `"leak"`. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **normal accident** | NOR-mul AK-sih-dunt | an accident that comes from the system itself, because its interactions are complex and its coupling is tight, so failures meet and spread in ways nobody planned | `C.SYSTEMS["nuclear plant"]` |
        | **high-reliability organization** | hy rih-ly-uh-BIL-ih-tee or-guh-nuh-ZAY-shun | an organization that runs dangerous work with very few accidents, through constant attention to small failures and deference to expertise | `C.CREW` |
        | **safety culture** | SAYF-tee KUL-chur | the shared attitudes and habits that make people take safety seriously, report problems without fear, and put safety above speed when the two clash | `C.REPORTS` |
        | **near miss** | NEER MIS | an event that could have caused harm and did not | `("evals", "near miss")` |
        | `a and b` | | `True` when `a` and `b` are both `True` | `True and False` gives `False` |
        """),
        L.watch_out("Perrow's chart places kinds of systems by judgment, not by measurement, and the scores of the AI systems here are the course's own. The point is the two questions it asks of any system: can failures meet in unexpected ways, and is there time and slack to step in?"),
        L.watch_out("Few reports is not the same as few problems. A team that reports nothing may be safe, or may have learned that speaking up costs more than it gains."),
        L.watch_out("This lesson is not legal advice. The NIST framework is voluntary; the sources are summarized here as the course read them on 3 December 2026."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To build a safety culture around an AI system:

    1. Ask of each system whether failures can meet in unexpected ways, and whether there is time and slack to step in; where both answers are bad, add slack, such as a person who approves before an action takes effect.
    2. Make reporting easy and safe: report near misses as well as incidents, and keep the person who reports out of trouble.
    3. Look for silence: a team that reports no near misses is a question, not a good sign.
    4. Agree beforehand who decides on an unexpected problem: whoever knows that problem best, whatever their rank.
    5. Share what you learn from incidents and near misses, within the organization and, where you can, outside it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows the two scores of the nuclear plant and the line, the scores of every system on the chart, the fifth report in `C.REPORTS` taken apart into two names, the teams from A to Z, and the rank of the director with its years of experience with an outage. Run the cell.
    """)
    return


@app.cell
def example_safety():
    plant = C.SYSTEMS["nuclear plant"]
    print(plant["complexity"], plant["coupling"], C.LINE)
    for name, entry in C.SYSTEMS.items():
        print(name, entry["complexity"], entry["coupling"])
    team, kind = C.REPORTS[4]
    print(team, "|", kind)
    print(sorted(C.TEAMS))
    print(C.CREW["director"]["rank"], C.CREW["director"]["years"]["outage"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The nuclear plant scores 9 and 9, both above the line of 5. Of the other systems, the trading bot (7 and 9) and the coding agent (8 and 6) have both scores at 5 or more as well; the dam (2 and 8) is tightly coupled with linear interactions, and the research lab (8 and 2) and the chat assistant (7 and 3) are complex with loose coupling. `team, kind = C.REPORTS[4]` takes the fifth report apart into two names: deploy reported an incident. The five teams are `['data', 'deploy', 'evals', 'support', 'training']`. The director has rank 5, the highest, and 1 year of experience with an outage. In Exercise 1, `normal` finds the systems in the corner of normal accidents; in Exercise 2, `silent` finds the teams that report no near misses; in Exercise 3, `decider` finds the role that knows a problem best.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_normal():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The corner of normal accidents

        `normal(systems, line)` gives the names of the systems in `systems` whose interactions are complex and whose coupling is tight: both scores at `line` or more. `systems` is a dict like `C.SYSTEMS`, and `line` a number. `found` starts as an empty list, and the loop goes through `systems.items()`, with the name of each system in `name` and its dict in `entry`; when the condition after `if` holds, `found.append(name)` adds the name. Replace the `...` with a condition: `entry["complexity"]` is at least `line`, and `entry["coupling"]` is at least `line`.

        The check calls `normal(C.SYSTEMS, 5)`, which should give `["nuclear plant", "trading bot", "coding agent"]`. Then `normal({"warehouse robot": {"complexity": 6, "coupling": 8}, "self-driving car": {"complexity": 8, "coupling": 9}}, 7)`, which should give `["self-driving car"]`. Then more cases, with the line at 7, a system right on the line, and an empty dict among them.
        """),
        L.task("Make the condition hold when both scores are at least `line`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_normal():
    box_normal = L.code_box("normal", lines=7)
    box_normal
    return (box_normal,)


@app.cell(hide_code=True)
def check_normal(box_normal):
    result_normal = L.check("normal", box_normal.value)
    result_normal
    return (result_normal,)


@app.cell(hide_code=True)
def hints_normal():
    L.hints(
        "normal",
        [
            "`entry[\"complexity\"] >= line` asks whether the interactions are complex enough, and `entry[\"coupling\"] >= line` whether the coupling is tight enough. Which word joins the two, so that a system needs both?",
            "Check by hand with `normal(C.SYSTEMS, 5)`: the nuclear plant scores 9 and 9, the trading bot 7 and 9, and the coding agent 8 and 6. The dam scores 2 and 8, so its interactions are linear; the research lab (8 and 2) and the chat assistant (7 and 3) have loose coupling, and the post office and the spam filter score low on both. So the check expects `[\"nuclear plant\", \"trading bot\", \"coding agent\"]`.",
            "`        if entry[\"complexity\"] >= line ___ entry[\"coupling\"] >= line:`",
        ],
        why="`entry[\"complexity\"] >= line and entry[\"coupling\"] >= line` keeps the systems with both scores at `line` or more. The check first shows cases in which no score lies exactly on the line, so a function with `>` only goes wrong in the other cases, such as `normal(C.SYSTEMS, 7)`, where the trading bot scores exactly 7 for its interactions.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_silent():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Who stays silent

        `silent(reports, teams)` gives the teams in `teams` that reported no near miss. `reports` is a list like `C.REPORTS`, and `teams` a set like `C.TEAMS`. `speaking` starts as an empty `set()`, and the loop goes through `reports`, with each tuple taken apart into `team` and `kind`; when the condition holds, `speaking.add(team)` puts the team in `speaking`. At the end, `teams - speaking` gives the teams that are not in `speaking`. Replace the `...` with a condition: `kind` is `"near miss"`.

        The check calls `silent(C.REPORTS, C.TEAMS)`, which should give `{"deploy", "training"}`. Then `silent([("ops", "near miss"), ("ml", "incident")], {"legal", "ml", "ops"})`, which should give `{"legal", "ml"}`. Then more cases, with a report of another kind, an empty list, and a team that reported both kinds among them.
        """),
        L.task("Make the condition hold when the report is a near miss."),
    ])
    return


@app.cell(hide_code=True)
def exercise_silent():
    box_silent = L.code_box("silent", lines=7)
    box_silent
    return (box_silent,)


@app.cell(hide_code=True)
def check_silent(box_silent):
    result_silent = L.check("silent", box_silent.value)
    result_silent
    return (result_silent,)


@app.cell(hide_code=True)
def hints_silent():
    L.hints(
        "silent",
        [
            "`kind` holds the kind of a report, such as `\"incident\"`. Which comparison asks whether `kind` is exactly `\"near miss\"`?",
            "Check by hand with `silent(C.REPORTS, C.TEAMS)`: evals reported two near misses, data two and support one, so those three teams go into `speaking`. Deploy reported three incidents and no near miss, and training reported nothing. So the check expects `{\"deploy\", \"training\"}`.",
            "`        if kind ___ \"near miss\":`",
        ],
        why="`kind == \"near miss\"` puts a team in `speaking` as soon as it reports one near miss. The check first shows cases in which every report is a near miss or an incident, so a function with `kind != \"incident\"` only goes wrong in the other cases, such as `silent([(\"ops\", \"idea\"), (\"ml\", \"near miss\")], {\"ml\", \"ops\"})`, where ops filed an idea.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decider():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who decides

        In a high-reliability organization, the decision on an unexpected problem goes to whoever knows that problem best, not to whoever ranks highest. `decider(crew, problem)` gives the role in `crew` with the most years of experience with `problem`; with a tie, the one that comes first in `crew`. `crew` is a dict like `C.CREW`, and `problem` the name of a problem, such as `"outage"`. `best` starts as an empty text `""` and `most` as `-1`; the loop goes through `crew.items()`, with each role in `role` and its dict in `entry`, and `years = entry["years"][problem]` is its experience with the problem. When the condition holds, the role goes into `best`, and its years into `most`. Replace the `...` with a condition: `years` is more than `most`.

        The check calls `decider(C.CREW, "outage")`, which should give `"on-call engineer"`. Then `decider(C.CREW, "bias")`, which should give `"data scientist"`. Then more cases, with a leak, two roles with just as many years, and an empty dict among them.
        """),
        L.task("Make the condition hold when the role has more years with the problem than the most so far."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decider():
    box_decider = L.code_box("decider", lines=10)
    box_decider
    return (box_decider,)


@app.cell(hide_code=True)
def check_decider(box_decider):
    result_decider = L.check("decider", box_decider.value)
    result_decider
    return (result_decider,)


@app.cell(hide_code=True)
def hints_decider():
    L.hints(
        "decider",
        [
            "`years` is the experience of this role with the problem, and `most` the most years of the roles before it. Which comparison asks whether this role beats all of them?",
            "Check by hand with `decider(C.CREW, \"outage\")`: the director has 1 year, the team lead 4, the security officer 2, the on-call engineer 6 and the data scientist 0. `best` becomes the director, then the team lead, then the on-call engineer, and stays there. So the check expects `\"on-call engineer\"`.",
            "`        if years ___ most:`",
        ],
        why="`years > most` hands the decision to a role only when it has more years than every role before it. The check first shows cases in which no two roles have just as many years, so a function with `>=` only goes wrong in the other cases, such as `decider({\"night shift\": {\"rank\": 1, \"years\": {\"outage\": 3}}, \"day shift\": {\"rank\": 2, \"years\": {\"outage\": 3}}}, \"outage\")`, where the night shift comes first.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_uber():
    mo.md(r"""
    ### Exercise 4. A case from practice

    On 18 March 2018, in Tempe, Arizona, a test car of Uber Advanced Technologies Group (ATG), driven by its own system, struck and killed a pedestrian. "The ADS detected the pedestrian 5.6 seconds before impact.", but "The system design precluded activation of emergency braking for collision mitigation", and the operator who should have stepped in was looking at a phone. In its report of 19 November 2019, the NTSB, the US safety board for transport, named three failings of Uber ATG as contributing, "all a consequence of its inadequate safety culture."
    """)
    return


@app.cell(hide_code=True)
def choice_uber_cell():
    choice_uber = L.choice(
        "uber",
        question="What did the NTSB recommend to Uber ATG?",
        options={
            "stop": "To stop testing self-driving cars for good",
            "right": "A safety management system with a safety policy, risk management, safety assurance and safety promotion",
            "staff": "To replace its operators with more careful ones",
            "none": "Nothing for Uber ATG itself: all its recommendations went to the federal road safety agency, to the state of Arizona and to the association of state motor vehicle agencies",
        },
        correct="right",
        why={
            "right": "Right: recommendation H-19-52 asks Uber ATG to \"Complete the implementation of a safety management system for automated driving system testing\", with at a minimum \"safety policy, safety risk management, safety assurance, and safety promotion.\" A culture does not change by decree; such a system turns it into habits, such as assessing risks before a test and reporting what almost went wrong. Which of your three functions would have asked about the operator who was looking away?",
            "stop": "The NTSB looked for ways to make testing safer, not to end it. If the failings came from a culture, what would change it?",
            "staff": "The NTSB named the company's oversight of its operators, not only the one operator. If the failings came from a culture, what would change it?",
            "none": "Recommendations went to those three as well, and one went to Uber ATG itself. If the failings came from its culture, what would change it?",
        },
    )
    choice_uber
    return (choice_uber,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), roles, policies and three lines gave AI a place in an organization; here, a safety culture decided whether those roles hear about problems in time. By your `normal`, three of the eight systems on Perrow's chart sit in the corner of normal accidents: the nuclear plant, the trading bot and the coding agent, where failures can meet and spread before anyone steps in. By your `silent`, two of the five teams of the made-up company reported no near miss: deploy, with three incidents, and training, with nothing at all. By your `decider`, the on-call engineer decides on an outage, the data scientist on bias and the security officer on a leak, while the director, with the highest rank, decides on none of them. The crash of the test car of Uber ATG shows what an inadequate safety culture costs, and the NTSB answered with a safety management system. Next on the route of this domain comes *Buying AI: suppliers and contracts*: much of the AI an organization uses comes from outside, and a contract decides what it may know and demand.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_uber, result_decider, result_normal, result_silent):
    L.wrap_up(result_normal, result_silent, result_decider, choice_uber)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
