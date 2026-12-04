# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-welfare-state. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-welfare-state", "en")
    C = L.checks   # decide, moved and automatic, the data of the lesson, and the pictures




@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Predictive policing](/course/open/soc-predictive-policing?lang=en) and [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pai():
    quick_pai = L.choice(
        "quick-pai",
        question="A forecast finds 50 of the 100 crimes of a city in 50 of its 200 squares. What does `pai(50, 100, 50, 200)` give?",
        options={
            "true": "`0.5`",
            "right": "`2.0`: half of the crimes in a quarter of the city",
            "rest": "`0.25`",
            "large": "`0.5`, as `pai` gives the share of the crimes that the forecast finds, 50 of the 100, and the size of the marked area does not count",
        },
        correct="right",
        why={
            "right": "Right: a share of 0.5 of the crimes in a share of 0.25 of the squares, twice what the size of the area would give. Were all crimes in the records, or only the ones the police went looking for?",
            "true": "`0.5` is the share of the crimes alone. How much of the city do the 50 squares cover? See [Predictive policing](/course/open/soc-predictive-policing?lang=en).",
            "rest": "`0.25` is the share of the city that the squares cover. What do you divide by it? See [Predictive policing](/course/open/soc-predictive-policing?lang=en).",
            "large": "The index divides the share of the crimes by the share of the area, so the size of the marked area counts. What is 0.5 divided by 0.25? See [Predictive policing](/course/open/soc-predictive-policing?lang=en).",
        },
    )
    quick_pai
    return (quick_pai,)


@app.cell(hide_code=True)
def quick_check_score():
    quick_score = L.choice(
        "quick-score",
        question="On a scorecard, distance gives 2 points, an income change 3 and not being Dutch 4, and an application goes to a person for a check from 6 points. Application A has only an income change; application D has an income change and is not Dutch. Which goes to a check?",
        options={
            "none": "Neither: both stay under 6 points",
            "right": "Only D: 3 and 4 make 7 points, from nationality",
            "joint": "Both",
            "large": "Both, as an income change counts twice on such a scorecard, once for the change and once for the check, so A and D both reach 6 points",
        },
        correct="right",
        why={
            "right": "Right: A scores 3 and D scores 7, while the two did the same things; only nationality differs. What did the Dutch Data Protection Authority call this indicator in 2020?",
            "none": "A scores 3, and D scores 3 and 4. Which of the two reaches 6? See [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en).",
            "joint": "A has only the income change, 3 points. Does A reach 6? See [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en).",
            "large": "Each indicator that holds counts once, with its own points. What do A and D score? See [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en).",
        },
    )
    quick_score
    return (quick_score,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en), you saw hard rules and a risk score in the Dutch benefits system, and in [Predictive policing](/course/open/soc-predictive-policing?lang=en), forecasts that send the police where the records point. This lesson steps back: what changes when decisions about benefits, taxes and permits move from people at desks to systems? Who still sees an unusual case, who makes the rules, and what happens when nobody looks before a decision goes out? Then you work it out yourself: a decision by a rule and by an official who may make an exception, how many decisions change when a designer moves one limit, and the bill a system sends by itself.

    **An everyday example.** At a ticket counter, the clerk sees that your train was late, and lets you on the next one with the same ticket. A ticket machine cannot see the delay: it sells you a new ticket, or nothing. Who decides about the late train when only the machine is left?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_computer = L.guess(
        "computer",
        question="Every year, about 11 million tax returns come in at the Dutch tax administration. In a chapter of 2020, Zouridis, Van Eck and Bovens wrote how many of them the computer decides, without an official. About what share is that? Answer before you read on.",
        options={
            "few": "About a tenth",
            "share": "About half",
            "right": "About nine in ten",
            "none": "None: by law, an official decides on every return, and the computer only sorts the forms and does the sums",
        },
        reveal="**About nine in ten.** The chapter says: \"Some 90% of the 11 million tax returns submitted annually are decided by the computer.\" The rest go to a tax official, picked by a set of rules for the risk of fraud. Below, you see what such a shift does to the room to decide, and what can happen when a system decides alone.",
    )
    guess_computer
    return (guess_computer,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **People at the desk.** In a book of 1980, Michael Lipsky described **street-level bureaucracy**: the public service workers "who interact directly with citizens and who have substantial discretion in the execution" of their work, "from teachers and police officers to social workers", and also judges and public-interest lawyers. Their discretion, the room to decide, lets them treat an unusual case as unusual; it also lets two officials decide the same case in different ways. Lipsky argued that such workers "ought to be viewed as policymakers, rather than just implementers of policy": what they decide each day is the policy that people meet.

        **From the desk to the screen to the system.** In 2002, Mark Bovens and Stavros Zouridis described how information technology changes such organizations, with Dutch agencies as examples. A chapter of 2020 by Zouridis, Van Eck and Bovens sums it up: "Yesterday's street-level bureaucrat thus evolved into a screen-level bureaucrat, mainly engaged in entering forms". In a system-level bureaucracy, "it is the computer that says 'yes' or 'no'", and "No longer do the street-level bureaucrats form the core of the organization, but those who build and refine the systems". The room to decide does not vanish: it "shifted to discretion exercised in designing the IT systems". In 2014, the computer decided 77% of the cases of the Dutch child benefit, for just under 2 million claimants. A rule decides every case the same way, so "Prejudices and biases of individual street-level bureaucrats no longer play a role"; but an unusual case meets the same rule as every other, and "Most IT systems have difficulty in giving retroactive effect to a decision."

        **The digital welfare state.** On 11 October 2019, a report of Philip Alston, the UN Special Rapporteur on extreme poverty and human rights, went to the General Assembly. Its subject is the **digital welfare state**: "The digital welfare state is either already a reality or emerging in many countries across the globe." Systems of social protection and assistance are more and more driven by digital data and technologies, "used to automate, predict, identify, surveil, detect, target and punish". Such technologies "remove discretion from human decision makers", and "citizens become ever more visible to their Governments, but not the other way around." The report calls this "a complete reversal of the traditional notion that the State should be accountable to the individual." It names a framework in Australia that "can automatically, without the involvement of a human decision maker, lead to the suspension of payments", and the case of SyRI in the Netherlands. An article of NYU School of Law quotes the warning: "There is a grave risk of stumbling zombie-like into a digital welfare dystopia".

        **When a system decides alone.** In Michigan, the unemployment agency used MiDAS, a system of 47 million dollars, which decided on fraud without a human from 1 October 2013 to 7 August 2015. When records did not match, it "sent questionnaires to an electronic mailbox on the benefits website" and "gave them 10 days to respond"; "If the system does not register a response within 10 days, it automatically finds that somebody has committed fraud." But "many people never received the messages". The bill was "about five times the original benefits, which included repayment and fines of 400 percent plus interest.", collected from wages and tax refunds. A state review of some of those cases found the system wrong in 93% of them. In January 2024, a court approved a settlement of 20 million dollars for about 3,000 people. In Australia, Robodebt "effectively shifted the onus for proving whether debt existed from Centrelink", the agency, to the people on benefits; on 7 July 2023, a Royal Commission called it "a crude and cruel mechanism, neither fair nor legal".

        **What it means.** A system can be more consistent than a person at a desk, and treat like cases alike. But the room to decide moves to the people who write the rules and pick the limits, out of sight of the people the decisions are about. An unusual case meets the same rule as every other; a mistake in a rule repeats for everyone it hits; a mismatch or a silence can count as guilt; and the burden to prove moves to the person. Before a government lets a system decide, four questions help: who can still see an unusual case; who chose the rules and the limits, and who checks them; can a person explain their side before the system acts; and how quickly is a wrong decision undone, for everyone it hit?

        **From data to code.** `decide(income, limit, unusual, official)` gives whether an application is granted: by the rule, or by an exception that an official makes for an unusual case. `moved(incomes, old, new)` gives how many decisions change when the designer of a system moves the limit from `old` to `new`. `automatic(owed, mismatch, answered)` gives the bill a system sends by itself.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, three kinds of bureaucracy, with where the room to decide sits. In the middle, two shares of the decisions that the computer made in the Netherlands. At the bottom, the steps of MiDAS, and the share of its findings that a review found wrong.

        **The data in code.** `C.APPLICANTS` holds five made-up applicants, each as a list of the income and whether the case is unusual, such as `[1210, True]`, and `C.LIMIT` holds the made-up limit, `1200`. `C.INCOMES` holds eight made-up incomes, and `C.OLD` and `C.NEW` an old and a new limit, `1200` and `1250`. `C.CLAIMANTS` holds five made-up claimants, each as a list of what the person owes, whether the records do not match, and whether the person answered, such as `[1000, True, False]`. `C.decide`, `C.moved` and `C.automatic` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **street-level bureaucracy** | STREET-lev-ul byoo-ROK-ruh-see | the public service workers who deal with citizens face to face and have room to decide each case, such as officials at a desk, police officers and social workers | `C.decide` |
        | **digital welfare state** | DIJ-i-tul WEL-fair STAYT | a welfare state in which benefits, checks and sanctions are more and more run by digital systems and algorithms | `C.automatic` |
        """),
        L.watch_out("A system that treats every case the same is not neutral by that alone: the people who wrote its rules and picked its limits made the choices, out of sight."),
        L.watch_out("The share of decisions that a computer makes says nothing about how often it is right: MiDAS decided alone, and a review found it wrong 93 of every 100 times."),
        L.watch_out("A silence is not proof: a questionnaire in a mailbox that nobody opens, or one that never arrived, says nothing about fraud."),
        L.watch_out("Discretion cuts both ways: an official can help an unusual case, and can also treat two like cases in different ways."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a system that decides about benefits, taxes or permits:

        1. Find out what it decides by itself, and what goes to a person.
        2. Ask who wrote the rules and picked the limits, and who checks those choices.
        3. Ask what happens to an unusual case: who can see it, and who can make an exception.
        4. Ask what the system does with a mismatch or a silence, and whether a person looks before a bill, a stop or a penalty.
        5. Ask who must prove what, and how a person can explain their side and appeal.
        6. Ask how a wrong decision is undone, also months later, and for everyone the same rule hit.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Does a system without an official grant an applicant with an income of 1500 over a limit of 1200, whose case is unusual? How many of the eight made-up incomes change their decision when the limit moves from 1200 to 1250? And what bill does a person who owes 2500 get, when the records do not match and no answer came? The cell shows `C.decide(1500, 1200, True, False)`, `C.moved(C.INCOMES, 1200, 1250)` and `C.automatic(2500, True, False)`. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.decide(1500, 1200, True, False))
    print(C.moved(C.INCOMES, 1200, 1250))
    print(C.automatic(2500, True, False))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `False`: without an official, the system refuses the unusual case, which an official could have granted. `4`: moving the limit by 50 changes 4 of the 8 decisions at once, all made by whoever picked the number. `12500`: a person who owes 2500 gets a bill of five times that, without anyone looking at the case. In Exercise 1, you write `decide`; in Exercise 2, `moved`; and in Exercise 3, `automatic`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_decide():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The desk or the system?

        `decide(income, limit, unusual, official)` gives whether an application is granted, `True` or `False`. `income` is the income of the applicant and `limit` the income limit of the rule; `unusual` is `True` when the case is unusual, such as a one-off payment that pushed the income over the limit; and `official` is `True` when an official at a desk decides, and `False` when a system decides alone. The first test grants every income up to the limit. The second test is for the exception: an official may grant an unusual case over the limit, and a system never does. Replace the `...` with that test: `and` holds when both sides hold.

        The check calls `decide(1210, 1200, True, True)`, which should give `True`. Then `decide(1210, 1200, True, False)`, which should give `False`. Then more applicants, with an official and a case that is not unusual such as `decide(1201, 1200, False, True)` among them.
        """),
        L.task("Make the second test hold when an official decides and the case is unusual."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decide():
    box_decide = L.code_box("decide", lines=7)
    box_decide
    return (box_decide,)


@app.cell(hide_code=True)
def check_decide(box_decide):
    result_decide = L.check("decide", box_decide.value)
    result_decide
    return (result_decide,)


@app.cell(hide_code=True)
def hints_decide():
    L.hints(
        "decide",
        [
            "The exception needs two things at once: `official` is true, as an official decides, and `unusual` is true, as the case is unusual. Which word joins two tests so that both must hold?",
            "Check by hand: in `decide(1210, 1200, True, True)`, 1210 is over the limit, and an official sees an unusual case, so it should give `True`. A hidden case is `decide(1201, 1200, False, True)`: an official, but a case that is not unusual, so `False`.",
            "`    if official and ___:`",
        ],
        why="`official and unusual` holds only when an official decides and the case is unusual: the exception that a person can make, and a rule in a system cannot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_moved():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. One number, many decisions

        `moved(incomes, old, new)` gives how many decisions change when the designer of a system moves the income limit from `old` to `new`, a higher one. `incomes` is a list of the incomes of the applicants. An income up to `old` was granted already, and an income above `new` stays refused; the decision changes for an income above `old` and at most `new`. `count` starts at 0, and the loop goes through the list with `income`. Replace the `...` with the test for an income whose decision changes: `and` joins two comparisons, and `<=` holds when the left number is at most the right one.

        The check calls `moved([1150, 1210, 1250, 1300, 1190], 1200, 1250)`, which should give `2`. Then `moved([980, 1020, 1100, 1300], 1000, 1200)`, which should give `2`. Then more lists, with an income right at the old limit such as `moved([1000, 1000, 1001], 1000, 1100)` among them.
        """),
        L.task("Make the test hold for an income above `old` and at most `new`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_moved():
    box_moved = L.code_box("moved", lines=7)
    box_moved
    return (box_moved,)


@app.cell(hide_code=True)
def check_moved(box_moved):
    result_moved = L.check("moved", box_moved.value)
    result_moved
    return (result_moved,)


@app.cell(hide_code=True)
def hints_moved():
    L.hints(
        "moved",
        [
            "The decision changes for an `income` above `old`, and at most `new`: two comparisons that must both hold. How do you write above with `>`, and at most with `<=`?",
            "Check by hand: in `moved([1150, 1210, 1250, 1300, 1190], 1200, 1250)`, 1210 and 1250 lie above 1200 and at most 1250, so it should give `2`. A hidden case is `moved([1000, 1000, 1001], 1000, 1100)`: the two incomes of 1000 were granted already, so only 1001 changes, `1`.",
            "`        if income > old and income <= ___:`",
        ],
        why="`income > old and income <= new` holds for an income that the old limit refused and the new one grants: one number picked by a designer changes all those decisions at once.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_automatic():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A bill without a person

        `automatic(owed, mismatch, answered)` gives the bill that a system like MiDAS sends by itself. `owed` is what the person owes back if the claim is right, `mismatch` is `True` when the records of the person and of the employer do not match, and `answered` is `True` when the person answered the questionnaire in time. When the records do not match and no answer came, the system bills the repayment plus a penalty of 400 percent, `owed + owed * 4`; otherwise, it sends no bill by itself, `0`. Replace the `...` with that test: `not` turns `True` into `False`, and `False` into `True`.

        The check calls `automatic(1000, True, False)`, which should give `5000`. Then `automatic(1000, True, True)`, which should give `0`. Then more claimants, with records that match such as `automatic(800, False, False)` among them.
        """),
        L.task("Make the test hold when the records do not match and the person did not answer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_automatic():
    box_automatic = L.code_box("automatic", lines=5)
    box_automatic
    return (box_automatic,)


@app.cell(hide_code=True)
def check_automatic(box_automatic):
    result_automatic = L.check("automatic", box_automatic.value)
    result_automatic
    return (result_automatic,)


@app.cell(hide_code=True)
def hints_automatic():
    L.hints(
        "automatic",
        [
            "The system bills when two things hold at once: `mismatch` is true, and `answered` is false. How do you test that something does not hold?",
            "Check by hand: in `automatic(1000, True, False)`, the records do not match and no answer came, so the bill is 1000 plus 4 times 1000, `5000`. A hidden case is `automatic(800, False, False)`: no answer, but the records match, so `0`.",
            "`    if mismatch and not ___:`",
        ],
        why="`mismatch and not answered` holds when the records do not match and no answer came: a silence counts as fraud, and nobody looks at the case.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. Before the system decides

    A municipality wants a system that decides on applications for special assistance, and sends a letter with a penalty by itself when the records of an applicant do not match those of another agency. The seller says the system is right in 95 of every 100 tests.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What should the municipality build in first?",
        options={
            "tests": "More tests, until the system is right in 99 of every 100 cases",
            "right": "A person who looks at the case before a refusal or a penalty, and a way for the applicant to explain first",
            "approve": "A rule that treats every applicant exactly the same, so that no official can make an exception",
            "tool": "A letter that tells the applicant about the penalty within 30 days of the decision, with the reasons the system found and an address for questions, so that the applicant can pay or object afterward",
        },
        correct="right",
        why={
            "right": "Right: a person can see an unusual case, and an applicant who can explain before the system acts is not judged on a mismatch or a silence alone. Who checks the rules and the limits that the system uses?",
            "tests": "Even 99 of 100 right leaves many wrong decisions among thousands of applicants, and a test does not see an unusual case. What happens to the applicants that the system gets wrong?",
            "approve": "Treating every applicant the same is what the system does already; the exception for an unusual case is what an official adds. Who would still see such a case?",
            "tool": "A letter after the decision leaves the penalty in place until the applicant objects, and puts the burden on the applicant. What would MiDAS have needed before a bill went out?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Predictive policing](/course/open/soc-predictive-policing?lang=en), you saw forecasts that send the police where the records point, and in [The childcare benefits scandal and SyRI](/course/open/rai-case-toeslagen-syri?lang=en), hard rules and a risk score in the Dutch benefits system. Here, you saw what changes when decisions move from the desk to the system: the room to decide moves to the people who design the rules. Your `decide` showed the two unusual cases that only an official grants. Your `moved` showed that one limit changes 4 of 8 decisions at once. And your `automatic` showed a bill of five times what a person owes, without anyone looking at the case. Next on the route of this domain comes *Trust, hype and public understanding*: how much people trust AI, and how hype shapes what they expect of it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_automatic, result_decide, result_moved):
    L.wrap_up(result_decide, result_moved, result_automatic, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
