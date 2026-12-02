# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-biometrics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-biometrics", "en")
    C = L.checks   # emotion_ban, police_ban and verdict, the biometric uses, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_chatbot():
    quick_chatbot = L.choice(
        "quick-chatbot",
        question="A bank adds a chat window to its website that answers questions in the style of a person. What does Article 50(1) ask of the provider of that system?",
        options={
            "mark": "Only a mark for machines in each answer",
            "right": "That users learn they deal with an AI system",
            "nothing": "Nothing: a chat window is obviously AI",
            "ban": "That it ends the chat whenever a customer asks for a person, since Article 50 forbids chatbots that answer questions about money",
        },
        correct="right",
        why={
            "right": "Right: by Article 50(1), a system meant to talk with people, which is not obviously AI, lets them know that it is AI. Which uses of a camera that reads faces does the AI Act forbid altogether?",
            "mark": "The mark of Article 50(2) is for content that machines can check, and it tells people nothing. What does paragraph 1 ask of a system that talks with people? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "nothing": "A chat window that answers in the style of a person is not obviously AI to every customer. When does paragraph 1 leave a system out? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "ban": "Article 50 forbids nothing: it asks that people know when AI is at work. What does paragraph 1 ask of a system that talks with people? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
        },
    )
    quick_chatbot
    return (quick_chatbot,)


