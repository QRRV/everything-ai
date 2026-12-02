# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-transparency. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-transparency", "en")
    C = L.checks   # must_tell, notices and label, the systems and the pieces of content, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grader():
    quick_grader = L.choice(
        "quick-grader",
        question="A university uses an AI system that grades exams and sets the grade; it profiles nobody. Is it high-risk under Article 6?",
        options={
            "no": "No: it profiles nobody, so it has the way out",
            "right": "Yes: education is in Annex III, and grading sways the decision",
            "annex": "Only if it is part of a product of Annex I",
            "member": "No, since each university decides which of its own systems count as high-risk, and Annex III only gives examples that it may follow",
        },
        correct="right",
        why={
            "right": "Right: point 3 of Annex III names systems that evaluate learning outcomes, and grading is none of the four small tasks of Article 6(3). Do the systems that are not high-risk have duties under the AI Act at all?",
            "no": "A way out needs one of the four small tasks as well as no profiling, and grading sways the decision. Does it only do a small task? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "annex": "Annex I is one of the two routes, and the other runs through the uses of Annex III. Which area of Annex III is about schools and universities? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "member": "Annex III is part of the AI Act itself, the same for every university. Which area of Annex III is about schools and universities? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
        },
    )
    quick_grader
    return (quick_grader,)


