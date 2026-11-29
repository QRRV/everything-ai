# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-fiction-and-policy. Route: course/route/lessen/mens.yaml. Checks, the survey, Speedy and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-fiction-and-policy", "en")
    C = L.checks   # the lesson's survey, the model of Speedy, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_type():
    quick_type = L.choice(
        "quick-type",
        question="In the lesson's list of 15 stories, \"Frankenstein\" (1818) is the oldest story of one type. Which type?",
        options={
            "helper": "The helper, which serves its makers",
            "right": "The rebel, which turns against its makers",
            "companion": "The companion",
            "outgrows": "The mind that outgrows us, since the creature grows past what Victor Frankenstein can understand or control",
        },
        correct="right",
        why={
            "right": "The creature turns against its maker: a rebel, the oldest one in the list. In this lesson, you meet the name that Isaac Asimov gave to the fear behind such stories.",
            "helper": "The creature does not serve Victor Frankenstein. What does it do with its maker? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).",
            "companion": "In the lesson's list, the companions begin in 1999. What does the creature do with its maker? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).",
            "outgrows": "In the lesson's list, the mind that outgrows us begins in 1956. What does the creature do with its maker? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).",
        },
    )
    quick_type
    return (quick_type,)


@app.cell(hide_code=True)
def quick_check_compare():
    quick_compare = L.choice(
        "quick-compare",
        question='With `years = {"R.U.R.": 1920, "Portal": 2007}`, what is `years["Portal"] < years["R.U.R."]`?',
        options={
            "true": "`True`",
            "right": "`False`, since 2007 is larger than 1920",
            "titles": '`True`, since the title "Portal" comes before "R.U.R." in the alphabet',
            "error": "An error, since `<` only compares numbers that you type yourself",
        },
        correct="right",
        why={
            "right": '`years["Portal"]` is 2007 and `years["R.U.R."]` is 1920, and `2007 < 1920` is `False`. In this lesson, you compare two numbers from two dictionaries in the same way.',
            "true": 'Look up both values first: which years do `years["Portal"]` and `years["R.U.R."]` give? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).',
            "titles": "Square brackets look up the values, so `<` compares two years, not two titles. Which is smaller, 2007 or 1920? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).",
            "error": "`<` compares two numbers wherever they come from, a dictionary included. Which is smaller, 2007 or 1920? See [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en).",
        },
    )
    quick_compare
    return (quick_compare,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    When people argue about AI, stories argue along. A politician warns of killer robots, a newspaper prints a still from a film, a company promises a helper that never tires. Stories shape what people hope for and fear from AI, and so what they ask of policy: the rules that governments and organizations make. In this lesson, you meet Isaac Asimov's laws for robots, the fear that Asimov gave a name, and a survey of what 1,078 people felt about eight stories of AI; and you turn one of Asimov's stories into a small model in Python.

    **An everyday example.** Ask people what could go wrong with AI, and many answer with a film: machines that take over the world. Ask them what goes wrong with AI today, and the answers are smaller and closer to home: a chatbot that makes up a source, or a system that turns down a job application without a reason.
    """)
    return


@app.cell(hide_code=True)
def predict_concern():
    guess_concern = L.guess(
        "concern",
        question="In 2019, a survey asked 1,078 people in the UK about eight short stories of what AI might bring: four hopes, such as a life without hard work, and four fears, such as machines that rise up against us. For how many of the eight did more people feel concerned than excited?",
        options={
            "two": "2",
            "four": "4: the four fears",
            "right": "6 of the 8",
            "all": "All 8, since people fear every new technology more than they look forward to it",
        },
        reveal="**6 of the 8.** Only two hopes excited more people than they concerned: a life without hard work, with 29% excited and 13% concerned, and a much longer life, with 25% and 21%. The uprising, the story of \"The Terminator\", concerned 45% and excited 7%. Even two hopes concerned more people than they excited. In this lesson, you find these stories with a function.",
    )
    guess_concern
    return (guess_concern,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three laws for robots.** In 1942, the magazine "Astounding Science Fiction" published Isaac Asimov's story "Runaround". In it, Asimov wrote down three laws for robots, which Asimov's later robot stories keep to, and which became known as the Three Laws of Robotics:

        1. "A robot may not injure a human being or, through inaction, allow a human being to come to harm."
        2. "A robot must obey the orders given it by human beings except where such orders would conflict with the First Law."
        3. "A robot must protect its own existence as long as such protection does not conflict with the First or Second Law."

        **A circle on Mercury.** In "Runaround", the robot Speedy is sent to fetch selenium from a pool on Mercury, 17 miles away. Above the pool, a gas attacks Speedy's iron body, so the third law pushes it back. The order was given casually, so the second law pulls only weakly; and Speedy is an expensive robot, so its third law was made stronger. Speedy circles the pool, where the pull and the push are equal. Powell, one of the two men on Mercury, breaks the circle by walking out into danger: the first law beats the other two, and Speedy carries Powell back to safety.

        The course turns the circle into a small model of its own, since Asimov gives no numbers. The urge to obey the casual order is 2, and the urge to protect itself is 7 divided by the distance to the pool, so it grows as Speedy comes near:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Each law works as written, and still the robot ends up somewhere nobody wanted. That is what Asimov's robot stories do again and again: they are thought experiments, which change one thing about the world and follow where it leads. Here, the thing they change is a robot that keeps to fixed rules.

        **A fear with a name.** Asimov called the fear that a made being turns against its maker the **Frankenstein complex**, after the creature in "Frankenstein". In a 1964 essay, Asimov described a stock plot of science fiction: "robots were created and destroyed their creator". Asimov's robots keep to their laws, partly as an answer to that plot. Films kept returning to it: in "The Terminator" (1984), a defense computer turns against the people who built it.

        **Stories in the debate.** In December 2018, the Royal Society, the UK's national academy of sciences, published work on stories about AI. Western stories, it found, "predominantly show hyper-aggressive figures like the Terminator", while Japanese stories more often show AI "as a friend or tool"; and such stories can have "significant consequences for research, funding and regulation". In 2019, Stephen Cave and Kanta Dihal sorted stories about AI into four hopes, each with the fear it can turn into:

        | Hope | What AI brings | Fear | What goes wrong |
        |---|---|---|---|
        | immortality | a much longer life | inhumanity | people lose what makes them human |
        | ease | a life without hard work | obsolescence | people are not needed anymore |
        | gratification | every wish fulfilled | alienation | people end up alone with their machines |
        | dominance | power over others | uprising | the machines turn against us |

        How people see AI, they wrote, "can influence how it is developed, deployed and regulated". The same year, they and Kate Coughlan asked 1,078 people in the UK about these eight stories: how well they knew each one, how likely they found it, and whether it made them excited or concerned. The uprising was well known: 44% had met it in the media or in conversation.

        **What stories got right.** In November 1909, E. M. Forster published "The Machine Stops": people live alone in rooms under the ground, talk to each other through something like video calls and instant messages, and depend on a huge Machine for everything, until the Machine stops. More than a century later, video calls are part of everyday life. But a story is not a forecast: it picks one change and follows it through. Some stories hit the mark, as Forster's screens did; many miss, and the metal robots of film, with a will of their own, look little like the AI that people use today, which is mostly software that learns from data.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **Frankenstein complex** | FRANK-en-stine COM-plex | Asimov's name for the fear that a made being turns against its maker, as the creature does in "Frankenstein" | `C.CONCERNED["uprising"]` |
        """),
        L.watch_out("In this lesson, policy means the rules that a government or an organization makes, such as a law about AI. In other lessons, policy has a technical meaning as well, for the way a program that learns chooses what to do. And to shape here means to influence: stories shape what people think."),
        L.watch_out("The survey asked people in the UK, in 2019, about short stories the researchers wrote. It says what these people felt then, not what everyone thinks of AI; and people who gave a score in between, neither excited nor concerned, count in neither number."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    Compare hopes and fears in a survey:

    1. Put the percentage of people excited by each story in one dictionary, and the percentage concerned in a second one, with the same keys.
    2. Go through the keys with a `for` loop.
    3. Look up both numbers of a key, and compare them with `>`.
    4. Add each key for which the comparison is `True` to a list, with `append`.
    5. Read the result as what these people said, then: not as what AI will do.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.EXCITED` is a dictionary with each of the eight stories of the survey as a key, such as `"uprising"`, and the percentage of people it excited as the value; `C.CONCERNED` has the percentage it concerned, and `C.HOPES` lists the four hopes. The cell shows both numbers of each hope, then the number of stories and the percentage that the uprising concerned. Run the cell.
    """)
    return


@app.cell
def example_survey():
    for _name in C.HOPES:
        print(_name, C.EXCITED[_name], C.CONCERNED[_name])
    print(len(C.CONCERNED), C.CONCERNED["uprising"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Ease (29 against 13) and immortality (25 against 21) excited more people than they concerned. Gratification (11 against 30) and dominance (17 against 34) did not, although they are hopes. In Exercise 1, you find every story that concerned more people than it excited; in Exercise 2, you write one step of the model of Speedy.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_concern():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. More concern than excitement

        `more_concern(excited, concerned)` gets two dictionaries with the same keys: `excited` has the percentage of people excited by each story, and `concerned` the percentage concerned. The loop goes through each `name`, and `names.append(name)` adds it to the list `names` when more people were concerned than excited by it. Replace the `...` with that comparison.

        The check calls `more_concern({"ease": 29, "uprising": 7, "immortality": 25, "dominance": 17}, {"ease": 13, "uprising": 45, "immortality": 21, "dominance": 34})`, which should give `["uprising", "dominance"]`. Then other dictionaries, among them empty ones. The picture runs your function on all eight stories of the survey.
        """),
        L.task("Find the stories that concerned more people than they excited."),
    ])
    return


@app.cell(hide_code=True)
def exercise_concern():
    box_concern = L.code_box("more_concern", lines=7)
    box_concern
    return (box_concern,)


@app.cell(hide_code=True)
def check_concern(box_concern):
    result_concern = L.check("more_concern", box_concern.value)
    result_concern
    return (result_concern,)


@app.cell(hide_code=True)
def hints_concern():
    L.hints(
        "more_concern",
        [
            "`concerned[name]` is the percentage of people concerned by the story `name`, and `excited[name]` the percentage excited by it. The story goes in `names` when the first number is the larger one.",
            "Compare two numbers with `>`: `45 > 7` is `True`, since 45 is larger than 7.",
            "`        if ___:`",
        ],
        why="`concerned[name] > excited[name]` is `True` when more people were concerned by the story than excited by it. In the survey, that holds for 6 of the 8 stories: the four fears, and two hopes, gratification and dominance.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Speedy's circle

        In the course's model of "Runaround", `step(distance, obey)` gets Speedy's `distance` to the pool, in miles, and `obey`, the urge to obey the order: the second law. The urge to protect itself, the third law, is `protect = 7 / distance`: small far from the pool, and larger near it. When the urge to obey is the stronger one, Speedy steps a mile closer; otherwise, a mile back. Replace the `...` with that test.

        The check calls `step(17, 2)`, which should give `16`: 17 miles from the pool, the casual order, 2, beats the urge to protect itself, 7 / 17, about 0.41. Then other distances and orders. The picture walks your Speedy 24 steps, starting 17 miles from the pool, with the casual order.
        """),
        L.task("Write one step of Speedy's walk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=6)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "`obey` is the urge to obey, and `protect` the urge to protect itself at this `distance`. Speedy steps closer when the first one is larger.",
            "Compare the two urges with `>`: 17 miles from the pool, `2 > 7 / 17` is `True`, so Speedy steps closer.",
            "`    if ___:`",
        ],
        why="`obey > protect` sends Speedy closer while the order is the stronger urge. With the casual order of 2, Speedy walks from 17 miles to 3, and then goes back and forth between 3 and 4 miles, around 3.5 miles, where the two urges are equal: a circle, as in the story.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thought():
    mo.md(r"""
    ### Exercise 3. A story in the debate

    Back to the debate, and the films in it.
    """)
    return


@app.cell(hide_code=True)
def choice_thought_cell():
    choice_thought = L.choice(
        "thought",
        question="In a debate about a law on AI, someone points to \"The Terminator\". How does this lesson suggest reading such a story?",
        options={
            "forecast": "As a forecast of what AI will do",
            "right": "As a thought experiment: it shows one way things could go, and the debate still needs evidence about real systems",
            "ignore": "As something to leave out, since a made-up story says nothing",
            "fear": "As proof that people fear AI, so the law should do whatever calms that fear the most, whatever the evidence about real systems says",
        },
        correct="right",
        why={
            "right": "A story changes one thing and follows it through. That can show a risk worth checking, but it says something about the story, not about the systems a law is for.",
            "forecast": "A story is not a measurement of what AI will do. What can a story show, if not a forecast?",
            "ignore": "A story can show a risk worth checking, as Asimov's laws showed how fixed rules go wrong. How can a debate use a story without taking it as a forecast?",
            "fear": "Fears are worth hearing, but a law needs evidence about real systems as well. How can a story help without taking the place of that evidence?",
        },
    )
    choice_thought
    return (choice_thought,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Made beings in stories: from golems to robots on screen](/course/open/hist-artificial-beings?lang=en), you sorted stories of made beings into types; here, you saw how such stories enter the debate about AI: Asimov's laws as a thought experiment about rules, the Frankenstein complex as a fear with a name, and a survey of what people hope for and fear. Two dictionaries with the same keys gave each story two numbers to compare. In *Three tribes: symbols, statistics and networks*, you leave the stories for the schools of AI that each bet on one way to build intelligence.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_thought, result_concern, result_step):
    L.wrap_up(result_concern, result_step, choice_thought)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