@app.cell(hide_code=True)
def quick_check_mood():
    quick_mood = L.choice(
        "quick-mood",
        question="A shop puts a camera at its door that guesses the mood of passers-by from their faces, to change its advertisements. Which duty of Article 50 does the shop have, as the deployer?",
        options={
            "deepfake": "Disclose the ads as deepfakes",
            "right": "Inform the people the camera reads",
            "none": "None: only the provider has duties",
            "court": "Ask a judge for permission before each day of use, since every camera that reads faces needs a court order under Article 50",
        },
        correct="right",
        why={
            "right": "Right: by Article 50(3), the deployer of an emotion recognition system informs the people it reads. Would the same camera be allowed in an office, to watch the staff all day?",
            "deepfake": "A deepfake is content that looks real, and this camera reads people instead of making content. Which paragraph is about emotion recognition? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "none": "Paragraphs 3 and 4 are for the deployer, the one who uses the system. Which paragraph is about emotion recognition? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "court": "Article 50 asks for information, not for permission. Which paragraph is about emotion recognition? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
        },
    )
    quick_mood
    return (quick_mood,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Your face, your fingerprints, your voice and the way you walk stay yours for life. A password that leaks can be changed; a face cannot. A camera with face recognition can pick one person out of a crowd of thousands without anyone noticing, and a system that guesses moods from faces can watch every worker or student all day. In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), you saw that people must be told when such a system reads them. Some uses go further than a notice can fix, and the AI Act forbids them outright. In this lesson, you read the bans of Article 5 about faces and bodies, and you write functions that say whether a biometric use is forbidden, high-risk or allowed with fewer rules.

    **An everyday example.** Unlocking a phone with your face and being recognized by a camera in a station both use a face, but they are very different. The phone checks one person, its owner, who wants to be checked. The camera compares every passer-by with a list, and nobody asked to be on it.
    """)
    return


@app.cell(hide_code=True)
def predict_station():
    guess_station = L.guess(
        "station",
        question="The police of a city want to run live face recognition on the cameras of the central station, for two searches: anyone on a list of known shoplifters, and a child who was abducted that morning. Which of the two can Article 5 allow? Answer before you read on.",
        options={
            "both": "Both: the police enforce the law",
            "right": "Only the search for the child, with permission",
            "shoplifters": "Only the search for the shoplifters",
            "none": "Neither, since live face recognition in a public space is forbidden for everyone, the police included, without a single exception in the AI Act",
        },
        reveal="**Only the search for the child, with permission.** Article 5(1)(h) forbids live identification of people in a public space for law enforcement, unless it is strictly necessary for one of three goals, and the targeted search for a victim of abduction is the first of them. Even then, a judge or an independent authority gives permission, and the country must have a law that allows it. Catching shoplifters is none of the three goals. In Exercise 2, you write the function for this ban.",
    )
    guess_station
    return (guess_station,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Three kinds of use.** Biometric data are data about a body or the way it moves, such as a face, a fingerprint, a voice or a way of walking. The AI Act separates three kinds of use. Remote biometric identification finds out who someone is, at a distance and without that person taking part, by comparing a face with a database: a camera in a street that recognizes the people on a list. It differs from verification, which only confirms that a person is who that person claims to be, such as unlocking a phone or opening an office door. Biometric categorization sorts people into groups by their bodies, for example by age. And emotion recognition infers how people feel, from a face or a voice. In the course, `C.USES` holds fifteen uses, and the picture shows the three layers that the Act puts them in.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Four bans.** Article 5 forbids a few practices outright, and four of them are about faces and bodies. It forbids AI systems that "create or expand facial recognition databases through the untargeted scraping of facial images" from the internet or from camera footage, in point (e). It forbids systems "to infer emotions of a natural person in the areas of workplace and education institutions", unless the system is meant for medical or safety reasons, in point (f). It forbids "biometric categorisation systems that categorise individually natural persons based on their biometric data" to infer their race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation, in point (g). And in point (h), it forbids the use of "'real-time' remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement", with three exceptions. These bans apply since 2 February 2025. In the course, a use is a dictionary with the keys `"name"`, `"kind"`, `"who"`, `"realtime"`, `"public"`, `"goal"`, `"sensitive"` and `"medical"`. In Exercise 1, `emotion_ban(use)` follows point (f), and in Exercise 2, `police_ban(use)` follows point (h).
        """),
        mo.md(r"""
        **The exceptions for the police.** Point (h) allows live identification in public only when it is strictly necessary for one of three goals: the targeted search for specific victims of abduction, human trafficking or sexual exploitation, and for missing persons; preventing a specific, substantial and imminent threat to life, or a terrorist attack; and finding a person suspected of a serious crime, one punishable by "a custodial sentence or a detention order for a maximum period of at least four years". Even then, the police may use it "only to confirm the identity of the specifically targeted individual", and each use needs "a prior authorisation granted by a judicial authority" or by an independent administrative authority. In an emergency, the use may start first, as long as the permission is asked for within 24 hours; when it is refused, the use stops at once and its data are deleted. None of it is allowed unless the country makes a law for it: "A Member State may decide to provide for the possibility" to allow it, fully or partly, and it may make stricter rules. Identification afterward, on recordings, is not banned by point (h).
        """),
        mo.md(r"""
        **High-risk and fewer rules.** What Article 5 does not forbid can still be high-risk. Point 1 of Annex III lists three kinds of biometric systems, "in so far as their use is permitted under relevant Union or national law": remote biometric identification, apart from verification; biometric categorization by sensitive or protected traits; and emotion recognition. Live identification by a shop, identification afterward by the police, sorting shoppers by age, and emotion recognition outside work and school all land there, and the duties for high-risk systems apply to them from 2 December 2027. Verification, such as unlocking a phone, has fewer rules. Article 50(3) comes on top: the deployer of an emotion recognition or biometric categorization system informs the people it reads. In Exercise 3, `verdict(use)` puts each use in one of the three layers.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **remote biometric identification** | ri-MOHT by-oh-MET-rik eye-den-ti-fi-KAY-shun | identifying people at a distance and without their active involvement, usually by comparing faces in camera images with a database; real-time systems do it live, other systems afterward, on recordings | `"identify"` |
        | **biometric categorization** | by-oh-MET-rik kat-uh-guh-ruh-ZAY-shun | sorting people into groups by their biometric data, such as a face or a voice, for example by age; the AI Act forbids it when it infers sensitive traits such as race, beliefs or sexual orientation | `"categorize"` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the AI Act as it read on 27 July 2026, after the changes of the Digital Omnibus on AI, and the texts as they stood on 2 December 2026. The keys of a use are a simplification: whether a space is public or a reason is medical can take a lawyer to answer. The course leaves out the exceptions of point (g), such as labeling datasets that were lawfully acquired, and the other bans of Article 5, such as the new ban, from 2 December 2026, on systems that make sexual images of a real person without consent."),
        L.watch_out("Not forbidden by the AI Act does not mean allowed. A biometric use that Article 5 leaves alone still has to follow the data protection rules of the EU, and by Article 5(5) a country may make stricter rules for the police than the Act does."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the layer of a biometric use:

    1. Does it collect faces from the internet or from camera footage, without a target, for a database? Then it is forbidden.
    2. Does it read emotions at work or at school, without a medical or safety reason? Then it is forbidden.
    3. Does it sort people by their bodies to infer race, beliefs, sex life or orientation? Then it is forbidden.
    4. Is it live identification by the police in a public space, for none of the three goals? Then it is forbidden; for one of the goals, it needs permission and a national law.
    5. Is it any other identification, categorization or emotion recognition? Then it is high-risk. Verification has fewer rules.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.USES` holds fifteen biometric uses, made up by the course. A use is a dictionary: `"name"` holds its name; `"kind"` its kind, `"identify"` for identification at a distance, `"verify"` for verification, `"categorize"` for sorting people, `"emotion"` for emotion recognition and `"scrape"` for collecting faces; `"who"` says who uses it, such as `"police"`, `"employer"` or `"school"`; `"realtime"` says whether it identifies people live, and `"public"` whether in a public space; `"goal"` holds the goal of a search by the police, `"victim"`, `"threat"` or `"suspect"`, or an empty string for none; `"sensitive"` says whether it infers a sensitive trait, and `"medical"` whether it has a medical or safety reason. Run the cell.
    """)
    return