@app.cell(hide_code=True)
def quick_check_polisher():
    quick_polisher = L.choice(
        "quick-polisher",
        question="A system only improves the wording of reports that teachers have already finished, and it profiles nobody. What does Article 6 say about it?",
        options={
            "high": "It is high-risk: it is used in education",
            "right": "It is not high-risk, and its provider writes down why",
            "free": "It is not high-risk, and nobody has to write anything down",
            "ban": "It is forbidden, since a system that changes the work of teachers takes over a human decision, and Article 5 forbids that in schools",
        },
        correct="right",
        why={
            "right": "Right: improving the result of a finished human activity is point (b) of Article 6(3), and by Article 6(4) its provider documents that assessment. Do some duties hold for systems that talk with people, whatever their risk?",
            "high": "A system of Annex III that only improves finished human work has the way out of Article 6(3). Which of the four small tasks is this? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "free": "By Article 6(4), a provider that takes the way out writes down its assessment before the system goes on the market. Who writes it down? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
            "ban": "Article 5 forbids a few practices, and improving the wording of a report is none of them. Which paragraph of Article 6 gives a way out? See [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en).",
        },
    )
    quick_polisher
    return (quick_polisher,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Most duties of the AI Act are for high-risk systems, as you saw in [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en). Article 50 is different: it holds for systems with and without a high risk, and it asks one thing, that people know when AI is at work. A chat window that answers like a person, a voice on the phone, a video of a real person saying words that person never said: each of them can mislead people who do not know where it comes from. In this lesson, you read Article 50, and you write functions that say when a system has to tell people, which duties of Article 50 a system has, and how a piece of content gets its label.

    **An everyday example.** Think of a newspaper. An advertisement that looks like an article carries the word "advertisement" above it, so that readers know who is speaking. Article 50 asks the same for AI: a notice, a label or a mark, so that people know what they are dealing with.
    """)
    return


@app.cell(hide_code=True)
def predict_mayor():
    guess_mayor = L.guess(
        "mayor",
        question="A marketing agency makes two things for its clients with a generator of images and video: a poster with a dragon over a castle, for a game, and a realistic video of a real mayor saying words the mayor never said, for a campaign. Which of the two does the agency have to disclose as made by AI under Article 50(4)? Answer before you read on.",
        options={
            "both": "Both: an AI system made them",
            "right": "Only the video of the mayor",
            "dragon": "Only the dragon poster",
            "none": "Neither, since the provider of the generator already marks every output in a way that machines can read, and that mark counts as telling people",
        },
        reveal="**Only the video of the mayor.** It looks like a real person and would falsely appear authentic: a deepfake, which the agency, as the deployer that uses the generator, has to disclose by Article 50(4). The dragon looks like nothing real. Both still carry the provider's mark of Article 50(2), which machines can read: a mark for machines and a notice for people are two different duties. In Exercise 3, you write the function that decides the label.",
    )
    guess_mayor
    return (guess_mayor,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Four duties.** Article 50 gives four duties, two for the provider of a system and two for its deployer. By paragraph 1, "Providers shall ensure that AI systems intended to interact directly with natural persons" are designed so that those people learn that they deal with an AI system, unless that is "obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect". A chatbot on the website of a shop that answers like a person needs such a notice; a talking dragon in a fantasy game does not. By paragraph 2, the provider of a system that makes synthetic audio, images, video or text makes sure that "the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated", for example with a watermark or with data stored in the file. That mark is for machines, such as a tool that checks where a picture comes from, and a system that only helps with standard editing, or does not substantially change its input, needs none: a grammar checker, for example. By paragraph 3, the deployer of an emotion recognition system or a biometric categorization system "shall inform the natural persons exposed thereto of the operation of the system". In the course, a system is a dictionary with the keys `"name"`, `"talks"`, `"obvious"`, `"makes"`, `"edits"` and `"senses"`. In Exercise 1, `must_tell(system)` follows paragraph 1, and in Exercise 2, `notices(system)` gives the duties of paragraphs 1 to 3.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Deepfakes and news texts.** Paragraph 4 is for the deployer that publishes content. A deepfake is a picture, sound or video that looks like real people, objects, places or events and would falsely appear authentic, as recital 134 of the Act describes it; its deployer "shall disclose that the content has been artificially generated or manipulated". When the deepfake is part of an "evidently artistic, creative, satirical, fictional or analogous work", such as a satire show or a disaster film, the duty is lighter: disclose that such content is there, "in an appropriate manner that does not hamper the display or enjoyment of the work". A text made with AI and "published with the purpose of informing the public on matters of public interest" gets a notice as well, unless a person reviewed it and someone "holds editorial responsibility for the publication of the content". A person who makes a deepfake for fun at home has none of these duties: by Article 3(4), personal use that is not professional does not make someone a deployer. In the course, a piece of content is a dictionary with the keys `"name"`, `"kind"`, `"real"`, `"art"`, `"public"` and `"reviewed"`, and in Exercise 3, `label(item)` gives `"label"`, `"light"` or `"none"`.
        """),
        mo.md(r"""
        **When and how.** By paragraph 5, the information comes "in a clear and distinguishable manner", "at the latest at the time of the first interaction or exposure", and it follows the rules on accessibility, for people with a disability. Article 50 applies from 2 August 2026; by the Digital Omnibus, providers of systems that make content and were already on the market before that date got until 2 December 2026 to add the mark of paragraph 2. A system can be high-risk and have these duties at the same time: by paragraph 6, Article 50 comes on top of the rules for high-risk systems, and an emotion recognition system, listed in Annex III, has a deployer who informs the people it reads as well. In July 2026, the Commission published guidelines on Article 50, and paragraph 7 asks it to encourage codes of practice for detecting, marking and labeling content made with AI.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **transparency obligation** | trans-PAIR-en-see ob-li-GAY-shun | a duty under Article 50 of the AI Act to let people know that AI is at work: people must be told when they talk to an AI system, synthetic content must be marked in a machine-readable way, and deepfakes must be disclosed as such | `notices(system)` |
        | **deepfake** | DEEP-fayk | an image, video or sound recording made or changed with AI so that it shows a real person, place or event as it never was, and seems authentic | `label(item)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The keys of a system and of a piece of content are a simplification: whether something is obvious, looks real or informs the public can take a lawyer to answer, and the course leaves out the exceptions for systems that the law allows against crime."),
        L.watch_out("A mark for machines tells people nothing by itself. The provider's mark of paragraph 2 lets software find out where content comes from; the notice of paragraph 4 is for the people who see the content. A deepfake made with a generator that marks its output still needs the deployer's notice."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the duties of Article 50 for a system or a piece of content:

    1. Does the system talk with people, and is it not obviously AI? Then its provider makes sure that people learn it is AI.
    2. Does it make text, pictures, sound or video, and more than small edits? Then its provider marks the output for machines.
    3. Does it recognize emotions, or sort people into categories by their bodies? Then its deployer informs the people it reads.
    4. Does a deployer publish a picture, sound or video that looks real? Then it discloses that, in a light way for an artistic work. A text that informs the public gets a notice too, unless an editor checked it and answers for it.
    5. Give each notice at the latest at the first contact, clearly and accessibly.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.SYSTEMS` holds ten systems and `C.ITEMS` eleven pieces of content, made up by the course. A system is a dictionary: `"name"` holds its name; `"talks"` says whether it talks with people, and `"obvious"` whether it is obviously AI to them; `"makes"` holds the kind of content it makes, `"text"`, `"image"`, `"audio"` or `"video"`, or an empty string for none; `"edits"` says whether it only helps with small edits; and `"senses"` whether it reads emotions or bodies. A piece of content is a dictionary too: `"kind"` holds its kind; `"real"` says whether it looks real; `"art"` whether it is part of an artistic work; `"public"` whether it is a text that informs the public; and `"reviewed"` whether an editor checked it and answers for it. Run the cell.
    """)
    return


