# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-genai-patterns. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-genai-patterns", "en")
    C = L.checks   # ask_first and own_share, the made-up plans and texts, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en) and [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hidden():
    quick_hidden = L.choice(
        "quick-hidden",
        question="A voice assistant knows 12 commands, and a household finds 3 of them in a week of talking to it. What explains this best?",
        options={
            "right": "Nothing on the assistant shows which commands exist",
            "lazy": "The household hardly tried",
            "few": "The assistant knows too few commands",
            "natural": "Talking is natural, so the household found every command it needed, and the other 9 are of no use to it",
        },
        correct="right",
        why={
            "right": "Right: with natural interaction, the options stay hidden, and people have to guess what works. A chat window with a language model has the same catch. What could show a person what the model can do?",
            "lazy": "Household c in that lesson tried 8 times, and found 2 commands. What did the household lack? See [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en).",
            "few": "With 12 commands, there was more to find than the households found. What kept the other commands out of sight? See [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en).",
            "natural": "Talking feels easy, but a household cannot use a command that it never finds. What does talking hide? See [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en).",
        },
    )
    quick_hidden
    return (quick_hidden,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="What makes a language model an agent?",
        options={
            "answer": "It answers one question",
            "right": "It works in a loop toward a goal: it picks a tool, sees the result, and picks again",
            "big": "It has very many parameters",
            "free": "It runs without any limit, since a step limit would stop it before the goal and make it useless",
        },
        correct="right",
        why={
            "right": "Right: an agent acts, step by step, and does more than answer. In this lesson, such an agent stops at some steps to ask its user first. Which steps would you want to be asked about?",
            "answer": "A model that answers one question is a chatbot, at one end of the autonomy spectrum. What does an agent do besides answering? See [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).",
            "big": "Size does not make an agent: a small model can be one too. What does the agent loop add? See [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).",
            "free": "A step limit stops an agent that keeps going, such as one that repeats the same tool call. What does an agent do in its loop? See [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Language models write fluent text and code, and so they show up in many shapes: in a chat window of their own, inside the tools that people already use, as agents that act for a person, and even as screens that they draw themselves. Each shape gives the person a different role: asking, accepting or ignoring, approving, or looking. In [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en), you met three styles of interaction. Generative AI mixes them into new patterns, and each pattern decides who holds the pen: the person, or the model.

    **An everyday example.** On a phone keyboard, the next word often appears above the keys while you type. You can tap it, or type on. Each tap saves a little time, and each tapped word is a word that you did not choose yourself.
    """)
    return


@app.cell(hide_code=True)
def predict_copilot():
    guess_copilot = L.guess(
        "copilot",
        question="In a study, 95 professional programmers were hired to write an HTTP server in JavaScript, as quickly as possible. 45 of them got GitHub Copilot, which suggests code inside the editor while you type, and 50 worked without it. How long did the group with Copilot take, on average, compared with the group without? Answer before you read on.",
        options={
            "same": "About as long",
            "ninety": "About 90% of the time",
            "right": "Less than half the time",
            "longer": "Longer, since reading and checking each suggestion takes time",
        },
        reveal="**Less than half the time.** In the study of Peng and others (2023), the group with Copilot took 71.17 minutes on average, and the group without 160.89 minutes: they \"completed the task 55.8% faster than the control group\". The programmers themselves \"estimated a 35% increase in productivity\", less than the study measured. And: \"Finally, this study does not examine the effects of AI on code quality.\"",
    )
    guess_copilot
    return (guess_copilot,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Chat.** In a chat window, you type a request in plain sentences, and the model answers below it. This is natural interaction, as in [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en): easy to start, while what the model can do stays hidden. The chat sits in a window of its own, apart from your work: you copy its answer into your letter, your code or your spreadsheet, and check it there.
        """),
        mo.md(r"""
        **Copilot.** A copilot works inside the tool that you already use. In a code editor, it shows the code that it expects next, in a lighter color after the cursor: one key accepts it, and typing on ignores it. You stay in your own work, and the model offers small pieces that you judge one at a time. In the study of the guess, Peng and others (2023) gave 45 of 95 hired programmers GitHub Copilot, and that group finished the task in 71.17 minutes on average, against 160.89 minutes without it. "Developers with less programming experience, older programmers" and "those who program more hours per day benefited the most". The task was one server in one language, and the study did not look at the quality of the code. The **copilot pattern** is a way of working with AI in which an assistant works inside the tool that a person already uses, such as a code editor, and suggests the next piece of work, which the person accepts with one key or ignores by typing on.
        """),
        mo.md(r"""
        **Writing together.** In CoAuthor, Lee, Liang and Yang (2022) let people write stories and essays with a language model: "CoAuthor captures rich interactions between 63 writers and four instances of GPT-3 across 1445 writing sessions." With the Tab key, a writer asked for suggestions, and got a list of five. The writers could "accept or dismiss suggestions", and "edit accepted suggestions or previous texts in any order they choose". The person keeps the pen: the model proposes, and the person decides what stays. But the proposals do more than save typing. Jakesch and others (2023) "asked participants (N=1,506) to write a post discussing whether social media is good for society": some with a model that favored social media, some with a model that was critical of it, and some without a model. With the favoring model, participants were "2.04 times more likely" to argue that social media is good than without a model. And the participants "shifted their opinions in the subsequent attitude survey": 45% of the people who wrote with the favoring model said that social media is good for society, against 35% of the people who wrote without a model. The authors call this "latent persuasion by language models". **Co-writing** is writing a text together with a language model, in which the model proposes words or sentences, and the person accepts, changes or rejects each proposal and keeps the last word on what the text says.
        """),
        mo.md(r"""
        **Agents that ask.** An agent, as in [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en), works in a loop toward a goal: it picks a tool, sees the result, and picks the next step. A white paper of OpenAI on governing such agents notes that "Some decisions may be too important for users to delegate to agents", "such as independently initiating an irreversible large financial transaction". "Requiring a user to proactively authorize these actions" is "a standard way to limit egregious failures of agentic AI systems". Each such stop is an approval step. But asking has a price: if "the user must approve many decisions", the user "must make each approval quickly, reducing their ability to meaningfully consider each one". The paper leaves open how to keep approvals from becoming a "rubber stamp". So an agent should ask at the steps that matter, such as paying or sending, and not at every step.
        """),
        mo.md(r"""
        **Generated interfaces.** A model can draw the screen itself. Leviathan and others (2025), at Google Research: "Generative UI is a powerful capability in which an AI model generates not only content but an entire user experience." A question about a trip could get a page with a map, a table and buttons, made for that one question. In tests, human raters "strongly preferred" such pages "compared to standard LLM outputs", but "The sites designed by human experts had the highest preference rates." The authors add that "This evaluation did not take into account generation speed", and that it "can sometimes take a minute or more to generate results, and there are occasional inaccuracies in the outputs".

        The picture shows the five patterns side by side, with made-up examples.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The patterns differ in who holds the pen. In a chat, you copy what you choose. With a copilot, and in co-writing, the model proposes and you decide, one piece at a time. An agent acts on its own, and the person decides only at its approval steps. A generated interface even decides what you see.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **copilot pattern** | KOH-py-lut PAT-urn | a way of working with AI in which an assistant works inside the tool that a person already uses, such as a code editor, and suggests the next piece of work, which the person accepts with one key or ignores by typing on | `if key == "tab":` |
        | **co-writing** | koh-RY-ting | writing a text together with a language model, in which the model proposes words or sentences, and the person accepts, changes or rejects each proposal and keeps the last word on what the text says | `own_share(pieces)` |
        """),
        L.watch_out("The agent with its plans, steps and prices, the co-written texts, the keys of the worked example and the school of Exercise 3 are made up by the course. The studies and their numbers are real, such as the 95 hired programmers, the 1,506 people who wrote a post, and the 1,445 writing sessions of CoAuthor."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To choose a pattern for a feature with generative AI:

    1. When the person's own work is the point, such as their code or their letter, put the model inside their tool, as a copilot: suggestions that one key accepts and typing on ignores.
    2. Use a chat for questions that stand apart from one piece of work, and make it easy to bring the answer into the work.
    3. Let an agent act on its own at steps that cost little and can be undone. At steps that cost money, send something or cannot be undone, add an approval step, and ask rarely enough that each question gets real attention.
    4. In co-writing, let the person keep the pen: show proposals one at a time, and keep track of which words came from the model.
    5. Watch the leaning of the model: its proposals can shift what people write, and what they think.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    A made-up programmer works with a copilot, which makes 8 suggestions in an hour. The list `keys` holds what the programmer pressed at each suggestion: `"tab"` accepts it, `"type"` types on and ignores it, and `"esc"` dismisses it. The loop counts how many suggestions the programmer accepted. Run the cell.
    """)
    return


@app.cell
def example_keys():
    keys = ["tab", "type", "tab", "tab", "esc", "type", "tab", "type"]
    accepted = 0
    for key in keys:
        if key == "tab":
            accepted = accepted + 1
    print(accepted)
    print(accepted / len(keys))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The programmer accepted 4 of the 8 suggestions, half of them: each one a small choice, made in a second. In Exercise 1, you write when a made-up agent stops to ask its user, before it acts. In Exercise 2, you count how much of a co-written text the person typed: what about a suggestion that the person changed?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_ask_first():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. An agent that asks first

        A made-up agent carries out a plan, step by step. Each step in `steps` is a tuple `(name, euros, undo)`: its name, what it costs in euros, and `True` when it can be undone. `for name, euros, undo in steps:` gives each value of a step its own name, as `x, y = point` does. `ask_first(steps, limit)` gives the names of the steps at which the agent stops and asks its user first: each step that costs more than `limit`, and each step that cannot be undone. `asks` collects them, with `asks.append(name)`. Replace the `...` with the test.

        The check calls `ask_first([("search", 0, True), ("book", 120, False), ("note", 0, True)], 50)`, which should give `["book"]`. Then `ask_first([("hold", 0, True), ("hotel", 90, True), ("pay", 200, False)], 50)`, which should give `["hotel", "pay"]`, and `ask_first([("look", 0, True), ("list", 5, True)], 50)`, which should give `[]`. Then more cases, with the three made-up plans of the picture among them.
        """),
        L.task("Ask at each step that costs more than the limit or cannot be undone."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask_first():
    box_ask_first = L.code_box("ask_first", lines=7)
    box_ask_first
    return (box_ask_first,)


@app.cell(hide_code=True)
def check_ask_first(box_ask_first):
    result_ask_first = L.check("ask_first", box_ask_first.value)
    result_ask_first
    return (result_ask_first,)


@app.cell(hide_code=True)
def hints_ask_first():
    L.hints(
        "ask_first",
        [
            "`euros` is what one step costs, `limit` the most that the agent may spend without asking, and `undo` is `True` when the step can be undone. `a or b` is true when at least one of the two is true, and `not undo` is true when `undo` is false.",
            "Check by hand with `ask_first([(\"deposit\", 50, True), (\"send\", 0, False)], 50)`: the deposit costs exactly 50, which is not more than the limit, and can be undone, so the agent goes on. Sending is free, and cannot be undone, so the agent asks. So the check expects `[\"send\"]`.",
            "`        if ___:`",
        ],
        why="`euros > limit or not undo` is true for a step that costs more than the limit, and for a step that cannot be undone, even a free one. `euros > limit` alone lets the agent send something, or pay a small amount, without asking, and that cannot be taken back.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_own_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. What the person typed

        In co-writing, a text grows piece by piece. Each piece in `pieces` is a tuple `(source, words)`. `source` is `"typed"` for words that the person typed, `"accepted"` for a suggestion of the model taken as it was, and `"edited"` for a suggestion that the person took and then changed; `words` is the number of words of the piece. `own_share(pieces)` gives the share of all the words that the person typed. `total` counts all the words, with `total = total + words`, and `own` the typed ones, with `own = own + words`. The `return` line divides `own` by `total`. Replace the `...` with the test.

        The check calls `own_share([("typed", 30), ("accepted", 10)])`, which should give `0.75`. Then `own_share([("accepted", 12), ("typed", 20), ("accepted", 8)])`, which should give `0.5`, and `own_share([("accepted", 25)])`, which should give `0.0`. Then more cases, with the three made-up texts of the picture among them.
        """),
        L.task("Count the words of the pieces that the person typed."),
    ])
    return


@app.cell(hide_code=True)
def exercise_own_share():
    box_own_share = L.code_box("own_share", lines=9)
    box_own_share
    return (box_own_share,)


@app.cell(hide_code=True)
def check_own_share(box_own_share):
    result_own_share = L.check("own_share", box_own_share.value)
    result_own_share
    return (result_own_share,)


@app.cell(hide_code=True)
def hints_own_share():
    L.hints(
        "own_share",
        [
            "`source` says where a piece came from, `words` how many words it has, and `own` holds the words that the person typed so far. `==` asks whether two values are the same, and works on texts too.",
            "Check by hand with `own_share([(\"edited\", 40), (\"typed\", 10), (\"accepted\", 50)])`: the person typed 10 of the 100 words, and the 40 edited words began as the model's. So the check expects `0.1`.",
            "`        if ___:`",
        ],
        why="`source == \"typed\"` is true only for the pieces that the person typed. `source != \"accepted\"` counts the edited suggestions as well, and gives 0.5 instead of 0.1 for the case of the second hint.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. A school and its model

    Use what you read about co-writing, and what the picture of Exercise 2 showed.
    """)
    return


@app.cell(hide_code=True)
def choice_which_school():
    choice_which = L.choice(
        "which",
        question="A made-up school lets students write an essay on a debated question, with suggestions of a language model in the editor. What should the school watch most closely?",
        options={
            "speed": "That the suggestions come fast",
            "right": "That the model's leaning can shift what students write and think",
            "length": "That the essays get longer",
            "none": "Nothing, since students who accept or dismiss each suggestion themselves always keep their own views",
        },
        correct="right",
        why={
            "right": "Right: in the study of Jakesch and others, a model that leaned one way made people more likely to argue its way, and shifted their views in a survey afterwards, even though they could dismiss every suggestion. What could the school do, such as showing each student the share that they typed?",
            "speed": "Speed matters little for an essay on a debated question. What did the study with 1,506 writers find about the leaning of a model?",
            "length": "Length says little about whose views an essay holds. What did the study with 1,506 writers find about the leaning of a model?",
            "none": "In the study of Jakesch and others, people could accept or dismiss each suggestion, and their posts and views still moved toward the model's. What does that mean for the students?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Pointing, talking or delegating: styles of interaction](/course/open/hai-interaction-styles?lang=en), you met direct manipulation, interface agents and natural interaction. Generative AI mixes them. A chat is natural interaction, a copilot puts suggestions inside the work that you point at, and an agent of [What an agent is: a model, tools and a loop](/course/open/agent-idea?lang=en) acts for you, with approval steps where it matters: by your `ask_first`, the agent asked 7 times in 16 steps at a limit of 50 euros, and 10 times at a limit of 0. In co-writing, the person keeps the pen, and your `own_share` showed how much of each text the person typed: 25% of the essay. In *Designing a conversation: turns, repair and fallback*, you design how a system that talks takes turns, and what it does when it misunderstands.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_ask_first, result_own_share):
    L.wrap_up(result_ask_first, result_own_share, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