@app.cell
def example_uses():
    _use = C.USES[12]
    print(_use)
    print(_use["who"] in ["employer", "school"], _use["kind"] != "identify")
    print(_use["medical"] or _use["sensitive"], not _use["medical"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The pilot stress alarm is used by an employer. `in` asks whether a value is in a list, and `"employer"` is in `["employer", "school"]`, so the first answer is `True`. `!=` asks whether two values differ: the kind is `"emotion"`, not `"identify"`, so the second answer is `True` as well. `or` gives `True` when at least one side is `True`: the alarm has a safety reason, so the third answer is `True`. `not` turns `True` into `False`, so the last answer is `False`. At work and without a medical or safety reason, the alarm would be banned; with one, it is high-risk. In Exercise 1, you write `emotion_ban`, in Exercise 2, `police_ban`, and in Exercise 3, `verdict`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_emotion_ban():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Emotions at work and at school

        `emotion_ban(use)` gives `True` when Article 5(1)(f) forbids the use `use`, and `False` otherwise. `use` is a dictionary like the ones in `C.USES`, and the `if` already gives `False` for every use that is not emotion recognition. `areas` holds the two areas of the ban, work and school; `use["who"]` says who uses the system, and `use["medical"]` whether it has a medical or safety reason. Replace the `...` with an expression that is `True` when the use is in one of the two areas and has no medical or safety reason.

        The check calls `emotion_ban(C.USES[10])`, which should give `True`. Then `emotion_ban(C.USES[13])`, which should give `False`, and `emotion_ban(C.USES[11])`, which should give `True`. Then more cases, with the fifteen uses of `C.USES` and the six kinds of `C.EMOTION_KINDS` among them.
        """),
        L.task("Make `emotion_ban` give `True` for emotion recognition at work or at school without a medical or safety reason."),
    ])
    return


@app.cell(hide_code=True)
def exercise_emotion_ban():
    box_emotion_ban = L.code_box("emotion_ban", lines=6)
    box_emotion_ban
    return (box_emotion_ban,)


@app.cell(hide_code=True)
def check_emotion_ban(box_emotion_ban):
    result_emotion_ban = L.check("emotion_ban", box_emotion_ban.value)
    result_emotion_ban
    return (result_emotion_ban,)


@app.cell(hide_code=True)
def hints_emotion_ban():
    L.hints(
        "emotion_ban",
        [
            "`use[\"who\"]` holds who uses the system, and `in` asks whether it is in the list `areas`. `use[\"medical\"]` is `True` for a use with a medical or safety reason, and Article 5(1)(f) leaves those out: which word joins the two parts, and which word turns `True` into `False`?",
            "Check by hand with `emotion_ban(C.USES[12])`, the pilot stress alarm: an employer uses it, but it warns when a pilot is too stressed to fly, which is a safety reason. So the check expects `False`.",
            "`    return use[___] in ___ and not use[___]`",
        ],
        why="`use[\"who\"] in areas and not use[\"medical\"]` asks both parts of Article 5(1)(f): at work or at school, and without a medical or safety reason. In the cases that the check shows first, no use has a medical or safety reason, so leaving out `not use[\"medical\"]` only shows up as wrong in the other cases, such as the pilot stress alarm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_police_ban():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Live identification by the police

        `police_ban(use)` gives `True` when Article 5(1)(h) forbids the use `use`, and `False` otherwise. The `if` already gives `False` for every use that is not identification by the police. `use["realtime"]` is `True` for live identification, `use["public"]` for a public space, and `use["goal"]` holds the goal of the search: one of the three of `goals`, or `""` for none. Replace the `...` with an expression that is `True` when the use is live, in a public space, and for none of the three goals.

        The check calls `police_ban(C.USES[1])`, which should give `True`. Then `police_ban(C.USES[2])`, which should give `False`, and `police_ban(C.USES[6])`, which should give `False`. Then more cases, with the fifteen uses of `C.USES` and the sixteen kinds of `C.POLICE_KINDS` among them.
        """),
        L.task("Make `police_ban` give `True` for live identification in a public space for none of the three goals."),
    ])
    return