@app.cell
def example_items():
    _item = C.ITEMS[8]
    print(_item)
    print(_item["kind"] in ["image", "audio", "video"], _item["kind"] != "text")
    print(_item["real"] and not _item["public"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The novel chapter is a text. `in` asks whether a value is in a list: `"text"` is not in `["image", "audio", "video"]`, so the first answer is `False`. `!=` asks whether two values differ: the kind is `"text"`, so `!=` gives `False` as well. `and` gives `True` only when both sides are `True`, and `not` turns `False` into `True`: the chapter looks real and is not published to inform the public, so the last answer is `True`. Looking real is not enough for a deepfake, though: the first part of Article 50(4) is about pictures, sounds and videos. In Exercise 1, you write `must_tell`, in Exercise 2, `notices`, and in Exercise 3, `label`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_must_tell():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Telling people it is AI

        `must_tell(system)` gives `True` when Article 50(1) asks that people learn they deal with an AI system, and `False` otherwise. `system` is a dictionary like the ones in `C.SYSTEMS`: `system["talks"]` says whether it talks with people, and `system["obvious"]` whether it is obviously AI to them. Replace the `...` with an expression that is `True` when the system talks with people and is not obviously AI.

        The check calls `must_tell(C.SYSTEMS[1])`, which should give `True`. Then `must_tell(C.SYSTEMS[7])`, which should give `False`, and `must_tell(C.SYSTEMS[0])`, which should give `True`. Then more cases, with the ten systems of `C.SYSTEMS` and four kinds of system among them.
        """),
        L.task("Make `must_tell` give `True` for a system that talks with people and is not obviously AI."),
    ])
    return


@app.cell(hide_code=True)
def exercise_must_tell():
    box_must_tell = L.code_box("must_tell", lines=3)
    box_must_tell
    return (box_must_tell,)


@app.cell(hide_code=True)
def check_must_tell(box_must_tell):
    result_must_tell = L.check("must_tell", box_must_tell.value)
    result_must_tell
    return (result_must_tell,)


@app.cell(hide_code=True)
def hints_must_tell():
    L.hints(
        "must_tell",
        [
            "`system[\"talks\"]` is `True` for a system that talks with people, and `system[\"obvious\"]` is `True` when it is obviously AI to them. Article 50(1) asks it of a system that talks with people, unless it is obviously AI: which word joins the two parts, and which word turns `True` into `False`?",
            "Check by hand with `must_tell(C.SYSTEMS[2])`, the image generator: people talk with it when they type a prompt, and in an app made for AI pictures it is obviously AI. So the check expects `False`.",
            "`    return system[___] and not system[___]`",
        ],
        why="`system[\"talks\"] and not system[\"obvious\"]` asks both parts of Article 50(1): talking with people, and not obviously AI. In the cases that the check shows first, no system talks while it is obviously AI, so leaving out `not system[\"obvious\"]` only shows up as wrong in the other cases, such as the image generator.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_notices():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The duties of a system

        `notices(system)` gives the list of the duties of Article 50(1) to (3) for the system `system`, in the order of the article: `"tell"`, `"mark"` and `"inform"`. The function starts with an empty list, `found`, and `found.append("tell")` adds a duty at its end. The first `if` asks the course's own `must_tell`, so a slip in Exercise 1 does not carry over, and the last `if` asks `system["senses"]`, for an emotion recognition or biometric categorization system. The middle `if` is Article 50(2): the system makes content, so `system["makes"]` is not the empty string `""`, and it does more than small edits, so `system["edits"]` is `False`. Replace the `...` with that condition.

        The check calls `notices(C.SYSTEMS[0])`, which should give `["tell", "mark"]`. Then `notices(C.SYSTEMS[5])`, which should give `["inform"]`, and `notices(C.SYSTEMS[2])`, which should give `["mark"]`. Then more cases, with all ten systems among them.
        """),
        L.task("Add `\"mark\"` when the system makes content and does more than small edits."),
    ])
    return


@app.cell(hide_code=True)
def exercise_notices():
    box_notices = L.code_box("notices", lines=10)
    box_notices
    return (box_notices,)


@app.cell(hide_code=True)
def check_notices(box_notices):
    result_notices = L.check("notices", box_notices.value)
    result_notices
    return (result_notices,)


@app.cell(hide_code=True)
def hints_notices():
    L.hints(
        "notices",
        [
            "`system[\"makes\"]` holds the kind of content that the system makes, or an empty string for none, and `!=` asks whether two values differ. `system[\"edits\"]` is `True` for a system that only helps with small edits, and Article 50(2) leaves those out: which word turns `True` into `False`, and which word joins the two parts?",
            "Check by hand with `notices(C.SYSTEMS[3])`, the grammar checker: it talks with nobody and reads no moods, and it makes text, but only as small fixes in a letter. So the check expects `[]`.",
            "`    if system[___] != ___ and not system[___]:`",
        ],
        why="`system[\"makes\"] != \"\" and not system[\"edits\"]` asks both parts of Article 50(2): the system makes content, and it does more than standard editing. In the cases that the check shows first, no system only helps with small edits, so leaving out `not system[\"edits\"]` only shows up as wrong in the other cases, such as the grammar checker.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. A label for content

        `label(item)` says what a deployer does with the piece of content `item` under Article 50(4): `"label"` for a notice, `"light"` for a notice in a light way that does not hamper an artistic work, and `"none"` for nothing. `item` is a dictionary like the ones in `C.ITEMS`. The first `if` is the deepfake: a picture, sound or video, so that `item["kind"]` is in the list `media`, that looks real, so that `item["real"]` is `True`; inside it, `item["art"]` decides between a light label and a full one. The second `if` is a text that informs the public and that nobody reviewed. Replace the `...` with the condition for a deepfake.

        The check calls `label(C.ITEMS[0])`, which should give `"label"`. Then `label(C.ITEMS[2])`, which should give `"light"`, and `label(C.ITEMS[3])`, which should give `"label"`. Then more cases, with all eleven pieces of content among them.
        """),
        L.task("Give the condition for a deepfake: a picture, sound or video that looks real."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=10)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "`item[\"kind\"]` holds the kind of the piece, and `in` asks whether it is in the list `media`. `item[\"real\"]` is `True` for a piece that looks like real people, places or events: which word joins the two parts?",
            "Check by hand with `label(C.ITEMS[1])`, the dragon poster: it is a picture, but it looks like nothing real, and it is not a text. So the check expects `\"none\"`.",
            "`    if item[___] in ___ and item[___]:`",
        ],
        why="`item[\"kind\"] in media and item[\"real\"]` asks both parts of a deepfake: a picture, sound or video, that looks real. In the cases that the check shows first, every picture, sound and video looks real and no text does, so leaving out either part only shows up as wrong in the other cases, such as the dragon poster and the novel chapter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A voice on the phone

    Use the pictures of your `must_tell`, `notices` and `label`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A city lets the callers of its help line for parking permits talk with a voice assistant whose voice sounds like a person. At the end of each call, the line plays the sentence \"You spoke with a computer\". Does that meet Article 50?",
        options={
            "right": "No: callers must hear it at the latest at the start of the call",
            "end": "Yes: every caller hears it in the end",
            "obvious": "Yes, since a help line of a city is obviously a computer",
            "deepfake": "No, since a voice that sounds like a person is a deepfake, and the city has to put a written label on its website before anyone can call the line",
        },
        correct="right",
        why={
            "right": "Right: by Article 50(5), the information comes at the latest at the first interaction, so at the start of the call, and by Article 50(1) the provider of the assistant builds that in. Which other duty of Article 50 does the assistant have, since it makes speech?",
            "end": "At the end of the call, the caller has already talked with the system without knowing it. When does Article 50(5) say the information comes?",
            "obvious": "A voice that sounds like a person is not obviously AI to a caller who is reasonably well-informed. What does your `must_tell` give for the phone assistant?",
            "deepfake": "A deepfake is published content that looks real; here the voice talks with callers, which is the case of Article 50(1). When does Article 50(5) say the information comes?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [When is a system high-risk?](/course/open/law-ai-act-high-risk?lang=en), you saw which systems get the heaviest duties; here you saw duties that hold for systems with and without a high risk. By your `must_tell`, one of the four kinds of system has to tell people, a system that talks with them and is not obviously AI. By your `notices`, the ten systems have nine duties, and five of them need a mark for machines. By your `label`, five pieces of content get a label, two a light one for an artistic work, and the dragon poster none, although its provider marks it. In *Faces and bodies in the AI Act: biometrics*, you see which uses of biometrics the Act forbids and which it allows.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_label, result_must_tell, result_notices):
    L.wrap_up(result_must_tell, result_notices, result_label, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