@app.cell(hide_code=True)
def exercise_police_ban():
    box_police_ban = L.code_box("police_ban", lines=6)
    box_police_ban
    return (box_police_ban,)


@app.cell(hide_code=True)
def check_police_ban(box_police_ban):
    result_police_ban = L.check("police_ban", box_police_ban.value)
    result_police_ban
    return (result_police_ban,)


@app.cell(hide_code=True)
def hints_police_ban():
    L.hints(
        "police_ban",
        [
            "`use[\"realtime\"]` is `True` for live identification, and `use[\"public\"]` for a public space. `use[\"goal\"]` holds the goal of the search, and `not in` asks whether a value is missing from the list `goals`: which word joins the three parts?",
            "Check by hand with `police_ban(C.USES[5])`, the video replay: the police look for faces in recordings of a riot, afterward, so not live. So the check expects `False`.",
            "`    return use[___] and use[___] and use[___] not in ___`",
        ],
        why="`use[\"realtime\"] and use[\"public\"] and use[\"goal\"] not in goals` asks all three parts of Article 5(1)(h): live, in a public space, and for none of the three goals. In the cases that the check shows first, every use is live and in a public space, so leaving out `use[\"realtime\"]` or `use[\"public\"]` only shows up as wrong in the other cases, such as the video replay.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verdict():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Three layers

        `verdict(use)` gives the layer of the use `use`: `"forbidden"`, `"high"` or `"allowed"`. The first `if` holds three bans: a face scraper, so that `use["kind"]` is `"scrape"`, and the bans of `emotion_ban` and `police_ban`. In the box, those two are the course's own functions, so a slip in Exercise 1 or 2 does not carry over. The second `if` is the ban on sorting people by sensitive traits, and the third makes every remaining kind of `annex_iii` high-risk. Replace the `...` with the condition of the first `if`: one of the three bans is enough.

        The check calls `verdict(C.USES[1])`, which should give `"forbidden"`. Then `verdict(C.USES[2])`, which should give `"high"`, and `verdict(C.USES[0])`, which should give `"allowed"`. Then more cases, with all fifteen uses, the kinds of `C.EMOTION_KINDS` and `C.POLICE_KINDS`, and two more uses among them.
        """),
        L.task("Give the first condition: a face scraper, or a ban of `emotion_ban` or `police_ban`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_verdict():
    box_verdict = L.code_box("verdict", lines=10)
    box_verdict
    return (box_verdict,)


@app.cell(hide_code=True)
def check_verdict(box_verdict):
    result_verdict = L.check("verdict", box_verdict.value)
    result_verdict
    return (result_verdict,)


@app.cell(hide_code=True)
def hints_verdict():
    L.hints(
        "verdict",
        [
            "`use[\"kind\"]` holds the kind of the use, and `\"scrape\"` is the kind of a face scraper. `emotion_ban(use)` and `police_ban(use)` are the course's functions from Exercises 1 and 2: which word makes one of the three parts enough?",
            "Check by hand with `verdict(C.USES[10])`, the call center mood: emotion recognition by an employer, without a medical or safety reason. So the check expects `\"forbidden\"`.",
            "`    if use[___] == ___ or emotion_ban(___) or police_ban(___):`",
        ],
        why="`use[\"kind\"] == \"scrape\" or emotion_ban(use) or police_ban(use)` asks three bans of Article 5 at once: points (e), (f) and (h). In the cases that the check shows first, no use scrapes faces or recognizes emotions, so leaving out either of those bans only shows up as wrong in the other cases, such as the face scraper and the call center mood.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A camera at the door

    Use the pictures of your `emotion_ban`, `police_ban` and `verdict`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A supermarket wants a camera at its door that recognizes, live, the faces of people it banned for shoplifting, and warns the staff. Which layer of the AI Act is that in?",
        options={
            "right": "High-risk: the ban of point (h) is for law enforcement",
            "forbidden": "Forbidden: live identification in a public space",
            "allowed": "Allowed with fewer rules: it is a kind of verification",
            "emotion": "Forbidden, since a camera that watches the faces of shoppers recognizes their emotions, and Article 5 forbids that in every shop",
        },
        correct="right",
        why={
            "right": "Right: point (h) of Article 5 is about law enforcement, and identification at a distance is in point 1 of Annex III. Do the data protection rules of the EU let a shop do this at all?",
            "forbidden": "Point (h) forbids live identification in public for the purposes of law enforcement, and a supermarket is not the police. What does your `verdict` give for the shop camera?",
            "allowed": "Verification checks one person who wants to be checked, such as unlocking a phone; this camera compares every face at the door with a list. What does your `verdict` give for the shop camera?",
            "emotion": "The camera recognizes who someone is, not how someone feels, and the emotion ban of point (f) is about work and school. What does your `verdict` give for the shop camera?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), you saw that the deployer of an emotion recognition or biometric categorization system informs the people it reads; here you saw which of those uses the Act forbids outright. By your `emotion_ban`, two of the six kinds of emotion recognition are banned, at work and at school without a medical or safety reason. By your `police_ban`, one of the sixteen kinds of identification by the police is banned, live in a public space for none of the three goals, and the other fifteen are high-risk. By your `verdict`, five of the fifteen uses are forbidden, eight are high-risk and two have fewer rules. In *Who enforces the AI Act: fines, complaints and explanations*, you see who checks all of this, and what happens when someone breaks the rules.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_emotion_ban, result_police_ban, result_verdict):
    L.wrap_up(result_emotion_ban, result_police_ban, result_verdict, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
